package main

import (
	"log"
	"net/http"
	"os"
	"strings"

	"github.com/gin-gonic/gin"
	"github.com/joho/godotenv"
	swaggerFiles "github.com/swaggo/files"
	ginSwagger "github.com/swaggo/gin-swagger"

	"aeropath/internal/auth"
	"aeropath/internal/domain"
	"aeropath/internal/learning"
	"aeropath/internal/monitoring"
	"aeropath/internal/persistence/postgres"
	"aeropath/internal/recommendation"
	httptransport "aeropath/internal/transport/http"
	"aeropath/internal/transport/middleware"
	wstransport "aeropath/internal/transport/ws"
)

func main() {
	_ = godotenv.Load()

	pool, err := postgres.NewPool(os.Getenv("DATABASE_URL"))
	if err != nil {
		log.Fatalf("postgres: %v", err)
	}
	defer pool.Close()

	// Repositories
	studentRepo := postgres.NewStudentRepo(pool)
	questionRepo := postgres.NewQuestionRepo(pool)
	historyRepo := postgres.NewHistoryRepo(pool)
	lessonRepo := postgres.NewLessonRepo(pool)
	translationRepo := postgres.NewTranslationRepo(pool)

	// Un secret vide ou court permettrait de forger des jetons : refuser de démarrer.
	jwtSecret := os.Getenv("JWT_SECRET")
	if err := auth.ValidateSecret(jwtSecret); err != nil {
		log.Fatalf("configuration: %v", err)
	}

	// Services
	authSvc := auth.NewService(studentRepo, jwtSecret)
	engine := learning.NewEngine(questionRepo, historyRepo)
	adaptiveEngine := recommendation.New(questionRepo, historyRepo, lessonRepo)

	// WebSocket Hub
	wsHub := wstransport.NewHub()
	go wsHub.Run()

	r := gin.Default()
	// Seul un proxy de confiance (nginx local ou réseau privé) peut fixer l'IP client.
	if err := r.SetTrustedProxies(middleware.TrustedProxies(os.Getenv("TRUSTED_PROXIES"))); err != nil {
		log.Fatalf("TRUSTED_PROXIES: %v", err)
	}

	// Swagger
	r.GET("/swagger/*any", ginSwagger.WrapHandler(swaggerFiles.Handler))

	// Fichiers statiques (build Vite)
	r.StaticFile("/manifest.json", "./web/manifest.json")
	r.StaticFile("/favicon.svg", "./web/favicon.svg")
	r.Static("/assets/", "./web/assets/")
	// SPA - toutes les routes non-API renvoient index.html (React Router)
	r.NoRoute(func(c *gin.Context) {
		if c.Request.Method == "GET" && !isAPIRoute(c.Request.URL.Path) {
			c.File("./web/index.html")
			return
		}
		c.JSON(http.StatusNotFound, gin.H{
			"error": "route introuvable",
		})
	})

	// Routes publiques
	r.GET("/health", monitoring.HealthHandler())

	authLimit := middleware.RateLimitAuth()
	r.POST("/auth/register", authLimit, httptransport.RegisterHandler(authSvc))
	r.POST("/auth/login", authLimit, httptransport.LoginHandler(authSvc))
	r.POST("/auth/logout", httptransport.LogoutHandler(authSvc))

	// Routes protégées (nécessitent un JWT valide)
	public := r.Group("/api")
	practice := r.Group("/api", middleware.OptionalAuth(jwtSecret))
	protected := r.Group("/api", middleware.RequireAuth(jwtSecret))
	adminOnly := middleware.RequireAdmin(studentRepo)
	ownerOrAdmin := middleware.RequireOwnerOrAdmin(studentRepo)
	{
		// Profil
		protected.GET("/me", func(c *gin.Context) {
			student, err := studentRepo.FindByID(c.GetString("student_id"))
			if err != nil {
				c.JSON(500, gin.H{"error": err.Error()})
				return
			}
			c.JSON(200, gin.H{"user": student})
		})
		protected.PATCH("/me/lang", httptransport.UpdateLangHandler(authSvc))

		// Étudiants (admin)
		protected.GET("/students", adminOnly, httptransport.ListStudentsHandler(studentRepo))
		protected.GET("/students/count", adminOnly, httptransport.StudentCountHandler(studentRepo))
		protected.GET("/students/:id", ownerOrAdmin, httptransport.GetStudentHandler(studentRepo))
		protected.PUT("/students/:id", httptransport.UpdateStudentHandler(studentRepo))
		protected.DELETE("/students/:id", ownerOrAdmin, httptransport.DeleteStudentHandler(studentRepo))

		// Leçons
		public.GET("/lessons", httptransport.ListLessonsHandler(lessonRepo))
		public.GET("/lessons/count", httptransport.LessonCountHandler(lessonRepo))
		public.GET("/lessons/count/by-license/:license", httptransport.LessonCountByLicenseHandler(lessonRepo))
		public.GET("/lessons/count/by-category/:category", httptransport.LessonCountByCategoryHandler(lessonRepo))
		public.GET("/lessons/theme/:theme", httptransport.ListLessonsByThemeHandler(lessonRepo))
		public.GET("/lessons/license/:license", httptransport.ListLessonsByLicenseHandler(lessonRepo))
		public.GET("/lessons/category/:category", httptransport.ListLessonsByCategoryHandler(lessonRepo))
		public.GET("/lessons/by-license/:license/category/:category", httptransport.ListLessonsByLicenseAndCategoryHandler(lessonRepo))
		public.GET("/lessons/by-difficulty/:level", httptransport.ListLessonsByDifficultyHandler(lessonRepo))
		public.GET("/lessons/:id", httptransport.GetLessonHandler(lessonRepo))
		protected.POST("/lessons", adminOnly, httptransport.CreateLessonHandler(lessonRepo))
		protected.PUT("/lessons/:id", adminOnly, httptransport.UpdateLessonHandler(lessonRepo))
		protected.DELETE("/lessons/:id", adminOnly, httptransport.DeleteLessonHandler(lessonRepo))

		// Leçons et questions dans les autres langues que le français et l’anglais
		public.POST("/translations/:lang", httptransport.TranslationsHandler(translationRepo))

		// Quiz de leçon (3 questions pour vérifier la compréhension)
		public.GET("/lessons/:id/quiz", httptransport.LessonQuizHandler(engine))

		// PPL(A) et LAPL(A) : mêmes neuf épreuves, une banque de questions par licence.
		for _, license := range []domain.License{domain.LicensePPL, domain.LicenseLAPL, domain.LicenseIR, domain.LicenseCPL, domain.LicenseATPL} {
			papers := "/" + strings.ToLower(string(license)) + "/exam-papers"
			public.GET(papers, httptransport.ExamPapersHandler(license))
			public.GET(papers+"/:subject", httptransport.ExamPaperHandler(engine, license))
		}

		// Quiz de révision par thème
		practice.GET("/exam/:theme", httptransport.StartExamHandler(engine))
		practice.POST("/exam/submit", httptransport.SubmitExamHandler(engine, historyRepo, questionRepo))

		// Examen par licence et catégorie
		public.GET("/exam/license/:license/category/:category", func(c *gin.Context) {
			license := domain.License(c.Param("license"))
			category := domain.Category(c.Param("category"))
			questions, err := engine.ExamByLicenseAndCategory(license, category, learning.ExamSize)
			if err != nil {
				c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
				return
			}
			var safeQuestions []gin.H
			for _, q := range questions {
				safeQuestions = append(safeQuestions, gin.H{
					"id":          q.ID,
					"license":     q.License,
					"category":    q.Category,
					"theme":       q.Theme,
					"difficulty":  q.Difficulty,
					"question_fr": q.QuestionFr,
					"question_en": q.QuestionEn,
					"options":     q.Options,
					"options_en":  q.OptionsEn,
					"options_es":  q.OptionsEs,
					"question_es": q.QuestionEs,
				})
			}
			c.JSON(http.StatusOK, gin.H{
				"license":   license,
				"category":  category,
				"total":     len(questions),
				"questions": safeQuestions,
			})
		})

		// Questions
		public.GET("/questions", httptransport.ListQuestionsHandler(questionRepo))
		public.GET("/questions/count", httptransport.QuestionCountHandler(questionRepo))
		public.GET("/questions/count/by-license/:license", httptransport.QuestionCountByLicenseHandler(questionRepo))
		public.GET("/questions/count/by-category/:category", httptransport.QuestionCountByCategoryHandler(questionRepo))
		public.GET("/questions/count/by-theme/:theme", httptransport.QuestionCountByThemeHandler(questionRepo))
		public.GET("/questions/by-license/:license", httptransport.QuestionsByLicenseHandler(questionRepo))
		public.GET("/questions/by-category/:category", httptransport.QuestionsByCategoryHandler(questionRepo))
		public.GET("/questions/by-theme/:theme", httptransport.QuestionsByThemeHandler(questionRepo))
		public.GET("/questions/by-license/:license/category/:category", httptransport.QuestionsByLicenseAndCategoryHandler(questionRepo))
		public.GET("/questions/by-difficulty/:level", httptransport.QuestionsByDifficultyHandler(questionRepo))
		public.GET("/questions/by-subtopic/:subtopic", httptransport.QuestionsBySubtopicHandler(questionRepo))
		public.GET("/questions/random", httptransport.RandomQuestionHandler(questionRepo))
		public.GET("/questions/search", httptransport.SearchQuestionsHandler(questionRepo))
		public.GET("/questions/:id", httptransport.GetQuestionHandler(questionRepo))
		protected.POST("/questions", adminOnly, httptransport.CreateQuestionHandler(questionRepo))
		protected.PUT("/questions/:id", adminOnly, httptransport.UpdateQuestionHandler(questionRepo))
		protected.DELETE("/questions/:id", adminOnly, httptransport.DeleteQuestionHandler(questionRepo))
		practice.POST("/questions/answer", httptransport.AnswerQuestionHandler(engine, historyRepo, questionRepo))

		// Historique
		protected.GET("/history", httptransport.HistoryHandler(historyRepo, questionRepo))

		// Statistiques
		protected.GET("/stats", httptransport.StatsHandler(historyRepo))

		// Administration
		protected.GET("/admin/stats", adminOnly, httptransport.AdminStatsHandler(studentRepo, questionRepo, historyRepo))

		// Recommandations adaptatives
		protected.GET("/recommendations", httptransport.RecommendationHandler(adaptiveEngine))
		protected.GET("/recommendations/weak-topics", httptransport.WeakTopicsHandler(adaptiveEngine))
		protected.GET("/recommendations/progression", httptransport.ProgressionHandler(adaptiveEngine))
		protected.GET("/recommendations/due-cards", httptransport.DueCardsHandler(adaptiveEngine))

		// WebSocket temps réel
		protected.GET("/ws", wstransport.ServeWS(wsHub))
		protected.GET("/ws/info", wstransport.WsInfoHandler(wsHub))
	}

	log.Printf("démarré sur :%s\n", os.Getenv("PORT"))
	if err := r.Run(":" + os.Getenv("PORT")); err != nil {
		log.Fatalf("serveur arrêté: %v", err)
	}
}

// isAPIRoute vérifie si le chemin correspond à une route API.
func isAPIRoute(path string) bool {
	apiPrefixes := []string{
		"/api/",
		"/auth/",
		"/health",
		"/swagger/",
		"/manifest.json",
		"/manifest.webmanifest",
		"/sw.js",
		"/registerSW.js",
		"/favicon.svg",
		"/assets/",
		"/workbox-",
	}
	for _, prefix := range apiPrefixes {
		if path == prefix || (len(path) >= len(prefix) && path[:len(prefix)] == prefix) {
			return true
		}
	}
	return false
}

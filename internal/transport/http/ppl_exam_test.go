package http

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"testing"

	"aeropath/internal/domain"
	"aeropath/internal/learning"
	"github.com/gin-gonic/gin"
)

type examQuestions struct {
	domain.QuestionRepository
	questions []*domain.Question
}

func (r examQuestions) FindByLicense(license domain.License) ([]*domain.Question, error) {
	var found []*domain.Question
	for _, q := range r.questions {
		if q.License == license {
			found = append(found, q)
		}
	}
	return found, nil
}

func TestExamPaperServesOneLicenceWithoutCorrections(t *testing.T) {
	gin.SetMode(gin.TestMode)
	var bank []*domain.Question
	for _, license := range []domain.License{domain.LicensePPL, domain.LicenseLAPL} {
		for i := 0; i < 10; i++ {
			bank = append(bank, &domain.Question{
				ID: fmt.Sprintf("%s-%d", license, i), LessonID: "lesson", License: license, Category: "radio_procedures",
				QuestionFr: "Question", Options: []string{"a", "b", "c", "d"}, AnswerKey: "b", ExplanationFr: "Correction",
				Tags: []string{"exam-mcq", "exam-subject:communications"},
			})
		}
	}
	router := gin.New()
	router.GET("/lapl/exam-papers/:subject", ExamPaperHandler(learning.NewEngine(examQuestions{questions: bank}, nil), domain.LicenseLAPL))
	response := httptest.NewRecorder()
	router.ServeHTTP(response, httptest.NewRequest(http.MethodGet, "/lapl/exam-papers/communications", nil))
	if response.Code != http.StatusOK {
		t.Fatalf("status %d: %s", response.Code, response.Body.String())
	}
	var body struct {
		Paper     learning.ExamPaper `json:"paper"`
		Questions []map[string]any   `json:"questions"`
	}
	if err := json.Unmarshal(response.Body.Bytes(), &body); err != nil {
		t.Fatal(err)
	}
	if body.Paper.ID != "communications" || len(body.Questions) != 8 {
		t.Fatalf("unexpected paper: %+v with %d questions", body.Paper, len(body.Questions))
	}
	for _, q := range body.Questions {
		if q["license"] != "LAPL" {
			t.Fatalf("question from another licence: %+v", q)
		}
		for _, key := range []string{"answer_key", "correct_answer", "explanation_fr", "explanation_en"} {
			if _, ok := q[key]; ok {
				t.Fatalf("correction exposed before submission: %s", key)
			}
		}
	}
}

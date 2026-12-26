package http

import (
	"net/http"

	"github.com/gin-gonic/gin"

	"aeropath/internal/domain"
)

// TranslationsHandler returns the texts of the given lessons and questions in one language.
// It is separate from the lessons and questions so that a reader can change language in the middle
// of a quiz or an exam without losing it.
// Body: {"ids": ["..."], "full": false} — at most 500 identifiers; full adds the long texts.
func TranslationsHandler(repo domain.TranslationRepository) gin.HandlerFunc {
	return func(c *gin.Context) {
		var req struct {
			IDs  []string `json:"ids" binding:"required,min=1,max=500,dive,uuid"`
			Full bool     `json:"full"`
		}
		lang := c.Param("lang")
		if err := c.ShouldBindJSON(&req); err != nil || !domain.ValidLang(lang) {
			c.JSON(http.StatusBadRequest, gin.H{"error": "langue et 1 à 500 identifiants requis"})
			return
		}
		found, err := repo.FindTranslations(lang, req.IDs, req.Full)
		if err != nil {
			_ = c.Error(err)
			c.JSON(http.StatusInternalServerError, gin.H{"error": "traductions indisponibles"})
			return
		}
		c.JSON(http.StatusOK, gin.H{"translations": found})
	}
}

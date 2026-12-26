package http

import (
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/gin-gonic/gin"

	"aeropath/internal/domain"
)

type storedTranslations struct {
	lang string
	ids  []string
	full bool
	err  error
}

func (s *storedTranslations) FindTranslations(lang string, ids []string, full bool) (map[string]json.RawMessage, error) {
	s.lang, s.ids, s.full = lang, ids, full
	return map[string]json.RawMessage{ids[0]: json.RawMessage(`{"title":"云"}`)}, s.err
}

const cloudLesson = "621491b3-0000-4000-8000-0000621491b3"

func TestTranslations(t *testing.T) {
	gin.SetMode(gin.TestMode)
	many := strings.TrimSuffix(strings.Repeat(`"`+cloudLesson+`",`, 501), ",")
	for _, tc := range []struct {
		name, lang, body string
		status           int
	}{
		{"known lesson", "zh", `{"ids":["` + cloudLesson + `"],"full":true}`, http.StatusOK},
		{"unknown language form", "zh;drop", `{"ids":["` + cloudLesson + `"]}`, http.StatusBadRequest},
		{"malformed identifier", "zh", `{"ids":["x"]}`, http.StatusBadRequest},
		{"no identifier", "zh", `{"ids":[]}`, http.StatusBadRequest},
		{"too many identifiers", "zh", `{"ids":[` + many + `]}`, http.StatusBadRequest},
	} {
		t.Run(tc.name, func(t *testing.T) {
			repo := &storedTranslations{}
			w := ask(repo, tc.lang, tc.body)
			if w.Code != tc.status {
				t.Fatalf("status %d, want %d: %s", w.Code, tc.status, w.Body)
			}
			if tc.status != http.StatusOK {
				return
			}
			if w.Body.String() != `{"translations":{"`+cloudLesson+`":{"title":"云"}}}` {
				t.Errorf("body %s", w.Body)
			}
			if repo.lang != "zh" || len(repo.ids) != 1 || !repo.full {
				t.Errorf("repository asked for %+v", repo)
			}
		})
	}
}

func TestTranslationsHideStorageErrors(t *testing.T) {
	gin.SetMode(gin.TestMode)
	w := ask(&storedTranslations{err: errors.New("relation content_translations")}, "zh", `{"ids":["`+cloudLesson+`"]}`)
	if w.Code != http.StatusInternalServerError || strings.Contains(w.Body.String(), "relation") {
		t.Errorf("%d %s", w.Code, w.Body)
	}
}

func ask(repo domain.TranslationRepository, lang, body string) *httptest.ResponseRecorder {
	router := gin.New()
	router.POST("/translations/:lang", TranslationsHandler(repo))
	w := httptest.NewRecorder()
	router.ServeHTTP(w, httptest.NewRequest(http.MethodPost, "/translations/"+lang, strings.NewReader(body)))
	return w
}

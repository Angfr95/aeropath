package domain

import (
	"encoding/json"
	"regexp"
)

var langTag = regexp.MustCompile(`\A[a-z]{2}(-[A-Z]{2})?\z`)

// ValidLang tells whether a text is a language tag, such as "zh" or "en-GB". The menu of the site
// decides which languages are offered: adding one must not require a new server.
func ValidLang(lang string) bool { return langTag.MatchString(lang) }

// TranslationRepository gives lessons and questions in the languages other than French and English,
// which are stored with the lesson or question itself.
type TranslationRepository interface {
	// FindTranslations returns the translated texts by lesson or question identifier: "title" and
	// "content", or "question", "options" (same places as the originals) and "explanation".
	// Without full, the long texts ("content", "explanation") are left out.
	// What has no translation is absent from the answer.
	FindTranslations(lang string, ids []string, full bool) (map[string]json.RawMessage, error)
}

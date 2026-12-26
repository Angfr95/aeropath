package domain

import "testing"

func TestValidLang(t *testing.T) {
	for lang, want := range map[string]bool{
		"fr": true, "en": true, "en-GB": true, "zh": true, "de": true, "pt-BR": true,
		"": false, "f": false, "french": false, "en-gb": false, "zh;drop": false, "zh\n": false,
	} {
		if ValidLang(lang) != want {
			t.Errorf("ValidLang(%q) = %v", lang, !want)
		}
	}
}

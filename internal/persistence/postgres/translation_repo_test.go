package postgres

import (
	"context"
	"os"
	"testing"
)

func TestTranslationRepo(t *testing.T) {
	pool := getTestPool(t)
	defer pool.Close()
	const lesson, other = "11111111-0000-4000-8000-000000000001", "11111111-0000-4000-8000-000000000002"
	migration, err := os.ReadFile("../../../scripts/migrations/008_content_translations.sql")
	if err != nil {
		t.Fatal(err)
	}
	if _, err := pool.Exec(context.Background(), string(migration)); err != nil {
		t.Fatal(err)
	}
	_, err = pool.Exec(context.Background(), `INSERT INTO content_translations (entity_id, lang, parts)
		VALUES ($1, 'zh', '{"title":"云","content":"长文"}'), ($1, 'es', '{"title":"Nubes"}')
		ON CONFLICT (entity_id, lang) DO UPDATE SET parts = EXCLUDED.parts`, lesson)
	if err != nil {
		t.Fatal(err)
	}
	repo := NewTranslationRepo(pool.Pool)

	short, err := repo.FindTranslations("zh", []string{lesson, other}, false)
	if err != nil || len(short) != 1 || string(short[lesson]) != `{"title": "云"}` {
		t.Errorf("without the long texts: %s, %v", short, err)
	}
	full, err := repo.FindTranslations("zh", []string{lesson}, true)
	if err != nil || string(full[lesson]) != `{"title": "云", "content": "长文"}` {
		t.Errorf("with the long texts: %s, %v", full, err)
	}
}

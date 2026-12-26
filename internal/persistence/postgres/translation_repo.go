package postgres

import (
	"context"
	"encoding/json"
	"fmt"

	"github.com/jackc/pgx/v5/pgxpool"
)

// TranslationRepo implements domain.TranslationRepository on the content_translations table.
type TranslationRepo struct {
	pool *pgxpool.Pool
}

func NewTranslationRepo(pool *pgxpool.Pool) *TranslationRepo {
	return &TranslationRepo{pool: pool}
}

func (r *TranslationRepo) FindTranslations(lang string, ids []string, full bool) (map[string]json.RawMessage, error) {
	rows, err := r.pool.Query(context.Background(), `
		SELECT entity_id::text, CASE WHEN $3 THEN parts ELSE parts - 'content' - 'explanation' END
		FROM content_translations WHERE lang = $1 AND entity_id = ANY($2::uuid[])`, lang, ids, full)
	if err != nil {
		return nil, fmt.Errorf("query translations: %w", err)
	}
	defer rows.Close()

	found := make(map[string]json.RawMessage, len(ids))
	for rows.Next() {
		var id string
		var parts []byte
		if err := rows.Scan(&id, &parts); err != nil {
			return nil, fmt.Errorf("scan translation: %w", err)
		}
		found[id] = parts
	}
	return found, rows.Err()
}

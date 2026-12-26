-- Lessons and questions in every language other than French and English, one row per text and language.
-- A new language needs no migration. This replaces the *_es columns of 007, which were never filled.
CREATE TABLE IF NOT EXISTS content_translations (
    entity_id UUID  NOT NULL,  -- lessons.id or questions.id
    lang      TEXT  NOT NULL,  -- 'es', 'zh'...
    -- {"title","content"} or {"question","options","explanation"}; options keep the places of the originals.
    parts     JSONB NOT NULL,
    PRIMARY KEY (entity_id, lang)
);

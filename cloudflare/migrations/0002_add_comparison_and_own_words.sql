-- When the reader first uncovered the project's English beside their own.
ALTER TABLE own_translations ADD COLUMN compared_at TEXT;

-- The reader's own list of words: those being learnt and those learnt.
CREATE TABLE own_words (
  translator TEXT NOT NULL,
  lemma TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('learning', 'learnt')),
  saved_at TEXT NOT NULL,
  PRIMARY KEY (translator, lemma)
) WITHOUT ROWID;

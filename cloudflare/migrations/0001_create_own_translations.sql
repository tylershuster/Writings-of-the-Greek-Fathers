CREATE TABLE own_translations (
  translator TEXT NOT NULL,
  sentence_identifier TEXT NOT NULL,
  translation TEXT NOT NULL,
  saved_at TEXT NOT NULL,
  PRIMARY KEY (translator, sentence_identifier)
) WITHOUT ROWID;

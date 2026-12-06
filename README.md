# Brand Popularity Analyzer – extracted source-code excerpts

These files were separated from the **Source Code** section of the supplied 57-page project report (printed pages 24–34).

## Extracted sections

1. `01_packages_and_database.py` – imports and MySQL connection
2. `02_login_and_registration.py` – login and customer registration excerpts
3. `03_review_preprocessing.py` – CSV loading, tokenization, stop-word removal and stemming
4. `04_bert_embedding_excerpt.py` – review embeddings using `SentenceTransformer`
5. `05_transformer_model_methods_excerpt.py` – transformer model `work` and `forward` methods
6. `06_tfidf_and_visualization_excerpt.py` – TF-IDF, sentiment charts and word clouds

## Important before publishing

- These are **extracted excerpts**, not a verified complete application. The report does not include all files, class definitions, routes, templates, database schema, dataset, or every variable/import needed to run the project.
- Some names referenced in the PDF are not defined in the visible source pages (for example `off_type`, `cusid`, `rdate`, `nlp`, `SentenceTransformer`, `torch`, `F`, `gelu`, and `sns`). Do not describe these files as fully runnable until you recover and test the original project source.
- The PDF shows a local MySQL connection with user `root` and a blank password. Review and replace local credentials before publishing; never upload real passwords, API keys, or private data.
- The BERT section in the PDF calls `SentenceTransformer('all-MiniLM-L6-v2')`; keep the project's description consistent with the implementation you actually used.
- The code has been organized and indented for readability from the PDF text. A few multiline statements have been reconstructed where the PDF line wrapping split them. Compare with your original source if available.

## Suggested repository layout

```text
brand-popularity-analyzer/
├── README.md
└── programs/
    ├── 01_packages_and_database.py
    ├── 02_login_and_registration.py
    ├── 03_review_preprocessing.py
    ├── 04_bert_embedding_excerpt.py
    ├── 05_transformer_model_methods_excerpt.py
    └── 06_tfidf_and_visualization_excerpt.py
```

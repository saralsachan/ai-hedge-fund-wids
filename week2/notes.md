           Annual Report PDF
                   │
                   ▼
              ingest.py
          Split into chunks
                   │
          ┌────────┴────────┐
          ▼                 ▼
     BM25 Search       Dense Search
     (Keywords)        (Meaning)
     ✅ Provided        🔨 We build
          │                 │
          └────────┬────────┘
                   ▼
            Hybrid Search
            ⭐ Optional
                   │
                   ▼
         fundamental_agent.py
          LLM searches report
                   │
                   ▼
          Fundamental Report
       Strengths, risks, stance
          and page citations

- Implemented the `DenseRetriever.embed()` function that would convert the string into embeddings with meaning (numerical vectors).
- Implemented the `DenseRetriever.search()` function that would find chunks according to the query with semantic similarity using the cosine function similarity. That would relate the query with the data retrieved according to its most proximal answer.
- Impemented the `reciprocal_rank_fusion()` funtion that would comnbine the ranks from both keyword search (i.e. BM25 search) and semantic search (i.e. embeddings and dense search) into a single rank to give most appropirate results.  
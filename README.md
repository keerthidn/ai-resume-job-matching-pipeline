# AI-Powered Resume & Job Matching Data Pipeline

An end-to-end Data Engineering and AI retrieval pipeline built with *Python, Apache Spark (PySpark), Parquet, and ChromaDB* that ingests raw candidate profiles, performs distributed cleaning and deduplication, and enables semantic job-to-candidate matching.

## Architecture
Raw Resume Records -> PySpark ETL (Clean, Deduplicate, Normalize) -> Parquet Storage -> SentenceTransformer Embeddings -> ChromaDB Semantic Search

## Tech Stack
- *Data Processing:* Apache Spark (PySpark), Pandas, PyArrow
- *AI & Vector Search:* ChromaDB, Sentence-Transformers (all-MiniLM-L6-v2)
- *Language:* Python 3.12

## How to Run
1. Install dependencies: pip install -r requirements.txt
2. Run PySpark ETL: python etl_pipeline.py
3. Run AI Vector Search: python vector_search.py

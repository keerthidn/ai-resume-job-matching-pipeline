import pandas as pd
import chromadb
from chromadb.utils import embedding_functions

def build_and_query_vector_db():
    df = pd.read_parquet("data/processed_resumes.parquet")

    client = chromadb.PersistentClient(path="./chroma_db")
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    collection = client.get_or_create_collection(
        name="candidate_resumes",
        embedding_function=ef
    )

    collection.upsert(
        ids=df["candidate_id"].tolist(),
        documents=df["clean_skills"].tolist(),
        metadatas=[{"location": loc} for loc in df["location"].tolist()]
    )

    job_query = "Looking for a Data Engineer skilled in PySpark, SQL, and AI vector pipelines"
    results = collection.query(
        query_texts=[job_query],
        n_results=2
    )

    print("\n=== Top AI Matched Candidates ===")
    for cid, skills, meta, dist in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        print(f"ID: {cid} | Location: {meta['location']} | Skills: {skills} | Score: {round(1 - dist, 3)}")

build_and_query_vector_db()
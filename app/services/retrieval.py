import numpy as np
from openai import OpenAI
from app.db.vector_store import VectorStore
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

store = VectorStore("data/index.faiss", "data/docs.json")

def embed(text: str):
    res = client.embeddings.create(
        model=settings.EMBEDDING_MODEL,
        input=text,
    )

    if not res.data:
        raise ValueError("Embedding API returned empty data")

    return np.array(res.data[0].embedding).astype("float32")



def retrieve(query: str):
    try:
        q_vec = embed(query)
        # faiss.Index.search expects shape (n_queries, dim)
        return store.search(q_vec.reshape(1, -1))

    except Exception as e:
        raise RuntimeError(f"Retrieval failed: {e}") from e

# scripts/ingest.py
import faiss, json, numpy as np
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

docs = [
    "FastAPI is a modern Python web framework for building APIs.",
    "FAISS is a library for efficient similarity search on vectors.",
    "Embeddings convert text into numerical vectors."
]

def embed(text):
    return client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    ).data[0].embedding

vectors = [embed(d) for d in docs]

index = faiss.IndexFlatL2(len(vectors[0]))
index.add(np.array(vectors).astype("float32"))

faiss.write_index(index, "data/index.faiss")

with open("data/docs.json", "w") as f:
    json.dump(docs, f)
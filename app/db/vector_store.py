import faiss
import numpy as np
import json

# I is a 2D array - I(n_queries, k)   as faiss supports multiple queries at a time  e.g I = [[4,2,1]]  ; n_queries --> number of query vectors we want to search, k --> number of results per query
# I[0]  --> results of first query, I[1] ---> results of second query so on..

class VectorStore:
    def __init__(self, index_path, docs_path):
        self.index = faiss.read_index(index_path)
        with open(docs_path) as f:
            self.docs = json.load(f)

    def search(self, query_vector, k=3):
        D, I = self.index.search(query_vector, k)     # D is Distance to nearest vectors , I is indices of nearest vectors
        return [self.docs[i] for i in I[0]]
    


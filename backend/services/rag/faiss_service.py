import faiss
import numpy as np

class FAISSService:
    def __init__(self, dimension: int = 1536):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(self.dimension)
    
    def add_snippets(self, embeddings: list[list[float]]):
        vectors = np.array(embeddings).astype('float32')
        self.index.add(vectors)
        
    def search(self, query_embedding: list[float], k: int = 5):
        query_vector = np.array([query_embedding]).astype('float32')
        distances, indices = self.index.search(query_vector, k)
        return distances, indices

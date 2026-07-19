import numpy as np
import faiss
import os
import pickle


class VectorStore:
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model
        self.index = None
        self.chunks = []

    def build_index(self, chunks):
        """Build FAISS index from list of chunk dicts with 'text' key."""
        self.chunks = chunks
        texts = [c["text"] for c in chunks]
        embeddings = self.embedding_model.encode(texts, show_progress_bar=False)
        embeddings = np.array(embeddings).astype("float32")

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)
        return self

    def search(self, query, k=3):
        """Search for top-k most similar chunks."""
        query_embedding = self.embedding_model.encode([query]).astype("float32")
        distances, indices = self.index.search(query_embedding, k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.chunks):
                results.append({
                    **self.chunks[idx],
                    "distance": float(distances[0][i])
                })
        return results

    def save(self, path):
        faiss.write_index(self.index, os.path.join(path, "faiss_index.bin"))
        with open(os.path.join(path, "chunks.pkl"), "wb") as f:
            pickle.dump(self.chunks, f)

    def load(self, path):
        self.index = faiss.read_index(os.path.join(path, "faiss_index.bin"))
        with open(os.path.join(path, "chunks.pkl"), "rb") as f:
            self.chunks = pickle.load(f)
        return self


from sentence_transformers import SentenceTransformer
import faiss
import os
import json

class PolicyEmbedder:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.texts = []

    def build_index(self, docs_folder="data/compliance_policies"):
        texts = []
        for fname in os.listdir(docs_folder):
            with open(os.path.join(docs_folder, fname), "r", errors="ignore") as f:
                texts.extend(f.readlines())
        self.texts = [t.strip() for t in texts if len(t.strip()) > 10]

        embeddings = self.model.encode(self.texts)
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

    def query(self, q, top_k=3):
        emb = self.model.encode([q])
        D, I = self.index.search(emb, top_k)
        return [self.texts[i] for i in I[0]]

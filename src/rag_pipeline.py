import os
import numpy as np
from sentence_transformers import SentenceTransformer
from src.config import TOP_K, EMBEDDING_MODEL
from pypdf import PdfReader


class RAGPipeline:

    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.chunks = []
        self.embeddings = None
        self.loaded_files = set()   # ✅ prevents duplicate ingestion

    def ingest_file(self, path):

        filename = os.path.basename(path)

        # ❌ skip if already loaded
        if filename in self.loaded_files:
            return

        text = ""

        try:
            if path.lower().endswith(".pdf"):
                reader = PdfReader(path)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            else:
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()

        except Exception as e:
            print("File error:", path, e)
            return

        if not text.strip():
            return

        self.loaded_files.add(filename)

        # chunking
        chunks = []
        for i in range(0, len(text), 500):
            chunk = text[i:i+500].strip()
            if chunk:
                chunks.append(chunk)

        # remove duplicate chunks
        chunks = list(set(chunks))

        for c in chunks:
            self.chunks.append({
                "text": c,
                "source": filename
            })

        self._embed()

    def _embed(self):

        if not self.chunks:
            return

        texts = [c["text"] for c in self.chunks]
        self.embeddings = self.model.encode(texts, normalize_embeddings=True)

    def retrieve(self, query):

        if self.embeddings is None or len(self.chunks) == 0:
            return [], []

        q_emb = self.model.encode([query], normalize_embeddings=True)[0]

        scores = np.dot(self.embeddings, q_emb)

        top_idx = np.argsort(scores)[::-1]

        results = []
        seen = set()
        top_scores = []

        for i in top_idx:

            chunk = self.chunks[i]
            source = chunk["source"]

            # avoid duplicate sources
            if source in seen:
                continue

            seen.add(source)
            results.append(chunk)
            top_scores.append(float(scores[i]))

            if len(results) == TOP_K:
                break

        return results, top_scores
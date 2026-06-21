import os
from typing import List, Dict

import chromadb
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from google import genai
from dotenv import load_dotenv

load_dotenv()


class RAGPipeline:

    def __init__(self, db_path="./chroma_db"):

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.chroma_client = chromadb.PersistentClient(path=db_path)

        self.collection = self.chroma_client.get_or_create_collection(
            name="support_docs"
        )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    def load_text_file(self, file_path):

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def load_pdf_file(self, file_path):

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

        return text

    def get_embedding(self, text):

        response = self.client.models.embed_content(
             model="gemini-embedding-001",
            contents=text
        )

        return response.embeddings[0].values

    def ingest_file(self, file_path):

        if file_path.endswith(".pdf"):
            text = self.load_pdf_file(file_path)
        else:
            text = self.load_text_file(file_path)

        chunks = self.splitter.split_text(text)

        for index, chunk in enumerate(chunks):

            embedding = self.get_embedding(chunk)

            self.collection.add(

                ids=[f"{os.path.basename(file_path)}_{index}"],

                embeddings=[embedding],

                documents=[chunk],

                metadatas=[

                    {
                        "source": os.path.basename(file_path)
                    }

                ]

            )

    def retrieve(self, query, top_k=3):

        count = self.collection.count()

        if count == 0:
            return []

        embedding = self.get_embedding(query)

        results = self.collection.query(

            query_embeddings=[embedding],

            n_results=min(top_k, count)

        )

        output = []

        docs = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for doc, meta, distance in zip(docs, metas, distances):

            output.append({

                "text": doc,

                "source": meta.get("source", ""),

                "score": round(1 - distance, 3)

            })

        return output


if __name__ == "__main__":

    rag = RAGPipeline()

    print("RAG Pipeline initialized successfully.")

    print("Documents in DB :", rag.collection.count())
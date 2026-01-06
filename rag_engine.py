import os
import pickle
import faiss
import numpy as np
import google.generativeai as genai
from embeddings import EmbeddingModel
from pdf_loader import extract_text_from_pdf, chunk_text

# Configuration
API_KEY_FILE = "api_key.txt"
INDEX_FILE = "faiss_index.bin"
CHUNKS_FILE = "chunks.pkl"
MODEL_NAME = "models/gemini-2.5-flash"

class RAGEngine:
    def __init__(self):
        self.api_key = self._load_api_key()
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(MODEL_NAME)
        else:
            self.model = None
            print("Warning: API Key not found. Please set it in api_key.txt")

        self.embedding_model = EmbeddingModel()
        self.dimension = 384
        self.index = None
        self.chunks = []
        self._load_index_and_chunks()

    def _load_api_key(self):
        try:
            with open(API_KEY_FILE, "r") as f:
                return f.read().strip()
        except FileNotFoundError:
            return None

    def _load_index_and_chunks(self):
        """Loads FAISS index and chunks from disk if they exist."""
        if os.path.exists(INDEX_FILE) and os.path.exists(CHUNKS_FILE):
            try:
                self.index = faiss.read_index(INDEX_FILE)
                with open(CHUNKS_FILE, "rb") as f:
                    self.chunks = pickle.load(f)
                print("Loaded existing knowledge base.")
            except Exception as e:
                print(f"Error loading index/chunks: {e}")
                self._init_index()
        else:
            self._init_index()

    def _init_index(self):
        """Initializes a new FAISS index."""
        self.index = faiss.IndexFlatL2(self.dimension)
        self.chunks = []

    def build_knowledge_base(self, pdf_files):
        """
        Builds the RAG knowledge base from uploaded PDF files.
        """
        all_text = ""
        for pdf_file in pdf_files:
            text = extract_text_from_pdf(pdf_file)
            all_text += text

        new_chunks = chunk_text(all_text)
        if not new_chunks:
            return False, "No text extracted from PDFs."

        # Generate embeddings
        embeddings = self.embedding_model.get_embeddings(new_chunks)
        
        # Reset index to avoid duplicates if rebuilding
        self._init_index()
        
        # Add to FAISS
        self.index.add(np.array(embeddings).astype('float32'))
        self.chunks = new_chunks

        # Save to disk
        try:
            faiss.write_index(self.index, INDEX_FILE)
            with open(CHUNKS_FILE, "wb") as f:
                pickle.dump(self.chunks, f)
            return True, f"Processed {len(new_chunks)} chunks successfully."
        except Exception as e:
            return False, f"Error saving index: {e}"

    def retrieve(self, query, top_k=3):
        """
        Retrieves top_k relevant chunks for a query.
        """
        if self.index is None or self.index.ntotal == 0:
            return []

        query_embedding = self.embedding_model.get_embedding(query)
        query_embedding = np.array([query_embedding]).astype('float32')
        
        distances, indices = self.index.search(query_embedding, top_k)
        
        results = []
        for i in range(top_k):
            idx = indices[0][i]
            if idx != -1 and idx < len(self.chunks):
                results.append(self.chunks[idx])
        
        return results

    def generate_answer(self, query, context_chunks):
        """
        Generates an answer using Gemini based on context.
        """
        if not self.model:
            return "Error: Gemini API key not configured."

        context_str = "\n\n".join(context_chunks)
        
        prompt = f"""You are a helpful assistant. Answer the user's question using ONLY the provided context below.
If the context is insufficient to answer the question, reply exactly: "I don’t know based on the provided documents."

Context:
{context_str}

Question:
{query}

Answer:"""

        generation_config = genai.types.GenerationConfig(
            candidate_count=1,
            max_output_tokens=512,
            temperature=0.2,
            top_p=0.95
        )

        try:
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            return response.text
        except Exception as e:
            return f"Error generating answer: {e}"

import streamlit as st
import os
from rag_engine import RAGEngine

# Page configuration
st.set_page_config(page_title="Gemini RAG Chatbot", layout="wide")

st.title("🤖 Gemini 2.5 Flash RAG Chatbot")
st.markdown("Upload PDFs, build a knowledge base, and ask questions grounded in your documents.")

# Initialize RAG Engine
@st.cache_resource
def get_rag_engine():
    return RAGEngine()

rag = get_rag_engine()

# Sidebar: Configuration & Upload
with st.sidebar:
    st.header("1. Upload Documents")
    uploaded_files = st.file_uploader(
        "Upload PDF files", 
        type=["pdf"], 
        accept_multiple_files=True
    )
    
    if st.button("Build Knowledge Base"):
        if not uploaded_files:
            st.error("Please upload at least one PDF file.")
        else:
            with st.spinner("Processing documents... Extracting text, chunking, and embedding..."):
                success, message = rag.build_knowledge_base(uploaded_files)
                if success:
                    st.success(message)
                else:
                    st.error(message)

    st.markdown("---")
    st.markdown("**Status:**")
    if rag.index is not None and rag.index.ntotal > 0:
        st.info(f"Knowledge Base Active: {rag.index.ntotal} chunks indexed.")
    else:
        st.warning("Knowledge Base Empty.")

    if not rag.model:
        st.error("API Key missing! Please check `api_key.txt`.")

# Main Interface: Chat
st.header("2. Ask a Question")

query = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if not query:
        st.warning("Please enter a question.")
    elif not rag.model:
        st.error("Gemini API is not configured. Check `api_key.txt`.")
    elif rag.index is None or rag.index.ntotal == 0:
        st.warning("The knowledge base is empty. Please upload documents and build the database first.")
    else:
        with st.spinner("Retrieving context and generating answer..."):
            # Retrieve
            retrieved_chunks = rag.retrieve(query)
            
            # Generate
            answer = rag.generate_answer(query, retrieved_chunks)
            
            # Display Answer
            st.subheader("Answer:")
            st.write(answer)
            
            # Display Sources
            with st.expander("View Retrieved Context (Transparency)"):
                for i, chunk in enumerate(retrieved_chunks):
                    st.markdown(f"**Chunk {i+1}:**")
                    st.text(chunk)
                    st.markdown("---")

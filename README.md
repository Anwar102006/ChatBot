# Gemini RAG Chatbot

## 1. Project Title and Description

**Project Name:** Gemini RAG Chatbot

**Description:**
This project is a production-ready Retrieval-Augmented Generation (RAG) chatbot built for the hackathon. It leverages Google's **Gemini 2.5 Flash** model to answer user questions based strictly on the content of uploaded PDF documents.

Key features include:
*   **PDF Ingestion:** Uploads and extracts text from multiple PDF files.
*   **Knowledge Base Construction:** chunks text, generates embeddings using `sentence-transformers`, and stores them in a FAISS vector index.
*   **RAG Pipeline:** Retrieves relevant context for user queries and generates grounded answers using Gemini 2.5 Flash.
*   **Interactive UI:** A clean, user-friendly interface built with **Streamlit** to upload docs, build the DB, and chat.
*   **Transparency:** Displays the exact text chunks retrieved for every answer.

## 2. Installation Instructions

### Prerequisites
*   **Python:** Version 3.9 or higher.
*   **Operating System:** Windows, macOS, or Linux.

### Installation Steps

1.  **Clone the repository** (if applicable) or navigate to the project directory:
    ```bash
    cd gemini_rag_chatbot
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    Run the following command to install all required libraries:
    ```bash
    pip install -r requirements.txt
    ```

## 3. Running the Project

### Local Development

To run the application locally, use the Streamlit CLI:

```bash
streamlit run app.py
```

This will automatically open the application in your default web browser at `http://localhost:8501`.

### Environment Variables
This project currently uses a file-based configuration (`api_key.txt`) for simplicity during the hackathon. Ensure this file is present as described in the Configuration section.

## 4. Configuration

### API Key Setup
The application requires a valid **Google Gemini API Key**.

1.  Obtain an API key from Google AI Studio.
2.  Create a file named `api_key.txt` in the root directory of the project.
3.  Paste **only** your API key into this file.

**Note:** `api_key.txt` is added to `.gitignore` to prevent accidental commit of sensitive credentials.

### File Structure
*   `app.py`: Main Streamlit application entry point.
*   `rag_engine.py`: Core logic for RAG pipeline (retrieval & generation).
*   `pdf_loader.py`: PDF text extraction and chunking utilities.
*   `embeddings.py`: Wrapper for embedding model generation.
*   `requirements.txt`: Python dependencies.
*   `faiss_index.bin` & `chunks.pkl`: Generated local knowledge base files (ignored by git).

## 5. GitHub Repository Setup

This project is initialized as a Git repository. A `.gitignore` file has been created to exclude sensitive files and build artifacts.

To verify the setup or re-initialize:
```bash
git init
```

The `.gitignore` includes:
*   `api_key.txt` (Security)
*   `faiss_index.bin` (Local Data)
*   `chunks.pkl` (Local Data)
*   `__pycache__/` (Python Bytecode)
*   `venv/` (Virtual Environment)

## 6. Deployment Instructions

### Streamlit Community Cloud
1.  Push this repository to GitHub.
2.  Log in to [Streamlit Community Cloud](https://streamlit.io/cloud).
3.  Connect your GitHub account and select this repository.
4.  **Important:** Since `api_key.txt` is not committed, you must use Streamlit's "Secrets" management.
    *   In the dashboard, go to App Settings > Secrets.
    *   Add your key: `GEMINI_API_KEY = "your-key-here"`.
    *   *Note: You would need to slightly modify `rag_engine.py` to read from `st.secrets` for this deployment method.*

### Docker (Optional)
You can containerize this application by creating a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 7. Contribution Guidelines

We welcome contributions! Please follow these steps:

1.  **Fork** the repository.
2.  Create a new branch for your feature or bugfix:
    ```bash
    git checkout -b feature/amazing-feature
    ```
3.  Commit your changes with clear messages.
4.  Push to your fork and submit a **Pull Request**.

### Code Style
*   Follow **PEP 8** guidelines for Python code.
*   Keep functions small and modular.
*   Add docstrings to new functions.

## 8. License Information

This project is licensed under the **MIT License**.

```text
MIT License

Copyright (c) 2024 [Your Name/Organization]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

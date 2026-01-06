import PyPDF2

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from a PDF file object.
    
    Args:
        pdf_file: A file-like object (e.g., from st.file_uploader)
        
    Returns:
        str: The full extracted text from the PDF.
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def chunk_text(text, chunk_size=300, overlap=50):
    """
    Splits text into chunks of a specific size with overlap.
    
    Args:
        text (str): The input text to chunk.
        chunk_size (int): The maximum size of each chunk.
        overlap (int): The number of overlapping characters between chunks.
        
    Returns:
        list of str: A list of text chunks.
    """
    if not text:
        return []
    
    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        
        # If we reached the end, break
        if end >= text_len:
            break
            
        # Move start pointer forward, accounting for overlap
        start += (chunk_size - overlap)
        
    return chunks

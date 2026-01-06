from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingModel:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """
        Initializes the sentence transformer model.
        """
        self.model = SentenceTransformer(model_name)

    def get_embedding(self, text):
        """
        Generates an embedding for a single string.
        
        Args:
            text (str): Input text.
            
        Returns:
            np.array: Embedding vector.
        """
        return self.model.encode(text)

    def get_embeddings(self, texts):
        """
        Generates embeddings for a list of strings.
        
        Args:
            texts (list of str): Input texts.
            
        Returns:
            np.array: Embedding vectors.
        """
        return self.model.encode(texts)

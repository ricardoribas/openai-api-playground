import numpy as np
from typing import List, Tuple
from openai import OpenAI

def cosine_similarity(vec1, vec2):
    """Calculate cosine similarity between two vectors"""
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)
    
    dot_product = np.dot(vec1, vec2)
    magnitude1 = np.linalg.norm(vec1)
    magnitude2 = np.linalg.norm(vec2)
    
    return dot_product / (magnitude1 * magnitude2)

class SemanticSearch:
    def __init__(self):
        self.client = OpenAI()

        self.documents = []
        self.embeddings = []
    
    def add_documents(self, documents: List[str]):
        """Add documents to the search index"""
        print(f"Adding {len(documents)} documents to index...")
        
        for doc in documents:
            self.documents.append(doc)
            embedding = self.get_embedding(doc)
            self.embeddings.append(embedding)
        
        print(f"Index now contains {len(self.documents)} documents")
    
    def get_embedding(self, text: str):
        """Get embedding for a text"""
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
    
    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """Search for most relevant documents"""
        query_embedding = self.get_embedding(query)
        
        # Calculate similarities
        similarities = []
        for i, doc_embedding in enumerate(self.embeddings):
            similarity = cosine_similarity(query_embedding, doc_embedding)
            similarities.append((self.documents[i], similarity))
        
        # Sort by similarity and return top results
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]

# Create and populate search engine
search_engine = SemanticSearch()

# Sample knowledge base
documents = [
    "Python is a high-level programming language known for its simplicity and readability.",
    "Machine learning algorithms can identify patterns in large datasets automatically.",
    "React is a JavaScript library for building user interfaces, especially web applications.",
    "Artificial intelligence is revolutionizing industries from healthcare to transportation.",
    "Database management systems store and organize data efficiently for applications.",
    "Cloud computing provides on-demand access to computing resources over the internet.",
    "Cybersecurity protects digital systems from unauthorized access and cyber threats.",
    "Web development involves creating websites and web applications using various technologies."
]

search_engine.add_documents(documents)

# Test different types of searches
queries = [
    "programming languages",
    "AI and ML",
    "building websites",
    "data storage",
    "online security"
]

for query in queries:
    print(f"\nSearch: '{query}'")
    results = search_engine.search(query, top_k=2)
    
    for doc, similarity in results:
        print(f"  {similarity:.3f}: {doc}")
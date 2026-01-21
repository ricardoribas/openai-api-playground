import numpy as np
from openai import OpenAI

client = OpenAI()

def get_embedding(text, model="text-embedding-3-small"):
    """Helper function to get embeddings"""
    response = client.embeddings.create(
        model=model,
        input=text
    )
    return response.data[0].embedding

def cosine_similarity(vec1, vec2):
    """Calculate cosine similarity between two vectors"""
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)

    dot_product = np.dot(vec1, vec2)
    magnitude1 = np.linalg.norm(vec1)
    magnitude2 = np.linalg.norm(vec2)

    return dot_product / (magnitude1 * magnitude2)

texts = [
    "I love programming in Python",
    "Python coding is amazing",
    "I enjoy cooking Italian food",
    "Software development with Python"
]

embeddings = [get_embedding(text) for text in texts]

for i, text1 in enumerate(texts):
    for j, text2 in enumerate(texts):
        if (i < j):
            similarity = cosine_similarity(embeddings[i], embeddings[j])
            print(f"'{text1}' vs '{text2}': {similarity: .3f}")
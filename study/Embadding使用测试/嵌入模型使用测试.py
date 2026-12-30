import os

import dotenv
from numpy.linalg import norm

dotenv.load_dotenv()

from langchain_openai import OpenAIEmbeddings
import numpy as np


def cosine_similarity(vec1: list, vec2: list) -> float:
    dot = np.dot(vec1, vec2)

    norm1 = norm(vec1)
    norm2 = norm(vec2)

    return dot / (norm1 * norm2)


emba = OpenAIEmbeddings(
    model="embedding-3",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
)

embed_query = emba.embed_query("I'm kai,I love basketball")
print(embed_query)
print(len(embed_query))

document_vector = emba.embed_documents([
    "I'm kai, I keep hungry,keep foolish",
    "I'm kai,I love basketball",
    "never ever give up",
])

print(len(document_vector))
print("向量1与向量2", cosine_similarity(document_vector[0], document_vector[1]))
print("向量1与向量3", cosine_similarity(document_vector[0], document_vector[2]))

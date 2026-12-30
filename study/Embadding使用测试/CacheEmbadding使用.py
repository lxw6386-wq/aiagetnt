import os
import time

t_start = time.perf_counter()

import dotenv

t1 = time.perf_counter()

from numpy.linalg import norm
import numpy as np

t2 = time.perf_counter()

from langchain_classic.embeddings import CacheBackedEmbeddings
from langchain_classic.storage import LocalFileStore

t3 = time.perf_counter()

from langchain_openai import OpenAIEmbeddings

t4 = time.perf_counter()

dotenv.load_dotenv()
t5 = time.perf_counter()

emba = OpenAIEmbeddings(
    model="embedding-3",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
)
t6 = time.perf_counter()

cache_backed_embeddings = CacheBackedEmbeddings.from_bytes_store(
    emba,
    LocalFileStore("./cache/"),
    namespace=emba.model,
    query_embedding_cache=True,
)
t7 = time.perf_counter()

print(f"dotenv import: {t1 - t_start:.3f}s")
print(f"numpy import: {t2 - t1:.3f}s")
print(f"langchain_classic import: {t3 - t2:.3f}s")
print(f"langchain_openai import: {t4 - t3:.3f}s")
print(f"dotenv load: {t5 - t4:.3f}s")
print(f"OpenAIEmbeddings init: {t6 - t5:.3f}s")
print(f"CacheBackedEmbeddings init: {t7 - t6:.3f}s")

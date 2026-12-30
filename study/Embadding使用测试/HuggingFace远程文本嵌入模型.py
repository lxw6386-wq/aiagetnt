import dotenv

dotenv.load_dotenv()
from langchain_huggingface import HuggingFaceEndpointEmbeddings

embadding = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",
)

query_vector = embadding.embed_query("Hi ,I'm kai")
print(query_vector)

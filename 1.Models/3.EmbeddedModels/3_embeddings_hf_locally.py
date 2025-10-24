from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", encode_kwargs={'normalize_embeddings': True})

vect = embedding.embed_query("What is the capital of India?")
print("________________________________ Query Embedding_______________________________")

print(vect)

print()
print("________________________________Document Embedding_______________________________")

doc  = ["India is a country", "The capital of India is New Delhi", "Mumbai is the financial center of India.", "The official language of India is Hindi.", "India has a rich cultural heritage."]


vect2 = embedding.embed_documents(doc)
print(vect2)

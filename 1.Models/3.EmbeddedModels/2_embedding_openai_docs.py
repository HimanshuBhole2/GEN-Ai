from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv  
load_dotenv()

embeddings = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)


docs = [
    "India is a country in South Asia.",
    "The capital of India is New Delhi.",
    "Mumbai is the financial center of India.",
    "The official language of India is Hindi.",
    "India has a rich cultural heritage."
]

result = embeddings.embed_documents(docs)
print(result)

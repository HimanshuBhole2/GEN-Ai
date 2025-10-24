from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load Env and embedding model

load_dotenv()
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", encode_kwargs={'normalize_embeddings': True})


# Here Document and Query 

query = "Tell me about Virat Kohli"

doc = [
    "Sachin Tendulkar is known as the 'God of Cricket' for his unmatched batting records and consistency.",
    "Virat Kohli is celebrated for his aggressive batting style and remarkable chase mastery.",
    "Rohit Sharma is famous for his effortless stroke play and multiple double centuries in ODIs.",
    "MS Dhoni is revered as the 'Captain Cool' who led India to all major ICC trophies.",
    "Rahul Dravid, 'The Wall' of Indian cricket, was known for his patience and solid defense.",
    "Sourav Ganguly, the 'Prince of Kolkata', transformed India into a fearless cricketing side.",
    "Yuvraj Singh is remembered for his explosive batting and his six sixes in an over against England.",
    "Kapil Dev led India to its first World Cup victory in 1983 with his all-round brilliance.",
    "Anil Kumble, India's legendary leg-spinner, was known for his accuracy and fierce determination.",
    "Jasprit Bumrah is India’s premier fast bowler, known for his deadly yorkers and consistency.",
    "Ravichandran Ashwin is a master spinner renowned for his clever variations and cricketing intellect.",
    "Hardik Pandya is India’s dynamic all-rounder, bringing balance with his big hitting and pace bowling.",
    "KL Rahul is known for his elegant batting and adaptability across formats.",
    "Rishabh Pant is an explosive wicketkeeper-batsman who can change games in minutes.",
    "Shikhar Dhawan, 'Gabbar' of Indian cricket, is known for his aggression and solid starts in ODIs.",
    "Mohammed Shami is a key fast bowler with the ability to swing the ball both ways.",
    "Suresh Raina was India’s reliable middle-order batsman and a brilliant fielder.",
    "Ajinkya Rahane is respected for his calm temperament and vital overseas performances.",
    "Ravindra Jadeja is a world-class all-rounder, known for his sharp fielding and tight bowling.",
    "Zaheer Khan was India’s spearhead pacer, leading the attack with skill and control in the 2000s."
]


# Embedding for Query and Document

doc_embedding = embedding.embed_documents(doc)
query_embedding = embedding.embed_query(query)


# Cosine Similarity Calculation
similarity = cosine_similarity([query_embedding], doc_embedding).flatten()

print("Similarity Scores:", similarity)


index,similarity_score = sorted(enumerate(similarity), key=lambda x: x[1], reverse=True)[0]

print("\nMost Similar Document:\n")
print(f"Document: {doc[index]}\nSimilarity Score: {similarity_score}")

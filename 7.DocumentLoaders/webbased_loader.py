from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
# Load a web page
loader = WebBaseLoader("https://en.wikipedia.org/wiki/Artificial_intelligence")
documents = loader.load()

print(documents[0].page_content)  # Print first 1000 characters

from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader

# Load all PDF files from a directory
loader = DirectoryLoader(path= "books", glob="*.pdf", loader_cls=PyPDFLoader)

# Normal loading 
# documents = loader.load() 
# 


# Lazy loading
docs = loader.lazy_load()


for doc in docs:
    print(doc.metadata)
    
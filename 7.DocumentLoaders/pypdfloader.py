from langchain_community.document_loaders import PyPDFLoader


# Load a PDF file
loader = PyPDFLoader("dl-curriculum.pdf")
documents = loader.load()
print(documents)
print(documents[0].metadata)



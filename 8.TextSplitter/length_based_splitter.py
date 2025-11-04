from tkinter.ttk import Separator
from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter


text = """LangChain is a framework for developing applications powered by language models. It can be used for chatbots, Generative Question-Answering (GQA), summarization, and much more.
LangChain provides a standard interface for all LLMs, as well as a standard interface for chains. Chains are sequences of calls to LLMs or other utilities. Chains can be simple, like a single call to an LLM, or complex, like a multi-step chain that involves several calls to different LLMs and other utilities.
"""

text_splitter = CharacterTextSplitter(separator="",chunk_size=100, chunk_overlap=10)
chunks = text_splitter.split_text(text)
print("CharacterTextSplitter Chunks:")
for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:\n{chunk}\n")   
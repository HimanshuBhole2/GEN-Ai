from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()
# Load a text file
loader = TextLoader("cricket.txt", encoding="utf8")
documents = loader.load()

print(documents[0].page_content)
print(documents[0].metadata)


# Here is the prompt template define
template = PromptTemplate(
    
    template= "Summarize me the follwing Poem : {text}",
    input_variables= ["text"]
    
    )


# Initialize the LLM
llm = ChatOpenAI()

# Initialize the output parser
parser = StrOutputParser()
# Generate a summary for the loaded document
# Make the chain
chain = template | llm | parser
summary = chain.invoke({"text": documents[0].page_content})
print("Summary:", summary)

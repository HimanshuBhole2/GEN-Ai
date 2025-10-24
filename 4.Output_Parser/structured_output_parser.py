from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_huggingface import HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
os.environ['HF_HOME'] = 'D:/huggingface_cache'

# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation"
# )

llm= ChatOpenAI(model_name="gpt-4", temperature=0)


schema = [
    ResponseSchema(name="Fact 1", description="Give me description about Fact 1"),
    ResponseSchema(name="Fact 2", description="Give me description about Fact 2"),
    ResponseSchema(name="Fact 3", description="Give me description about Fact 3"),
    ResponseSchema(name="Fact 4", description="Give me description about Fact 4"),
    ResponseSchema(name="Fact 5", description="Give me description about Fact 5")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template="Give 5 facts about the {topic}\n{format_instructions}",
    input_variables=["topic"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

chain = template | llm | parser

result = chain.invoke({"topic": "Black Hole"})
print(result)

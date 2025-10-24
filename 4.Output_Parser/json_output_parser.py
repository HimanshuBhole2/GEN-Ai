from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from dotenv import load_dotenv
import os

load_dotenv()

os.environ['HF_HOME'] = 'D:/huggingface_cache'

  # Setting a custom cache directory
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm)

parser = JsonOutputParser()

template1 = PromptTemplate(template="Give 5 facts about the {topic} /n {format_instructions}", input_variables=["topic"], partial_variables={"format_instructions" : parser.get_format_instructions()})


chain = template1 | model | parser | model | parser

result = chain.invoke({"topic": "Black Hole"})

print(result)
print(type(result))
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os


load_dotenv()
os.environ['HF_HOME'] = 'D:/huggingface_cache'

  # Setting a custom cache director
  # Setting a custom cache directory
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
        temperature=0.7,
        max_new_tokens=100
    )
)

model = ChatHuggingFace(llm=llm)
parser = StrOutputParser()

template1 = PromptTemplate(template="Give me Detailed Report on the {topic}",
    input_variables=["topic"])

template2 = PromptTemplate(template="Give the 5 Line Summary on the following text /n  {text}",
    input_variables=["text"])


chain = template1 | model | parser | template2 | model | parser

result = chain.invoke({"topic": "Black Hole"})

print(result)


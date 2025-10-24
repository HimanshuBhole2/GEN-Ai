from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv


load_dotenv()

model = ChatOpenAI(model_name="gpt-4")

parser = StrOutputParser()

template1 = PromptTemplate(template="Give me Detailed Report on the {topic}",input_variables=["topic"])

template2 = PromptTemplate(template="Give the 5 Line Summary on the following text /n  {text}",input_variables=["text"])


chain = template1 | model | parser | template2 | model | parser

result = chain.invoke({"topic": "Cricket"})

print(result)

chain.get_graph().print_ascii()

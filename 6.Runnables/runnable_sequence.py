from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableSequence
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()
prompt = PromptTemplate(
    template='Tell me a joke about {topic}',  input_variables=['topic']
)

parser = StrOutputParser()

sequence = RunnableSequence(prompt, model, parser)

print(sequence.invoke({'topic': 'computers'}))


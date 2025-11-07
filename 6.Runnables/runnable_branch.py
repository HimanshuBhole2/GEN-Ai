from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableSequence, RunnableBranch, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()

# Prompts Here
prompt1 = PromptTemplate(
    template='Give me detailed Report about  {topic}',  input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Summarize the key points of the report on {topic} \n in points list example 1. .... \n2. .... \n3. ....',  input_variables=['topic']
)


parser = StrOutputParser()

# Here We are using the first chain 
chain1 = RunnableSequence(prompt1, model, parser)

# Here We are using the second chain Which works on condition 
chain2  = RunnableBranch(
    (lambda x: len(x.split()) > 200, prompt2 | model | parser),
    RunnablePassthrough()
)

final_chain  = RunnableSequence(chain1, chain2)


# Invoking the final chain
print(final_chain.invoke({'topic': 'Russia Ukraine War and India Pakistan War 2025 Whose Mistake Russia Is It? or Ukraine Is It? and About India Pakistan War, Is its india Mistake or Pakistan Mistake?'}))

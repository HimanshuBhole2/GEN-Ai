from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableSequence
from langchain.schema.runnable import RunnableParallel
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

model = ChatOpenAI()
prompt1 = PromptTemplate(
    template='Give me the post on the x about topic /n {topic}',  input_variables=['topic']
)
parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Give me the post on the linkdin about topic : {topic}',  input_variables=['topic']
)

chain = RunnableParallel({
    "post_x": RunnableSequence(
        prompt1,
        model,
        parser
    ),
    "post_linkedin": RunnableSequence(
        prompt2,
        model,
        parser
    )
})


print(chain.invoke({'topic': 'Artificial Intelligence'}))
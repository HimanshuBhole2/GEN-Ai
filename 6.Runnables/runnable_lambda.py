from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableSequence, RunnableLambda, RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI()
prompt = PromptTemplate(
    template='Tell me a joke about {topic}',  input_variables=['topic']
)

parser = StrOutputParser()


# Lambda To Find No Of Words in the Joke
def count_words(joke: str) -> int:
    return len(joke.split())


parallel_chain = RunnableParallel({
    "Joke": RunnablePassthrough(),
    "Word_Count": RunnableLambda(count_words)
})


main_chain = RunnableSequence(prompt, model, parser, parallel_chain)

print(main_chain.invoke({'topic': 'computers'}))
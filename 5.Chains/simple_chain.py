from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field



load_dotenv()

class Person(BaseModel):
    name: str = Field( description="The full name of the person")
    age: int = Field(gt=8,description="The age of the person in years")
    occupation: str = Field(description="The occupation of the person")


parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Provide details about a person including their name, age, and occupation belong to {region}.\n{format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

llm = ChatOpenAI(model_name="gpt-4", temperature=0)


chain = template | llm | parser

result = chain.invoke({"region": "Europe"})
print(result)
from langchain_core.prompts import ChatPromptTemplate


template = ChatPromptTemplate([
    ('system','You are a professional {role}'),
    ('user' , 'What is {topic} means')
])

prompt = template.invoke({"role": "Data Scientist", "topic": "AI"})

print(prompt)
from langchain.schema.runnable import RunnableParallel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os
from langchain_core.output_parsers import StrOutputParser



load_dotenv()

# Loading Models
os.environ['HF_HOME'] = 'D:/huggingface_cache'

  # Setting a custom cache directory
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
)

model1 = ChatHuggingFace(llm=llm)

model2 = ChatOpenAI(model_name="gpt-4")


# Defining Prompts
prompt1 = PromptTemplate(template = "Give me Short notes on the topic \n {topic}", input_variables=["topic"])
prompt2 = PromptTemplate(template = "Give me the 5 quizz question  and their answers on the topic \n {topic}", input_variables=["topic"])
prompt3 = PromptTemplate(template = "Merge the provided quizz and topic in single document - >  \n quiz is {quiz} and topic is {notes}", input_variables=["notes", "quiz"])

# Creating Parsers

parser = StrOutputParser()

# Creating Chains

chain = RunnableParallel(
    {     "notes" :   prompt1 | model1 | parser,
       "quiz" : prompt2 | model2 | parser
    }
) 

text = """
Support Vector Machine (SVM) is a supervised machine learning algorithm used for classification and regression tasks. It tries to find the best boundary known as hyperplane that separates different classes in the data. It is useful when you want to do binary classification like spam vs. not spam or cat vs. dog.

The main goal of SVM is to maximize the margin between the two classes. The larger the margin the better the model performs on new and unseen data.

support_vectors_hyperplane.webpsupport_vectors_hyperplane.webp
Key Concepts of Support Vector Machine
Hyperplane: A decision boundary separating different classes in feature space and is represented by the equation wx + b = 0 in linear classification.
Support Vectors: The closest data points to the hyperplane, crucial for determining the hyperplane and margin in SVM.
Margin: The distance between the hyperplane and the support vectors. SVM aims to maximize this margin for better classification performance.
Kernel: A function that maps data to a higher-dimensional space enabling SVM to handle non-linearly separable data.
Hard Margin: A maximum-margin hyperplane that perfectly separates the data without misclassifications.
Soft Margin: Allows some misclassifications by introducing slack variables, balancing margin maximization and misclassification penalties when data is not perfectly separable.
C: A regularization term balancing margin maximization and misclassification penalties. A higher C value forces stricter penalty for misclassifications.
Hinge Loss: A loss function penalizing misclassified points or margin violations and is combined with regularization in SVM.
Dual Problem: Involves solving for Lagrange multipliers associated with support vectors, facilitating the kernel trick and efficient computation.
"""

bigChain = chain | prompt3 | model2 | parser

result = bigChain.invoke({"topic": text})

print(result)

bigChain.get_graph().print_ascii()


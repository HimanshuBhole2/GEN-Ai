from typing import TypedDict, Annotated, Literal, Optional
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
import re
from dotenv import load_dotenv
load_dotenv()


model = ChatOpenAI(model='gpt-4')

class Reviews(BaseModel):
    summary: str = Field(..., description="A concise summary of the reviews")
    sentiment : Literal['positive', 'negative', 'neutral'] = Field(..., description="The overall sentiment of the reviews")
    prons : Optional[list[str]] = Field(None, description="A list of positive aspects mentioned in the reviews")
    cons : Optional[list[str]] = Field(None, description="A list of negative aspects mentioned in the reviews")
    name : str = Field(..., description="The name reviewer")

structured_model = model.with_structured_output(Reviews)


reviews = [
   "I am neha verma and I bought the Abbibas UltraStride two months ago, mainly for my morning jogs and casual wear. The shoes exceeded my expectations in terms of comfort and breathability — I can easily wear them for hours without any foot fatigue. The cushioning feels premium, and the design is sleek enough to pair with both sportswear and jeans. Pros: Excellent comfort, modern and stylish design, soft inner lining, suitable for both running and casual use. Cons: The outer mesh attracts dust quickly and needs frequent cleaning, and the white sole scuffs easily.",
   "After hearing so much hype, I decided to give the Abbibas AeroBoost a try, and overall, it’s been a good experience. These shoes provide incredible bounce and shock absorption, making them ideal for gym sessions and sprint workouts. However, after a month of use, I noticed slight wear near the heel area. It’s not a dealbreaker, but something worth noting for frequent runners. Pros: Superb cushioning, stylish look, perfect grip for indoor workouts. Cons: Heel fabric shows signs of wear quickly, and the sizing runs half a size smaller than expected."
]


reviews_with_sentiment = []

count = 0
for review in reviews:
    result = structured_model.invoke(review)
    reviews_with_sentiment.append(result)
    count += 1
    print(f"Processed {count}/{len(reviews)} reviews", end='\r')
    
count = 0


print("reviews_with_sentiment:", reviews_with_sentiment)
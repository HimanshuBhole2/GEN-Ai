from pydantic import BaseModel, Field
from typing import Optional


class Student(BaseModel):
    id: int = Field(..., description="The unique identifier for the student")
    name: str = Field(..., description="The full name of the student")
    age: Optional[int] = Field(None, description="The age of the student")


student1 = Student(id=1, name="Alice", email="alice@example.com", age=20)

print(student1)


print(student1.model_dump_json())
from typing import TypedDict


class User(TypedDict):
    id: int
    name: str
    email: str


user1 : User = {
    'id': 1, 'name': 'Alice', 'email': 'alice@example.com' }

print(user1)


user2 : User = {
    'id': 2, 'name': 'Bob', 'email': 'bob@example.com' }    

print(user2)
from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

class User(BaseModel):
    name:str
    age: int

@app.post("/user")
def reg_user(user: User):
    return{"message": f"hi {user.name}, your {user.age} old"}

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/")
def test_endpoint():
    return {"message": "Hello, World!"} 

@app.get('/blog')
def show(limit,published:bool):
    if published==True:
        return f"{limit} of the values and it is published"
    else:
        return 'Not published'
@app.get("/blog/{id}")
def show(id:int):
    return f"Your id is {id}"

@app.get("/blog/{id}/comments")
def show(id: int, limit: int = 5):
    comments = [
        "c1", "c2", "c3", "c4", "c5",
        "c6", "c7", "c8", "c9", "c10",
        "c11", "c12"
    ]

    return comments[id:limit]

class Blog(BaseModel):
    title: str
    body: str
    published:Optional[bool]

@app.post("/blog")
def create_blog(request:Blog):
    return {"message": f"Blog {request.title} created"}

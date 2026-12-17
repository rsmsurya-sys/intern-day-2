from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI & ML Blog API")

class Blog(BaseModel):
    title: str
    content: str

blogs = {}

@app.get("/")
def home():
    return {"message": "Welcome to Blog API"}

@app.post("/blogs/{id}")
def create(id: int, blog: Blog):
    blogs[id] = blog
    return {"message": "Blog created"}

@app.get("/blogs")
def read():
    return blogs

@app.put("/blogs/{id}")
def update(id: int, blog: Blog):
    blogs[id] = blog
    return {"message": "Blog updated"}

@app.delete("/blogs/{id}")
def delete(id: int):
    blogs.pop(id, None)
    return {"message": "Blog deleted"}
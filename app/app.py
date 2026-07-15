from fastapi import FastAPI,HTTPException
from app.schema import postCreate,postResponse
from app.db import create_db_and_tables,Post,get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespasn(app:FastAPI):
    await create_db_and_tables()
    yield
    #Cleanup



app = FastAPI(lifespan=lifespasn)

text_post = {
    1: {
        "title": "Introduction to Python",
        "content": "Python is a versatile programming language used for web development, AI, data science, and automation."
    },
    2: {
        "title": "Getting Started with FastAPI",
        "content": "FastAPI is a modern Python framework for building fast and efficient REST APIs."
    },
    3: {
        "title": "Understanding Dictionaries",
        "content": "Dictionaries store data as key-value pairs, allowing fast lookups and easy data organization."
    },
    4: {
        "title": "Learning LangChain",
        "content": "LangChain provides tools and abstractions for building applications powered by large language models."
    },
    5: {
        "title": "What is RAG?",
        "content": "Retrieval-Augmented Generation combines external knowledge retrieval with LLMs to improve response quality."
    },
    6: {
        "title": "Introduction to Machine Learning",
        "content": "Machine learning enables computers to learn patterns from data and make predictions without explicit programming."
    },
    7: {
        "title": "Deep Learning Basics",
        "content": "Deep learning uses neural networks with multiple layers to solve complex tasks like image recognition."
    },
    8: {
        "title": "Building AI Agents",
        "content": "AI agents can reason, use tools, remember context, and perform multi-step tasks autonomously."
    },
    9: {
        "title": "Working with APIs",
        "content": "APIs allow different software applications to communicate and exchange data over a network."
    },
    10: {
        "title": "Deploying Python Applications",
        "content": "Python applications can be deployed using Docker, cloud platforms, or web servers like Uvicorn."
    }
}

@app.get("/posts")
def get_all_posts(limit:int=None):
    if limit:
        return list(text_post.values())[:limit]
    return text_post
    
@app.post("/posts/{id}")
def get_post_by_id(id: int):
    if id not in text_post:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_post[id]
        
@app.post("/posts")
def create_post(post:postCreate)->postResponse:
    new_post = {"title":post.title,"content":post.content}
    text_post[max(text_post.keys())+1]=new_post
    return new_post
from fastapi import FastAPI,HTTPException,File,UploadFile,Depends,Form
from app.schema import postCreate,postResponse
from app.db import create_db_and_tables,Post,get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select

from app.images import imagekit

@asynccontextmanager
async def lifespasn(app:FastAPI):
    await create_db_and_tables()
    yield
    #Cleanup



app = FastAPI(lifespan=lifespasn)

@app.post("/upload") #endpoint to create a file 
async def upload_file(
    caption:str = Form(...),
    file: UploadFile = File(...),
    db:AsyncSession = Depends(get_async_session)
):
    post = Post(
        caption = caption,
        url = "dummy_url",
        file_type = "photo",
        file_name = "dummy_name"
    )

    db.add(post) #staging the data/information (like git add)
    await db.commit() #save the changes in the database (like git commit)
    await db.refresh(post) #get the data/information after commit
    return post


@app.get("/feed") #end point to get all my files 
async def get_feed(
    db:AsyncSession = Depends(get_async_session)
):
    result = await db.execute(select(Post).order_by(Post.created_at.desc()))
    posts = [row[0] for row in result.all()]

    posts_data = []

    for post in posts:
        posts_data.append(
            {
            "id":str(post.id),
            "caption":post.caption,
            "url":post.url,
            "created_at":post.created_at,
            "file_type":post.file_type,
            "file_name":post.file_name
            }
        )

    return {"posts":posts_data}
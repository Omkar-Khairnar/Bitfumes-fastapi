from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

@app.get('/')
async def root():  
    return {"message": "hey"}

@app.get('/blog/{id}')
async def getBlogByID(id:int):
    return {'msg' : f'Current blog Id is {id}'}

# @app.get('/blogs?limit=10&published=true')
@app.get('/blogs/{limit}')
async def getBlogs(limit:int  , published:bool = False , sort: Optional[str] = None):
    if published:
        return {'data' : f'{limit} published blogs fetched from DB'}
    return {'data' : f'{limit} blogs fetched from DB'}


class Blog(BaseModel):
    title : str
    body : str
    published : Optional[str] = 'Just now'
    



@app.post('/blog')
async def createBlog(request : Blog):
    return {'msg' : f'blog with title {request.body.title} is created'}
    
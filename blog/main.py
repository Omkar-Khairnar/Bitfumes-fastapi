from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas, models
from .database import engine, SessionLocal
from sqlalchemy.orm import Session


app = FastAPI()

models.Base.metadata.create_all(engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    


@app.post('/create-blog', status_code=status.HTTP_201_CREATED)
def  createBlog(request : schemas.Blog, db:Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title, body = request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    
    return new_blog

@app.get('/get-all-blogs')
def getBlogs(db:Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

# **** One way of showing the status code , also can overwrite in the response status code ****
# @app.get('/get-blog-by-id/{id}', status_code=status.HTTP_200_OK)
# def getBlogById(id:int, response:Response, db:Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()

#     if not blog:
#         response.status_code = status.HTTP_404_NOT_FOUND
#         return {'msg': f'Blog with Id {id} is not present'}
#     return blog


@app.get('/get-blog-by-id/{id}', status_code=status.HTTP_200_OK)
def getBlogById(id:int, response:Response, db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with Id {id} is not present')
    return blog
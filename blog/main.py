from fastapi import FastAPI,Depends,status,Response,HTTPException
from . import schemas,models
from .database import engine, SessionLocal
from .routers import blog,user,authentication

models.Base.metadata.create_all(bind=engine)

app=FastAPI()

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)


# pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")

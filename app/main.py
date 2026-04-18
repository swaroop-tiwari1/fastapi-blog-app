from fastapi import FastAPI
from app.database.session import engine, Base
from app.models import user, blog, like
from app.api import user_routes, blog_routes

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)
app.include_router(blog_routes.router)
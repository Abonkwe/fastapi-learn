from fastapi import FastAPI, HTTPException
from app.schemas import PostCreateResponse
from app.db import Post, get_async_session, create_db_and_tables
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI()

# @app.get("/")
# async def hello_world():
#     return {"message": "Hello World"}


text_posts = {
    1: {"title": "The First Byte", "content": "Hello world! This is the inaugural post of our new API."},
    2: {"title": "FastAPI Power", "content": "Exploring the asynchronous capabilities and automatic documentation features."},
    3: {"title": "Database Setup", "content": "Tips and tricks for connecting FastAPI to PostgreSQL or MongoDB."},
    4: {"title": "Schema Validation with Pydantic", "content": "How Pydantic ensures data integrity for incoming requests."},
    5: {"title": "Middleware Magic", "content": "Implementing custom middleware for logging and CORS configuration."},
    6: {"title": "Testing Endpoints", "content": "A guide to using the TestClient for robust unit testing of API routes."},
    7: {"title": "Deployment Strategy", "content": "From Uvicorn to Gunicorn: scaling your FastAPI application."},
    8: {"title": "Asynchronous Programming", "content": "Understanding `async` and `await` and how they boost performance."},
    9: {"title": "Frontend Integration", "content": "How to consume this API using JavaScript's Fetch or Axios."},
    10: {"title": "The Wrap-Up", "content": "Summarizing the key takeaways from the first 10 development posts."}
}

@app.get("/posts/")
async def posts(limit: int = None):

    if limit:
        return {key: text_posts[key] for key in list(text_posts)[:limit]}
    
    return text_posts

@app.get("/posts/{post_id}")
async def get_post(post_id: int) -> PostCreateResponse:

    if post_id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return text_posts.get(post_id, {"error": "Post not found"})


@app.post("/posts")
async def create_post(post: PostCreateResponse) -> PostCreateResponse:

    new_post = { "title": post.title, "content": post.content }
    text_posts[len(text_posts) + 1] = new_post

    return new_post
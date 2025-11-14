from fastapi import FastAPI
from .routers import books, reviews
from .db import Base, engine

app = FastAPI()

app.include_router(books.router)
app.include_router(reviews.router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

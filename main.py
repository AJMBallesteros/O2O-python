from fastapi import FastAPI
from src.books.infrastructure.api.v1.book_router import router as book_router

app = FastAPI(
    title="Openlibrary O2O tech challenge",
    description="Technical challenge using DDD, Hexagonal Architecture and Unit Test",
    version="1.0.0",
)

app.include_router(book_router)

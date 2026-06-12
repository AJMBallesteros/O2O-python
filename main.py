from fastapi import FastAPI
from src.books.infrastructure.api.v1.book_router import router as book_router

app = FastAPI(
    title="Openlibrary Hexagonal API",
    description="Prueba técnica aplicando DDD, Arquitectura Hexagonal y Caché",
    version="1.0.0",
)

app.include_router(book_router)

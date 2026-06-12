from fastapi import FastAPI
from src.books.infrastructure.api.v1.book_router import router as book_router

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


app = FastAPI(
    title="Openlibrary Hexagonal API",
    description="Prueba técnica aplicando DDD, Arquitectura Hexagonal y Caché",
    version="1.0.0",
)

# Registramos las rutas
app.include_router(book_router)

from pydantic import BaseModel
from src.books.infrastructure.api.v1.responses.person_response import PersonResponse


class BookResponse(BaseModel):
    id: str
    title: str
    subjects: list[str]
    authors: list[PersonResponse]

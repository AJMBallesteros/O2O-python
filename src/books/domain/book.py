from src.books.domain.book_id import BookId
from src.books.domain.person import Person


class Book:
    def __init__(
        self, book_id: BookId, title: str, subjects: list[str], authors: list[Person]
    ):
        self.book_id = book_id
        self.title = title
        self.subjects = subjects
        self.authors = authors

    def to_dict(self) -> dict:
        return {
            "id": self.book_id.value,
            "title": self.title,
            "subjects": self.subjects,
            "authors": [person.to_dict() for person in self.authors],
        }

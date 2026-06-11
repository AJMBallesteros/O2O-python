from typing import Optional
from src.books.domain.book_repository import BookRepository
from src.books.domain.book import Book

class FindBookById:
    def __init__(self, book_repository: BookRepository):
        self.book_repository = book_repository

    def execute(self, book_id: str) -> Optional[Book]:
        if not book_id or not book_id.strip():
            raise ValueError("Book Id cannot be empty.")

        return self.book_repository.search_by_id(book_id)
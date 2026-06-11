from typing import Optional
from src.books.domain.book_repository import BookRepository
from src.books.domain.book import Book

class FindBookByTitle:
    def __init__(self, book_repository: BookRepository):
        self.book_repository = book_repository

    def execute(self, title: str) -> Optional[Book] | None:
        if not title or not title.strip():
            raise ValueError("Search title cannot be empty.")

        return self.book_repository.search_by_title(title.strip())
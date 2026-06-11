from abc import ABC, abstractmethod
from src.books.domain.book import Book


class BookRepository(ABC):
    @abstractmethod
    async def search_by_title(self, title: str) -> Book | None:
        """Searches for a book by title"""

    @abstractmethod
    async def search_by_id(self, book_id: str) -> Book | None:
        """Searches for a book by ID"""

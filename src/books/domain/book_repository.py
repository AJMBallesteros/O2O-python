from abc import ABC, abstractmethod
from typing import Optional
from src.books.domain.book import Book

class BookRepository(ABC):
    @abstractmethod
    def search_by_title(self, title: str) -> Optional[Book]:
        """Searches for a book by title"""

    @abstractmethod
    def search_by_id(self, book_id: str) -> Optional[Book]:
        """Searches for a book by ID"""
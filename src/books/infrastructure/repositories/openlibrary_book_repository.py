import asyncio
import httpx
from typing import Optional
from src.books.domain.book import Book
from src.books.domain.book_id import BookId
from src.books.domain.book_repository import BookRepository
from src.books.domain.person import Person


class OpenLibraryRepository(BookRepository):
    def __init__(self, client: httpx.AsyncClient | None = None):
        self.client = client or httpx.AsyncClient()
        self.search_url = "https://openlibrary.org/search.json"
        self.works_url = "https://openlibrary.org/works"
        self.authors_url = "https://openlibrary.org/authors"

    async def search_by_title(self, title: str) -> Book | None:
        try:
            search_params = {"title": title}

            search_response = await self.client.get(
                self.search_url, params=search_params, timeout=8.0
            )
            search_response.raise_for_status()
            search_data = search_response.json()

            results = search_data.get("docs", [])
            if not results:
                return None

            response_book = results[0]
            book_id = response_book.get("key", "").split("/")[-1]

            return await self.get_book_info(book_id)

        except (httpx.HTTPError, httpx.TimeoutException):
            raise RuntimeError("The OpenLibrary API is not responding")

    async def search_by_id(self, book_id: str) -> Book | None:
        try:
            return await self.get_book_info(book_id)
        except (httpx.HTTPError, httpx.TimeoutException):
            raise RuntimeError("The OpenLibrary API is not responding")

    async def get_book_info(self, book_id: str) -> Book:
        try:
            response = await self.client.get(
                f"{self.works_url}/{book_id}.json", timeout=5.0
            )
            response.raise_for_status()
            data = response.json()

            title = data.get("title")
            subjects = data.get("subjects", [])

            author_request = []
            for auth in data.get("authors", []):
                author_key = auth.get("author", {}).get("key", "")
                if author_key:
                    author_id = author_key.split("/")[-1]
                    author_request.append(self.get_author_info(author_id))

            authors = await asyncio.gather(*author_request)
            authors = [author for author in authors if author is not None]

            return Book(
                book_id=BookId(book_id), title=title, subjects=subjects, authors=authors
            )

        except (httpx.HTTPError, httpx.TimeoutException):
            raise RuntimeError("An error occurred while retrieving the book details")

    async def get_author_info(self, author_id: str) -> Optional[Person]:
        try:
            response = await self.client.get(
                f"{self.authors_url}/{author_id}.json", timeout=5.0
            )
            response.raise_for_status()
            data = response.json()

            return Person(
                name=data.get("name", "Unknown"),
                birth_date=data.get("birth_date", "Unknown"),
            )

        except (httpx.HTTPError, httpx.TimeoutException):
            return None

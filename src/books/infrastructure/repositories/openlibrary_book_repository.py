import asyncio

import httpx
from diskcache import Cache
from typing import Optional
from src.books.domain.book import Book
from src.books.domain.book_id import BookId
from src.books.domain.book_repository import BookRepository
from src.books.domain.person import Person


class OpenLibraryRepository(BookRepository):
    def __init__(
        self, client: httpx.AsyncClient | None = None, cache: Cache | None = None
    ):
        self.client = client or httpx.AsyncClient()
        self.cache = cache if cache is not None else Cache("./.cache")
        self.search_url = "https://openlibrary.org/search.json"
        self.works_url = "https://openlibrary.org/works"
        self.authors_url = "https://openlibrary.org/authors"

    async def search_by_title(self, title: str) -> Book | None:
        try:
            search_params = {"title": title}

            if (cached := self.cache.get(f"title:{title}")) is not None:
                search_data = cached
            else:
                search_response = await self.client.get(
                    self.search_url, params=search_params, timeout=8.0
                )
                search_response.raise_for_status()
                search_data = search_response.json()
                self.cache.set(f"title:{title}", search_data, expire=15)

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
            if (cached := self.cache.get(f"book_info:{book_id}")) is not None:
                data = cached
            else:
                response = await self.client.get(
                    f"{self.works_url}/{book_id}.json", timeout=5.0
                )
                response.raise_for_status()
                data = response.json()
                self.cache.set(f"book_info:{book_id}", data, expire=15)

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
            if (cached := self.cache.get(f"author:{author_id}")) is not None:
                data = cached
            else:
                response = await self.client.get(
                    f"{self.authors_url}/{author_id}.json", timeout=5.0
                )
                response.raise_for_status()
                data = response.json()
                self.cache.set(f"author:{author_id}", data, expire=15)

            return Person(
                name=data.get("name", "Unknown"),
                birth_date=data.get("birth_date", "Unknown"),
            )

        except (httpx.HTTPError, httpx.TimeoutException):
            return None

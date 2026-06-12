import shutil
import tempfile

import pytest
from unittest.mock import AsyncMock, MagicMock
from diskcache import Cache
import httpx

from src.books.domain.book import Book
from src.books.infrastructure.repositories.openlibrary_book_repository import (
    OpenLibraryRepository,
)


@pytest.fixture
def memory_cache():
    """A fixture that provides an isolated cache in a temporary directory for each test."""
    test_dir = tempfile.mkdtemp()
    cache = Cache(test_dir)
    yield cache
    cache.close()
    shutil.rmtree(test_dir)


@pytest.fixture
def mock_client():
    """A fixture that provides a mocked HTTP client."""
    return AsyncMock(spec=httpx.AsyncClient)


@pytest.mark.asyncio
async def test_should_return_book_successfully_when_searching_by_id(
    mock_client, memory_cache
):
    mock_response = MagicMock(spec=httpx.Response)
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "title": "El Señor de los Anillos",
        "subjects": ["Fantasía", "Aventura"],
        "authors": [{"author": {"key": "/authors/OL123A"}}],
    }

    mock_author_response = MagicMock(spec=httpx.Response)
    mock_author_response.status_code = 200
    mock_author_response.json.return_value = {
        "name": "J.R.R. Tolkien",
        "birth_date": "1892",
    }

    mock_client.get.side_effect = [mock_response, mock_author_response]

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    result = await repo.search_by_id("OL456W")

    assert isinstance(result, Book)
    assert result.title == "El Señor de los Anillos"
    assert len(result.authors) == 1
    assert result.authors[0].name == "J.R.R. Tolkien"
    assert mock_client.get.call_count == 2


@pytest.mark.asyncio
async def test_should_use_cache_on_subsequent_calls_by_id(mock_client, memory_cache):
    mock_book = MagicMock(spec=httpx.Response)
    mock_book.json.return_value = {"title": "Caché Test", "subjects": [], "authors": []}
    mock_client.get.return_value = mock_book

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    await repo.search_by_id("OL999W")
    await repo.search_by_id("OL999W")

    mock_client.get.assert_called_once()


@pytest.mark.asyncio
async def test_should_return_none_when_searching_by_title_yields_no_documents(
    mock_client, memory_cache
):
    mock_response = MagicMock(spec=httpx.Response)
    mock_response.json.return_value = {"docs": []}
    mock_client.get.return_value = mock_response

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    result = await repo.search_by_title("LibroQueNoExiste")

    assert result is None


@pytest.mark.asyncio
async def test_should_raise_runtime_error_when_api_fails_on_search_by_id(
    mock_client, memory_cache
):
    mock_client.get.side_effect = httpx.TimeoutException("Connection timed out")

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    with pytest.raises(RuntimeError) as exc_info:
        await repo.search_by_id("OL111W")

    assert str(exc_info.value) == "An error occurred while retrieving the book details"


async def test_should_raise_runtime_error_when_api_returns_500_status_on_search_by_title(
    mock_client, memory_cache
):
    mock_response = MagicMock(spec=httpx.Response)
    mock_response.status_code = 500
    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "500 Error", request=MagicMock(), response=mock_response
    )
    mock_client.get.return_value = mock_response

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    with pytest.raises(RuntimeError) as exc_info:
        await repo.search_by_title("CualquierLibro")

    assert str(exc_info.value) == "The OpenLibrary API is not responding"


@pytest.mark.asyncio
async def test_should_rely_strictly_on_mocked_client_and_never_reach_real_api(
    mock_client, memory_cache
):
    fictional_title = "El Libro Secreto que Nadie Ha Escrito Nunca 999"

    mock_book_response = MagicMock(spec=httpx.Response)
    mock_book_response.status_code = 200
    mock_book_response.json.return_value = {
        "title": fictional_title,
        "subjects": ["Test"],
        "authors": [{"author": {"key": "/authors/OL123A"}}],
    }

    mock_author_response = MagicMock(spec=httpx.Response)
    mock_author_response.status_code = 200
    mock_author_response.json.return_value = {
        "name": "Autor Ficticio",
        "birth_date": "2026",
    }

    mock_client.get.side_effect = [mock_book_response, mock_author_response]

    repo = OpenLibraryRepository(client=mock_client, cache=memory_cache)

    result = await repo.search_by_id("OL999W")

    assert result is not None
    assert result.title == fictional_title

    assert mock_client.get.call_count == 2
    args, _ = mock_client.get.call_args
    assert "openlibrary.org" in args[0]

import pytest
from unittest.mock import MagicMock
from src.books.domain.book_repository import BookRepository
from src.books.domain.book import Book
from src.books.domain.book_id import BookId
from src.books.application.find_book_by_id import FindBookById


@pytest.fixture
def mock_repository():
    """A fixture that provides mock of the book repository."""
    return MagicMock(spec=BookRepository)


@pytest.mark.asyncio
async def test_should_return_book_successfully_when_id_exists(mock_repository):
    fake_book = Book(
        book_id=BookId("OL123W"),
        title="Diseño Guiado por el Dominio",
        subjects=["DDD", "Arquitectura"],
        authors=[],
    )

    mock_repository.search_by_id.return_value = fake_book

    use_case = FindBookById(book_repository=mock_repository)

    result = await use_case.execute("OL123W")

    assert result == fake_book
    assert result.title == "Diseño Guiado por el Dominio"

    mock_repository.search_by_id.assert_called_once_with("OL123W")


@pytest.mark.asyncio
async def test_should_return_none_when_book_does_not_exist(mock_repository):
    mock_repository.search_by_id.return_value = None
    use_case = FindBookById(book_repository=mock_repository)

    result = await use_case.execute("ID_INEXISTENTE")

    assert result is None
    mock_repository.search_by_id.assert_called_once_with("ID_INEXISTENTE")


@pytest.mark.asyncio
@pytest.mark.parametrize("invalid_id", ["", "   ", None])
async def test_should_raise_value_error_when_id_is_empty_or_invalid(
    mock_repository, invalid_id
):
    use_case = FindBookById(book_repository=mock_repository)

    with pytest.raises(ValueError) as exc_info:
        await use_case.execute(invalid_id)

    assert str(exc_info.value) == "Book Id cannot be empty."

    mock_repository.search_by_id.assert_not_called()

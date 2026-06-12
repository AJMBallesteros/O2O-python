from behave import given, when, then
from unittest.mock import MagicMock
import asyncio

from src.books.domain.book import Book
from src.books.domain.book_id import BookId
from src.books.domain.book_repository import BookRepository
from src.books.application.find_book_by_id import FindBookById


def run_async(coro):
    """Helper function to run async code inside Behave."""
    return asyncio.run(coro)


@given('the repository contains the book "{book_id}" with title "{title}"')
def step_given_book_exists(context, book_id, title):
    context.mock_repository = MagicMock(spec=BookRepository)

    fake_book = Book(
        book_id=BookId(book_id),
        title=title,
        subjects=["DDD"],
        authors=[]
    )
    context.mock_repository.search_by_id.return_value = fake_book


@when('I request the book with the identifier "{book_id}"')
def step_when_searching_book(context, book_id):
    use_case = FindBookById(book_repository=context.mock_repository)

    context.result = run_async(use_case.execute(book_id))


@then('the system should return the book successfully')
def step_then_book_should_be_found(context):
    assert context.result is not None


@then('the title of the book should be "{expected_title}"')
def step_then_title_should_match(context, expected_title):
    assert context.result.title == expected_title
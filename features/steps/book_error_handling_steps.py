from behave import given, when, then
from behave.runner import Context
from unittest.mock import MagicMock
import asyncio
import httpx

from src.books.infrastructure.repositories.openlibrary_book_repository import (
    OpenLibraryRepository,
)
from src.books.application.find_book_by_id import FindBookById


class BehaveContext(Context):
    mock_client: MagicMock
    use_case: FindBookById
    caught_exception: Exception


def run_async(coro):
    """Helper function to run async code inside Behave."""
    return asyncio.run(coro)


@given("the OpenLibrary API is down and not responding")
def step_given_openlibrary_api_is_down(context: BehaveContext):
    context.mock_client = MagicMock(spec=httpx.AsyncClient)

    context.mock_client.get.side_effect = httpx.ConnectError("Network unreachable")

    repository = OpenLibraryRepository(client=context.mock_client)
    context.use_case = FindBookById(book_repository=repository)


@when('I request the book with the identifier "{book_id}" during an outage')
def step_when_requesting_book_during_down_time(context: BehaveContext, book_id):
    try:
        run_async(context.use_case.execute(book_id))
        context.caught_exception = None
    except Exception as e:
        context.caught_exception = e


@then("the system should raise a network error")
def step_then_network_error_should_be_raised(context: BehaveContext):
    assert context.caught_exception is not None
    assert isinstance(context.caught_exception, (RuntimeError, httpx.ConnectError))

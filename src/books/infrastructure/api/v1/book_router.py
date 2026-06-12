from fastapi import APIRouter, HTTPException, status
from src.books.application.find_book_by_title import FindBookByTitle
from src.books.application.find_book_by_id import FindBookById
from src.books.infrastructure.api.v1.responses.book_response import BookResponse
from src.books.infrastructure.repositories.openlibrary_book_repository import (
    OpenLibraryRepository,
)

router = APIRouter(prefix="/api/v1/books", tags=["Books"])

openlibrary_repository = OpenLibraryRepository()
find_book_by_title_use_case = FindBookByTitle(openlibrary_repository)
find_book_by_id_use_case = FindBookById(openlibrary_repository)


@router.get(
    "/search/title",
    response_model=BookResponse,
    summary="Search books by title with pagination",
)
async def search_book_by_title(title: str):
    try:
        book = await find_book_by_title_use_case.execute(title)

        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
            )

        return book.to_dict()

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(e))


@router.get(
    "/search/book_id", response_model=BookResponse, summary="Obtain a book by id"
)
async def search_book_by_id(book_id: str):
    try:
        book = await find_book_by_id_use_case.execute(book_id)

        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
            )

        return book.to_dict()

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(e))

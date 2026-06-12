from src.books.domain.book import Book
from src.books.domain.book_id import BookId
from src.books.domain.person import Person


def test_should_instantiate_book_with_correct_attributes():
    book_id = BookId("OL12345W")
    title = "Clean Code"
    subjects = ["Software Engineering", "Refactoring"]
    authors = [Person(name="Robert C. Martin", birth_date="1952")]

    book = Book(book_id=book_id, title=title, subjects=subjects, authors=authors)

    assert book.book_id == book_id
    assert book.title == title
    assert book.subjects == subjects
    assert book.authors == authors


def test_should_serialize_to_dict_correctly():
    book_id = BookId("OL12345W")
    authors = [
        Person(name="Robert C. Martin", birth_date="1952"),
        Person(name="Michael Feathers", birth_date="Unknown"),
    ]
    book = Book(
        book_id=book_id,
        title="Working Effectively with Legacy Code",
        subjects=["Legacy Code", "Testing"],
        authors=authors,
    )

    serialized_book = book.to_dict()

    assert serialized_book == {
        "id": "OL12345W",
        "title": "Working Effectively with Legacy Code",
        "subjects": ["Legacy Code", "Testing"],
        "authors": [
            {"name": "Robert C. Martin", "birth_date": "1952"},
            {"name": "Michael Feathers", "birth_date": "Unknown"},
        ],
    }


def test_should_handle_empty_authors_and_subjects_when_serializing_to_dict():
    book = Book(
        book_id=BookId("OL99999W"),
        title="Anonymous Manuscript",
        subjects=[],
        authors=[],
    )

    serialized_book = book.to_dict()

    assert serialized_book["subjects"] == []
    assert serialized_book["authors"] == []
    assert serialized_book["id"] == "OL99999W"

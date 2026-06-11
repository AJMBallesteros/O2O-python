class BookId:
    def __init__(self, value: str):
        if not value or not isinstance(value, str) or not value.strip():
            raise ValueError("Book ID must be a non-empty string.")
        self._value = value.strip()

    @property
    def value(self) -> str:
        return self._value

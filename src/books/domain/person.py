class Person:
    def __init__(self, name: str, birth_date: str):
        if not name:
            raise ValueError("Author name cannot be empty.")
        self.name = name
        self.birth_date = birth_date

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "birth_date": self.birth_date
        }
# O2O Tech challenge
This project consists of a small API that uses an external API, such as Gutendex, to retrieve information about books.

# Challenge Requirements

- PEP8
- Hexagonal Architecture
- Domain Driven Design
- Integration test with Behaver
- Unit test without call the real Openlibrary API
- Doc with OpenAPI
- Cache Openlibrary calls with Filesystem or Redis

# How to check?

Start the development server
```bash
  uvicorn main:app --reload
```

Go to Swagger docs for check endpoints
```bash
  http://127.0.0.1:8000/api/doc
```

Run unit tests
```bash
  pytest
```

Run integration tests (Behaver)
```bash
  behave
```

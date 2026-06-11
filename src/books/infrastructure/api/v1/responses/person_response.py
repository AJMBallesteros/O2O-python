from pydantic import BaseModel

class PersonResponse(BaseModel):
    name: str
    birth_date: str

    model_config = {
        "from_attributes": True
    }
from pydantic import BaseModel

class StudentCreate(BaseModel):
    telegram_id: int
    first_name: str
    last_name: str


class StudentResponse(BaseModel):
    id: int
    telegram_id: int
    first_name: str
    last_name: str

    class Config:
        from_attributes = True

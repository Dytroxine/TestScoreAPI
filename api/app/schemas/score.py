from pydantic import BaseModel

class ScoreCreate(BaseModel):
    telegram_id: int
    subject: str
    score: int

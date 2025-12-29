from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.student import Student
from app.models.score import Score
from app.schemas.score import ScoreCreate

router = APIRouter(prefix="/scores", tags=["Scores"])


@router.post("/")
def upsert_score(data: ScoreCreate, db: Session = Depends(get_db)) -> dict[str, str]:
    student = db.query(Student).filter_by(telegram_id=data.telegram_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    score = (
        db.query(Score)
        .filter_by(student_id=student.id, subject=data.subject)
        .first()
    )

    if score:
        score.score = data.score
    else:
        score = Score(
            student_id=student.id,
            subject=data.subject,
            score=data.score
        )
        db.add(score)

    db.commit()
    return {"status": "ok"}


@router.get("/{telegram_id}")
def get_scores(telegram_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter_by(telegram_id=telegram_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    scores = db.query(Score).filter_by(student_id=student.id).all()
    return {s.subject: s.score for s in scores}

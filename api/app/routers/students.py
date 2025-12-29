from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentResponse

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentResponse)
def register_student(data: StudentCreate, db: Session = Depends(get_db)):
    student = db.query(Student).filter_by(telegram_id=data.telegram_id).first()
    if student:
        raise HTTPException(status_code=400, detail="Student already exists")

    student = Student(**data.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

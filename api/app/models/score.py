from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from app.core.database import Base

class Score(Base):
    __tablename__ = "scores"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    subject = Column(String, nullable=False)
    score = Column(Integer, nullable=False)

    __table_args__ = (
        UniqueConstraint("student_id", "subject", name="uq_student_subject"),
    )

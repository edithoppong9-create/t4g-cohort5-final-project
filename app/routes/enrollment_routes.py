from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.enrollment_repository import EnrollmentRepository
from app.schemas.enrollment_schema import (
    EnrollmentCreate,
    EnrollmentResponse,
)

router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)


@router.post(
    "/",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):

    result = EnrollmentRepository.create_enrollment(
        db,
        enrollment
    )

    if result == "student_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found."
        )

    if result == "course_not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found."
        )

    if result == "duplicate":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student is already enrolled in this course."
        )

    return result


@router.get("/", response_model=list[EnrollmentResponse])
def get_all_enrollments(db: Session = Depends(get_db)):
    return EnrollmentRepository.get_all_enrollments(db)
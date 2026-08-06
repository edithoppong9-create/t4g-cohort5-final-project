from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import (
    StudentCreate,
    StudentUpdate,
    StudentResponse,
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)


def create_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = StudentRepository.create_student(db, student)

    if new_student is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this email already exists."
        )

    return new_student


@router.get("/", response_model=list[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    return StudentRepository.get_all_students(db)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = StudentRepository.get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    updated_student = StudentRepository.update_student(
        db,
        student_id,
        student
    )

    if updated_student is None:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found"
    )

    if updated_student == "duplicate":
        raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail="A student with this email already exists."
    )
    

    return updated_student


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted_student = StudentRepository.delete_student(db, student_id)

    if not deleted_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}


@router.get("/{student_id}/courses")
def get_student_courses(
    student_id: int,
    db: Session = Depends(get_db)
):

    result = StudentRepository.get_student_courses(
        db,
        student_id
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return result
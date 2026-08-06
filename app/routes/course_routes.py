from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.course_repository import CourseRepository
from app.schemas.course_schema import (
    CourseCreate,
    CourseUpdate,
    CourseResponse,
)

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


@router.post(
    "/",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):

    new_course = CourseRepository.create_course(db, course)

    if new_course is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this code already exists."
        )

    return new_course


@router.get("/", response_model=list[CourseResponse])
def get_all_courses(db: Session = Depends(get_db)):
    return CourseRepository.get_all_courses(db)


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):

    course = CourseRepository.get_course_by_id(db, course_id)

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    return course


@router.put("/{course_id}", response_model=CourseResponse)
def update_course(
    course_id: int,
    course: CourseUpdate,
    db: Session = Depends(get_db)
):

    updated_course = CourseRepository.update_course(
        db,
        course_id,
        course
    )

    if updated_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    if updated_course == "duplicate":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this code already exists."
        )

    return updated_course


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):

    deleted_course = CourseRepository.delete_course(
        db,
        course_id
    )

    if not deleted_course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    return {"message": "Course deleted successfully"}
from sqlalchemy.orm import Session

from app.models.course_model import Course
from app.schemas.course_schema import CourseCreate, CourseUpdate


class CourseRepository:

    @staticmethod
    def create_course(db: Session, course: CourseCreate):

        existing_course = (
            db.query(Course)
            .filter(Course.course_code == course.course_code)
            .first()
        )

        if existing_course:
            return None

        new_course = Course(**course.model_dump())

        db.add(new_course)
        db.commit()
        db.refresh(new_course)

        return new_course

    @staticmethod
    def get_all_courses(db: Session):
        return db.query(Course).all()

    @staticmethod
    def get_course_by_id(db: Session, course_id: int):
        return db.query(Course).filter(Course.id == course_id).first()

    @staticmethod
    def update_course(db: Session, course_id: int, course: CourseUpdate):

        existing_course = (
            db.query(Course)
            .filter(Course.id == course_id)
            .first()
        )

        if not existing_course:
            return None

        if course.course_code:

            duplicate_course = (
                db.query(Course)
                .filter(
                    Course.course_code == course.course_code,
                    Course.id != course_id
                )
                .first()
            )

            if duplicate_course:
                return "duplicate"

        update_data = course.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(existing_course, key, value)

        db.commit()
        db.refresh(existing_course)

        return existing_course

    @staticmethod
    def delete_course(db: Session, course_id: int):

        course = db.query(Course).filter(
            Course.id == course_id
        ).first()

        if not course:
            return None

        db.delete(course)
        db.commit()

        return course
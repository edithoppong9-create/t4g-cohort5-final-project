from sqlalchemy.orm import Session

from app.models.enrollment_model import Enrollment
from app.models.student_model import Student
from app.models.course_model import Course
from app.schemas.enrollment_schema import EnrollmentCreate


class EnrollmentRepository:

    @staticmethod
    def create_enrollment(db: Session, enrollment: EnrollmentCreate):

        student = db.query(Student).filter(
            Student.id == enrollment.student_id
        ).first()

        if not student:
            return "student_not_found"

        course = db.query(Course).filter(
            Course.id == enrollment.course_id
        ).first()

        if not course:
            return "course_not_found"

        existing_enrollment = (
            db.query(Enrollment)
            .filter(
                Enrollment.student_id == enrollment.student_id,
                Enrollment.course_id == enrollment.course_id
            )
            .first()
        )

        if existing_enrollment:
            return "duplicate"

        new_enrollment = Enrollment(**enrollment.model_dump())

        db.add(new_enrollment)
        db.commit()
        db.refresh(new_enrollment)

        return new_enrollment

    @staticmethod
    def get_all_enrollments(db: Session):
        return db.query(Enrollment).all()
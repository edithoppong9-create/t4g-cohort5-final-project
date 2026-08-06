from sqlalchemy.orm import Session

from app.models.student_model import Student
from app.schemas.student_schema import StudentCreate, StudentUpdate


class StudentRepository:

    @staticmethod
    def create_student(db: Session, student: StudentCreate):

        existing_student = (
            db.query(Student)
            .filter(Student.email == student.email)
            .first()
        )

        if existing_student:
            return None

        new_student = Student(**student.model_dump())

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return new_student

    @staticmethod
    def get_all_students(db: Session):
        return db.query(Student).all()

    @staticmethod
    def get_student_by_id(db: Session, student_id: int):
        return db.query(Student).filter(Student.id == student_id).first()

    @staticmethod
    def update_student(db: Session, student_id: int, student: StudentUpdate):

        existing_student = db.query(Student).filter(
            Student.id == student_id
        ).first()

        if not existing_student:
            return None

        if student.email:

            email_exists = (
                db.query(Student)
                .filter(
                    Student.email == student.email,
                    Student.id != student_id
                )
                .first()
            )
            if email_exists:
                return "duplicate"

        update_data = student.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(existing_student, key, value)

        db.commit()
        db.refresh(existing_student)

        return existing_student

    @staticmethod
    def delete_student(db: Session, student_id: int):

        student = db.query(Student).filter(
            Student.id == student_id
        ).first()

        if not student:
            return None

        db.delete(student)
        db.commit()

        return student


    @staticmethod
    def get_student_courses(db: Session, student_id: int):

        student = db.query(Student).filter(
            Student.id == student_id
        ).first()

        if not student:
            return None

        courses = []

        for enrollment in student.enrollments:
            courses.append(enrollment.course)

        return {
            "student": student,
            "courses": courses
        }
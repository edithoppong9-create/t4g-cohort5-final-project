from fastapi import FastAPI

from app.database import Base, engine

from app.models import Student, Course, Enrollment

from app.routes.student_routes import router as student_router
from app.routes.course_routes import router as course_router
from app.routes.enrollment_routes import router as enrollment_router


app = FastAPI(
    title="Student Record System API",
    description="A REST API built with FastAPI, SQLAlchemy and MySQL",
    version="1.0.0"
)

app.include_router(student_router)
app.include_router(course_router)
app.include_router(enrollment_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Student Record System API"
    }
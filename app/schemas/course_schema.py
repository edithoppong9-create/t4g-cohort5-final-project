from pydantic import BaseModel, EmailStr
from typing import Optional

class CourseBase(BaseModel):
    course_name: str
    course_code: str


class CourseCreate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: int

    class Config:
        from_attributes = True

from pydantic import BaseModel


class CourseBase(BaseModel):
    course_name: str
    course_code: str


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    course_name: str | None = None
    course_code: str | None = None


class CourseResponse(CourseBase):
    id: int

    class Config:
        from_attributes = True
        
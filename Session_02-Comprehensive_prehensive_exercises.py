from fastapi import FastAPI, HTTPException
from typing import Dict, List

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic",   "level": "beginner",     "price": 1500000},
    {"id": 2, "code": "FA101", "name": "FastAPI Basic",  "level": "beginner",     "price": 2000000},
    {"id": 3, "code": "DB201", "name": "Database Design","level": "intermediate", "price": 2500000},
]


@app.get("/health")
def health_check() -> Dict:
    return {"message": "API is running"}


@app.get("/courses")
def get_all_courses() -> List[Dict]:
    return courses


@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int) -> Dict:
    if course_id <= 0:
        raise HTTPException(status_code=400, detail="course_id phải là số nguyên dương")
    course = next((c for c in courses if c["id"] == course_id), None)
    if course is None:
        raise HTTPException(status_code=404, detail=f"Không tìm thấy khóa học với id={course_id}")
    return course
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr, ValidationError, validator
from typing import Optional
import uuid
from http import HTTPStatus

app = FastAPI(
    title="Student Registration API",
    description="API for registering new students with data validation."
)

class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3, description="Full name of the student")
    email: EmailStr = Field(..., description="Email address of the student")
    age: int = Field(..., ge=15, le=60, description="Age of the student (must be between 15 and 60)")
    phone: str = Field(..., pattern=r"^\d{10,11}$", description="Phone number (10 or 11 digits only)")
    course: str = Field(..., description="Course the student wants to register for")
    note: Optional[str] = Field(None, max_length=200, description="Additional notes for registration (optional, max 200 chars)")

    @validator('full_name', pre=True)
    def standardize_full_name(cls, v):
        if isinstance(v, str):
            return v.title()
        return v
    
    @validator('email', pre=True)
    def standardize_email(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v

    @validator('note', pre=True)
    def standardize_note(cls, v):
        if isinstance(v, str):
            return v.lower()
        return v

@app.post(
    "/students/register",
    response_model=dict,
    status_code=HTTPStatus.CREATED,
    summary="Register a new student",
    description="Receives student registration details and validates them before processing."
)
async def register_student(student: StudentRegister):
    """
    Registers a new student with the provided details.
    - **full_name**: Minimum 3 characters.
    - **email**: Valid email format.
    - **age**: Between 15 and 60.
    - **phone**: 10 or 11 digits only.
    - **course**: Required.
    - **note**: Optional, maximum 200 characters.
    """
    
    registration_code = str(uuid.uuid4())[:8].upper()
    
    registered_data = student.dict(exclude_unset=True)
    registered_data["registration_code"] = registration_code
    
    return {
        "message": "Đăng ký học viên thành công",
        "data": registered_data
    }

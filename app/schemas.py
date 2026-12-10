
from typing import Optional

from pydantic import BaseModel, Field, SecretStr


# Data received from frontend
class AutomationRequest(BaseModel):

    username: str = Field(min_length=1)

    password: SecretStr

    first_name: str = Field(min_length=1)

    last_name: str = Field(min_length=1)

    employee_id: str = Field(min_length=1)


# Inserted employee details
class EmployeeData(BaseModel):

    employee_id: str

    first_name: str

    last_name: str


# Response returned to frontend
class AutomationResponse(BaseModel):

    success: bool

    message: str

    inserted_employee: Optional[EmployeeData] = None

    total_employees: int = 0

    csv_file: Optional[str] = None

    failed_step: Optional[str] = None

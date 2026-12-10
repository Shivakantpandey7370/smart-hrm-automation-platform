
from fastapi import APIRouter

from app.schemas import (
    AutomationRequest,
    AutomationResponse
)

from app.services.automation_service import (
    execute_automation
)


router = APIRouter(
    prefix="/api/automation",
    tags=["Automation"]
)


@router.post(
    "/run",
    response_model=AutomationResponse
)
def trigger_automation(data: AutomationRequest):

    result = execute_automation(data)

    return result

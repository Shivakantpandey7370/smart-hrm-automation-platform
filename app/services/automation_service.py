
from threading import Lock

from app.schemas import AutomationRequest
from app.automation.orangehrm import run_automation


automation_lock = Lock()


def execute_automation(data: AutomationRequest):

    with automation_lock:

        result = run_automation(
            username=data.username,
            password=data.password.get_secret_value(),
            first_name=data.first_name,
            last_name=data.last_name,
            employee_id=data.employee_id
        )

    return result

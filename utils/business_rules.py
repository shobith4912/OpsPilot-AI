DEPARTMENT_MAP = {
    "Complaint": "Customer Relations",
    "Billing": "Finance",
    "Technical": "Technical Support"
}


def get_department(intent: str):
    return DEPARTMENT_MAP.get(intent, "Human Review")
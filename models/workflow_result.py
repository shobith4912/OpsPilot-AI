from dataclasses import dataclass


@dataclass
class WorkflowResult:
    ticket_id: str
    department: str
    workflow: str
    customer_message: str
    status: str
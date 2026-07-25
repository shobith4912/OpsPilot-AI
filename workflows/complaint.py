from uuid import uuid4

from models.workflow_result import WorkflowResult


def process(analysis):

    ticket = f"CMP-{uuid4().hex[:8].upper()}"

    return WorkflowResult(
        ticket_id=ticket,
        department="Customer Relations",
        workflow="Complaint Workflow",
        customer_message=(
            "We sincerely apologize for the inconvenience. "
            "Your complaint has been registered."
        ),
        status="Open"
    )
from uuid import uuid4

from models.workflow_result import WorkflowResult


def process(analysis):

    ticket = f"TEC-{uuid4().hex[:8].upper()}"

    return WorkflowResult(
        ticket_id=ticket,
        department="Technical Support",
        workflow="Technical Workflow",
        customer_message=(
            "Your technical issue has been forwarded "
            "to our Technical Support team."
        ),
        status="Open"
    )
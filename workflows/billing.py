from uuid import uuid4

from models.workflow_result import WorkflowResult


def process(analysis):

    ticket = f"BIL-{uuid4().hex[:8].upper()}"

    return WorkflowResult(
        ticket_id=ticket,
        department="Finance",
        workflow="Billing Workflow",
        customer_message=(
            "Your billing request has been received. "
            "Our Finance team will review it shortly."
        ),
        status="Open"
    )
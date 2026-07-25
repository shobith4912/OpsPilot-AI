from models.workflow_result import WorkflowResult

def send_to_review(analysis):
    """
    Sends the request for manual review.
    """

    return WorkflowResult(
        workflow="Human Review",
        department="Operations",
        ticket_id="PENDING",
        status="Pending Review",
        customer_message=(
            "Your request has been received and "
            "has been forwarded to our operations team "
            "for manual review."
        )
    )
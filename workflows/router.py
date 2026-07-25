from workflows.billing import process as billing_process
from workflows.complaint import process as complaint_process
from workflows.technical import process as technical_process


def execute_workflow(analysis_result):
    """
    Executes the correct workflow based on
    the AI-detected intent.
    """

    intent = analysis_result.intent

    if intent == "Billing":
        return billing_process(analysis_result)

    elif intent == "Complaint":
        return complaint_process(analysis_result)

    elif intent == "Technical":
        return technical_process(analysis_result)

    else:
        raise ValueError(f"Unsupported intent: {intent}")
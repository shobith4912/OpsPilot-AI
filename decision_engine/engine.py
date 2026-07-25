from models.decision_result import DecisionResult

CONFIDENCE_THRESHOLD = 100


def evaluate(analysis_result):
    """
    Decide whether the request should be
    processed automatically or sent for
    human review.
    """

    if analysis_result.confidence >= CONFIDENCE_THRESHOLD:

        return DecisionResult(
            status="AUTO_PROCESS",
            message="Confidence is high. Request approved for automatic processing.",
            auto_process=True
        )

    return DecisionResult(
        status="HUMAN_REVIEW",
        message="Confidence is low. Human review is required.",
        auto_process=False
    )
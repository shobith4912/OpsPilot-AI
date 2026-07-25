import json
from models.analysis_result import AnalysisResult


def validate_json(response_text: str):

    data = json.loads(response_text)

    required = [
        "intent",
        "urgency",
        "confidence",
        "reason"
    ]

    for field in required:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    return AnalysisResult(
        intent=data["intent"],
        urgency=data["urgency"],
        confidence=int(data["confidence"]),
        reason=data["reason"]
    )
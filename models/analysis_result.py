from dataclasses import dataclass

@dataclass
class AnalysisResult:
    intent: str
    urgency: str
    confidence: int
    reason: str
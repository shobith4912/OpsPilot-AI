from dataclasses import dataclass


@dataclass
class DecisionResult:
    status: str
    message: str
    auto_process: bool
# logic.py
# validation and grade calculation functions

from typing import List, Tuple

def validate_input(name: str, attempts: str, scores: List[str]) -> Tuple[bool, str]:
    """Check that name, attempts, and scores are valid."""
    if not name:
        return False, "Name cannot be empty."

    try:
        attempts_int = int(attempts)
    except ValueError:
        return False, "Attempts must be a number."
    if attempts_int < 1 or attempts_int > 4:
        return False, "Attempts must be between 1 and 4."

    try:
        scores_int = [int(s) for s in scores]
    except ValueError:
        return False, "Scores must be integers."

    if len(scores_int) != attempts_int:
        return False, "Number of scores must match attempts."

    if any(s < 0 or s > 100 for s in scores_int):
        return False, "Scores must be between 0 and 100."

    return True, ""

def calculate_grade(scores: List[int]) -> str:
    """Return grade based on highest score."""
    best = max(scores)
    if best >= 90:
        return "A"
    elif best >= 80:
        return "B"
    elif best >= 70:
        return "C"
    elif best >= 60:
        return "D"
    else:
        return "F"

# matcher.py

TECH_KEYWORDS = [
    "security", "cyber", "soc", "infosec",
    "it", "systems", "network",
    "help desk", "service desk",
    "developer", "software", "programmer",
    "qa", "testing"
]

JUNIOR_KEYWORDS = [
    "junior", "jr", "entry", "trainee",
    "intern", "practicante", "pasantía"
]

EXCLUDE_KEYWORDS = [
    "senior", "sr", "lead", "principal",
    "manager", "director", "head",
    "ceo", "cto", "cfo",

    "marketing", "writer", "copy",
    "sales", "assistant", "hr",
    "teacher", "coach",

    "customer success",
    "customer care",
    "call center"
]

def is_relevant(title: str) -> bool:
    t = title.lower()

    if any(bad in t for bad in EXCLUDE_KEYWORDS):
        return False

    if not any(tech in t for tech in TECH_KEYWORDS):
        return False

    if not any(jr in t for jr in JUNIOR_KEYWORDS):
        return False

    return True

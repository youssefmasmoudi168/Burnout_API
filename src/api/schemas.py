REQUIRED_FIELDS = [
    "Stress Level",
    "Job Satisfaction",
    "Mental Health Absences",
    "Burnout Frequency",
    "Employee Type",
    "Department",
    "Workplace Factor",
    "Access to EAPs"
]

def validate_payload(payload):
    missing = [f for f in REQUIRED_FIELDS if f not in payload]
    if missing:
        raise ValueError(f"Missing fields: {missing}")

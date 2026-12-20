REQUIRED_FIELDS = ["id", "text", "label"]


def find_missing_fields(record):
    """Return the list of required fields missing or empty in a labeled record."""
    missing = []
    for field in REQUIRED_FIELDS:
        value = record.get(field)
        if value is None or value == "":
            missing.append(field)
    return missing

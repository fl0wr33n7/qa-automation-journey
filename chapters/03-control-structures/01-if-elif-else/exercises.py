def classify_score(score):
    """Return 'pass' if score >= 50, otherwise 'fail'."""
    if score >= 50:
        return "pass"
    else:
        return "fail"


def label_quality(confidence):
    """Return:
    - 'high' if confidence >= 0.9
    - 'medium' if confidence >= 0.7
    - 'low' otherwise
    """
    if confidence >= 0.9:
        return "high"
    elif confidence >= 0.7:
        return "medium"
    else:
        return "low"


def is_valid_label(label):
    """Return True if label is 'positive', 'negative' or 'neutral',
    otherwise False."""
    if label in ("positive", "negative", "neutral"):
        return True
    else:
        return False

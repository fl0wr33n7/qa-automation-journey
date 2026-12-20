from src.validators import find_missing_fields


def test_complete_record_has_no_missing_fields():
    record = {"id": 1, "text": "Great product!", "label": "positive"}
    assert find_missing_fields(record) == []


def test_record_without_label_reports_label():
    record = {"id": 2, "text": "Terrible service"}
    assert find_missing_fields(record) == ["label"]


def test_empty_text_counts_as_missing():
    record = {"id": 3, "text": "", "label": "negative"}
    assert find_missing_fields(record) == ["text"]

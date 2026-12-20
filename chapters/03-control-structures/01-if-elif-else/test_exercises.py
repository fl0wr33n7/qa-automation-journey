from exercises import classify_score, label_quality, is_valid_label


def test_classify_score():
    assert classify_score(80) == "pass"
    assert classify_score(50) == "pass"
    assert classify_score(49) == "fail"
    assert classify_score(0) == "fail"


def test_label_quality():
    assert label_quality(0.95) == "high"
    assert label_quality(0.9) == "high"
    assert label_quality(0.75) == "medium"
    assert label_quality(0.7) == "medium"
    assert label_quality(0.5) == "low"


def test_is_valid_label():
    assert is_valid_label("positive") is True
    assert is_valid_label("neutral") is True
    assert is_valid_label("pozitiv") is False
    assert is_valid_label("") is False

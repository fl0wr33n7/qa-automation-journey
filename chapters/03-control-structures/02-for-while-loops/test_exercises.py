from exercises import count_passing, find_first_invalid_label, retry_countdown


def test_count_passing():
    assert count_passing([80, 45, 92, 50]) == 3
    assert count_passing([10, 20, 30]) == 0
    assert count_passing([]) == 0
    assert count_passing([50]) == 1


def test_find_first_invalid_label():
    assert find_first_invalid_label(["positive", "spam", "neutral"]) == "spam"
    assert find_first_invalid_label(["positive", "negative", "neutral"]) is None
    assert find_first_invalid_label([]) is None
    assert find_first_invalid_label(["unknown"]) == "unknown"


def test_retry_countdown():
    assert retry_countdown(3) == [3, 2, 1]
    assert retry_countdown(1) == [1]
    assert retry_countdown(0) == []

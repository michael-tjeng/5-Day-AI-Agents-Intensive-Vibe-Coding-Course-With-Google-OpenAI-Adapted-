import pytest

from routing import route_evidence


@pytest.mark.parametrize(
    ("score", "minimum_score", "expected"),
    [
        pytest.param(None, 0.75, "review", id="missing-score"),
        pytest.param(0.749, 0.75, "review", id="below-minimum"),
        pytest.param(0.75, 0.75, "draft", id="at-minimum"),
        pytest.param(0.9, 0.75, "draft", id="above-minimum"),
        pytest.param(0.75, 0.9, "review", id="higher-configured-minimum"),
    ],
)
def test_route_evidence(score, minimum_score, expected):
    assert route_evidence(score, minimum_score) == expected

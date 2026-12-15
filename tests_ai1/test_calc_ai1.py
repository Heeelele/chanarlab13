import pytest
import calc


# letter_grade: normal and boundary cases
@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# gpa: normal and error cases
@pytest.mark.parametrize("scores, expected", [
    ([100], 4.0),
    ([0], 0.0),
    ([90, 80, 70, 60, 50], 2.0),
    ([90, 80], 3.5),
    ([100, 100, 100], 4.0),
])
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [
    [-1, 90],
    [80, 101],
])
def test_gpa_invalid_score(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# scholarship: decision boundaries
@pytest.mark.parametrize("gpa_val, credits, violation, expected", [
    (4.0, 20, False, 100),
    (3.8, 15, False, 100),
    (3.79, 15, False, 70),
    (3.4, 12, False, 70),
    (3.39, 12, False, 50),
    (3.0, 0, False, 50),
    (2.99, 15, False, 0),
    (4.0, 20, True, 0),
    (0.0, 0, False, 0),
])
def test_scholarship(gpa_val, credits, violation, expected):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.1, 15),
    (4.1, 15),
    (3.5, -1),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# total_score: valid inputs
@pytest.mark.parametrize("values, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
    ((5, 20, 5, 5, 15), 50),
    ((8, 35, 9, 7, 25), 84),
])
def test_total_score(values, expected):
    result = calc.total_score(*values)
    assert result == expected
    assert 0 <= result <= 100


# total_score: invalid inputs
@pytest.mark.parametrize("values", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    pytest.param(
        (5, 41, 5, 5, 15),
        marks=pytest.mark.xfail(
            strict=True,
            reason="Known bug: lab above 40 is accepted"
        ),
    ),
    (5, 20, -1, 5, 15),
    (5, 20, 11, 5, 15),
    (5, 20, 5, -1, 15),
    (5, 20, 5, 11, 15),
    (5, 20, 5, 5, -1),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)



# Iteration 2: scholarship credit boundaries
@pytest.mark.parametrize("gpa_val, credits, expected", [
    (3.8, 14, 70),
    (3.8, 15, 100),
    (3.4, 11, 50),
    (3.4, 12, 70),
    (4.0, 0, 50),
])
def test_scholarship_credit_boundaries(
    gpa_val, credits, expected
):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


# Iteration 2: fractional score boundaries
@pytest.mark.parametrize("score, expected", [
    (0.01, "F"),
    (60.01, "D"),
    (70.01, "C"),
    (80.01, "B"),
    (90.01, "A"),
    (99.99, "A"),
])
def test_letter_grade_fractional(score, expected):
    assert calc.letter_grade(score) == expected


# Iteration 2: total score upper-bound invariant
@pytest.mark.xfail(
    strict=True,
    reason="Known bug: invalid lab score can exceed total 100"
)
def test_total_score_upper_bound_bug():
    try:
        result = calc.total_score(10, 41, 10, 10, 30)
    except ValueError:
        return

    assert 0 <= result <= 100

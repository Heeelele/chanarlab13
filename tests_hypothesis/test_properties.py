import pytest
import calc
from hypothesis import given, example, strategies as st


# 1. Output set
@given(score=st.integers(min_value=0, max_value=100))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Range
@given(scores=st.lists(
    st.integers(min_value=0, max_value=100),
    min_size=1,
    max_size=30
))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 3. Monotonicity
@given(
    a=st.integers(min_value=0, max_value=100),
    b=st.integers(min_value=0, max_value=100)
)
def test_letter_grade_monotonic(a, b):
    ranks = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
    low, high = sorted([a, b])
    assert ranks[calc.letter_grade(low)] <= ranks[calc.letter_grade(high)]


# 4. Metamorphic property
@given(scores=st.lists(
    st.integers(min_value=0, max_value=100),
    min_size=1,
    max_size=30
))
def test_gpa_order_independent(scores):
    assert calc.gpa(scores) == pytest.approx(
        calc.gpa(list(reversed(scores)))
    )


# 5. Invariant
@given(
    gpa_val=st.floats(min_value=0, max_value=4),
    credits=st.integers(min_value=0, max_value=100)
)
def test_scholarship_with_violation(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# 6. Output set
@given(
    gpa_val=st.floats(min_value=0, max_value=4),
    credits=st.integers(min_value=0, max_value=100),
    violation=st.booleans()
)
def test_scholarship_valid_set(gpa_val, credits, violation):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) in {0, 50, 70, 100}


# 7. Range
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_range(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(
        att, lab, quiz1, quiz2, exam
    ) <= 100


# 8. Error contract
@given(score=st.one_of(
    st.integers(-1000, -1),
    st.integers(101, 1000)
))
def test_invalid_letter_grade(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 9. Error contract
@given(scores=st.just([]))
def test_empty_gpa(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# 10-14. Error contract for individual fields

def invalid_values(maximum):
    return st.one_of(
        st.integers(min_value=-1000, max_value=-1),
        st.integers(min_value=maximum + 1, max_value=1000)
    )


# 10. Invalid attendance
@given(
    att=invalid_values(10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_invalid_att(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 11. Invalid laboratory score
@pytest.mark.xfail(
    strict=True,
    reason="Known bug: lab=41 does not raise ValueError"
)
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
@given(
    att=st.integers(0, 10),
    lab=invalid_values(40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_invalid_lab(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 12. Invalid quiz1
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=invalid_values(10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_invalid_quiz1(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 13. Invalid quiz2
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=invalid_values(10),
    exam=st.integers(0, 30)
)
def test_invalid_quiz2(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 14. Invalid exam
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=invalid_values(30)
)
def test_invalid_exam(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


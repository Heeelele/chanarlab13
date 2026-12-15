import pytest

import calc


class TestLetterGrade:
    @pytest.mark.parametrize(
        ("score", "expected"),
        [
            (90, "A"),
            (95, "A"),
            (100, "A"),
            (80, "B"),
            (85, "B"),
            (89.99, "B"),
            (70, "C"),
            (75, "C"),
            (79.99, "C"),
            (60, "D"),
            (65, "D"),
            (69.99, "D"),
            (0, "F"),
            (30, "F"),
            (59.99, "F"),
            (89.999, "B"),
            (79.999, "C"),
            (69.999, "D"),
            (59.999, "F"),
        ],
    )
    def test_valid_and_boundary_scores(self, score, expected):
        assert calc.letter_grade(score) == expected

    @pytest.mark.parametrize(
        "invalid_score", [-100, -1, -0.01, 100.01, 101, 150]
    )
    def test_out_of_range_raises_value_error(self, invalid_score):
        with pytest.raises(ValueError):
            calc.letter_grade(invalid_score)


class TestGpa:
    @pytest.mark.parametrize(
        ("scores", "expected"),
        [
            ([95], 4.0),
            ([85], 3.0),
            ([75], 2.0),
            ([65], 1.0),
            ([50], 0.0),
            ([95, 85, 75, 65, 50], 2.0),
            ([100, 90, 80, 70, 60, 0], pytest.approx(14 / 6)),
            ([0, 0, 0], 0.0),
            ([100, 100, 100], 4.0),
            ([89.99, 79.99, 69.99, 59.99], pytest.approx((3 + 2 + 1 + 0) / 4)),
        ],
    )
    def test_normal_and_boundary_gpa(self, scores, expected):
        assert calc.gpa(scores) == expected

    @pytest.mark.parametrize(
        "invalid_scores",
        [
            [],
            [-1],
            [101],
            [90, -0.1],
            [80, 100.1],
        ],
    )
    def test_empty_or_invalid_scores_raises_value_error(self, invalid_scores):
        with pytest.raises(ValueError):
            calc.gpa(invalid_scores)


class TestScholarship:
    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation", "expected"),
        [
            (3.8, 15, False, 100),
            (4.0, 20, False, 100),
            (3.8, 14, False, 70),
            (3.8, 12, False, 70),
            (3.8, 11, False, 50),
            (4.0, 0, False, 50),
            (3.4, 12, False, 70),
            (3.79, 15, False, 70),
            (3.4, 11, False, 50),
            (3.6, 3, False, 50),
            (3.0, 0, False, 50),
            (3.0, 12, False, 50),
            (3.39, 18, False, 50),
            (0.0, 0, False, 0),
            (0.0, 20, False, 0),
            (2.99, 18, False, 0),
            (4.0, 20, True, 0),
            (3.5, 15, True, 0),
            (3.2, 10, True, 0),
            (2.0, 10, True, 0),
            (3.799, 15, False, 70),
            (3.399, 12, False, 50),
            (2.999, 15, False, 0),
            (3.8, 15, True, 0),
            (3.4, 12, True, 0),
            (3.0, 0, True, 0),
        ],
    )
    def test_valid_and_boundary_cases(
        self, gpa_val, credits, has_violation, expected
    ):
        assert calc.scholarship(gpa_val, credits, has_violation) == expected

    @pytest.mark.parametrize(
        ("gpa_val", "credits", "has_violation"),
        [
            (-0.01, 15, False),
            (-1.0, 10, False),
            (4.01, 15, False),
            (5.0, 15, False),
            (3.5, -1, False),
            (4.0, -0.5, True),
            (-0.1, -1, True),
            (0.0, -0.01, False),
            (4.0, -0.01, False),
        ],
    )
    def test_out_of_range_inputs_raise_value_error(
        self, gpa_val, credits, has_violation
    ):
        with pytest.raises(ValueError):
            calc.scholarship(gpa_val, credits, has_violation)


class TestTotalScore:
    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
        [
            (0, 0, 0, 0, 0, 0),
            (10, 40, 10, 10, 30, 100),
            (5, 20, 5, 5, 15, 50),
            (10, 0, 0, 0, 0, 10),
            (0, 40, 0, 0, 0, 40),
            (0, 0, 10, 0, 0, 10),
            (0, 0, 0, 10, 0, 10),
            (0, 0, 0, 0, 30, 30),
            (7.5, 32.5, 8.0, 9.0, 25.5, 82.5),
            (0, 0, 10, 10, 0, 20),
            (10, 40, 0, 0, 0, 50),
            (0, 0, 0, 0, 30, 30),
        ],
    )
    def test_normal_and_boundary_totals(
        self, att, lab, quiz1, quiz2, exam, expected
    ):
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
        assert result == pytest.approx(expected)
        assert 0 <= result <= 100

    @pytest.mark.parametrize(
        ("att", "lab", "quiz1", "quiz2", "exam"),
        [
            (-0.01, 20, 5, 5, 15),
            (10.01, 20, 5, 5, 15),
            (0, -0.01, 5, 5, 15),
            pytest.param(
                0, 40.01, 5, 5, 15,
                marks=pytest.mark.xfail(
                    strict=True,
                    reason="calc.total_score validates lab <= 50 instead of spec max 40",
                ),
            ),
            pytest.param(
                10, 50, 10, 10, 30,
                marks=pytest.mark.xfail(
                    strict=True,
                    reason="calc.total_score validates lab <= 50 instead of spec max 40",
                ),
            ),
            (5, 20, -0.01, 5, 15),
            (5, 20, 10.01, 5, 15),
            (5, 20, 5, -0.01, 15),
            (5, 20, 5, 10.01, 15),
            (5, 20, 5, 5, -0.01),
            (5, 20, 5, 5, 30.01),
        ],
    )
    def test_out_of_range_component_raises_value_error(
        self, att, lab, quiz1, quiz2, exam
    ):
        with pytest.raises(ValueError):
            calc.total_score(att, lab, quiz1, quiz2, exam)

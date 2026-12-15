## Prompt 1

Generate a pytest test suite for the supplied calc.py module.

Requirements:
- Use the specification in the module docstring as the oracle.
- Test all public functions.
- Include normal cases, boundary values and error paths.
- Use pytest.mark.parametrize where appropriate.
- Do not modify calc.py.
- Do not assume that the implementation is correct.
- Return a complete Python test file.

## Supplied source code

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam

```


## AI information

- AI assistant: Google Gemini
- Model version: Not recorded
- Date: 2026-12-15

## Prompt 1 note

The submitted prompt used the same requirements and
function implementations as AI1, with a shortened
version of the specification docstring.

## Initial test results

- Total tests: 80
- Passed: 77
- Failed: 3
- Line coverage: 100.0% (39/39)
- Branch coverage: 100.0% (30/30)
- Missing lines: none
- Missing branches: none

## Prompt 2

The initial pytest suite produced 77 passed and 3 failed tests out of 80.

Line coverage: 100% (39/39).
Branch coverage: 100% (30/30).
Missing lines and branches: none.

Failures:
1. TestGpa::test_normal_and_boundary_gpa[scores6-expected6]. The expected GPA is incorrect: (4+4+3+2+1+0)/6 = 14/6, not 15/6. This is an AI-generated test error.
2. TestTotalScore::test_out_of_range_component_raises_value_error[0-40.01-5-5-15].
3. TestTotalScore::test_out_of_range_component_raises_value_error[10-50-10-10-30].
The last two failures are real implementation bugs.

Please improve the previous test suite:
- Correct the incorrect GPA expected value.
- Mark only the two known implementation-bug cases with pytest.mark.xfail(strict=True, reason=...).
- Simplify the unnecessary conditional expression in the invalid lab test.
- Add additional specification-based boundary and invariant tests.
- Preserve all existing test cases.
- Do not modify calc.py.
- Return the complete updated Python test file.

## Second iteration results

- Total tests: 98
- Passed: 96
- Failed: 0
- Xfailed: 2
- Line coverage: 100.0% (39/39)
- Branch coverage: 100.0% (30/30)
- Additional tests: 18
- AI-generated incorrect expected value corrected.
- Known implementation bugs preserved as strict xfail.
- calc.py unchanged.


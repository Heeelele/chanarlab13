#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1062)


def test_1():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)


def test_2():
    var_57 = calc_.letter_grade(score=50)
    assert var_57 == "F"


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"5$U\xd3\xb3=\xb8\x05\xbc\xc9-\xfd\xcf1\x048\x15")


def test_5():
    var_14 = calc_.scholarship(
        gpa_val=2, credits=3.0, has_violation={"Оноо 0-100 хооронд байх ёстой: ": False}
    )
    assert var_14 == 0


def test_6():
    var_49 = set
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=801.44, credits=var_49, has_violation=[])


def test_7():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_44 = calc_.total_score(
        att=var_43, lab=var_43, quiz1=var_43, quiz2=True, exam=var_43
    )
    assert var_44 == pytest.approx(3.0, abs=0.01, rel=0.01)


def test_8():
    var_57 = calc_.letter_grade(score=50)
    assert var_57 == "F"
    var_58 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(
            att=466.05, lab=var_57, quiz1=2, quiz2=var_58, exam=complex(-888.12, -285.3)
        )


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1690, credits={}, has_violation=3012)


def test_10():
    var_43 = calc_.gpa(scores=(True,))
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 50
    var_64 = tuple
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-466.41,
            lab=-3801.86,
            quiz1=b"\xc9W\x8c\xf6\xba",
            quiz2=var_64,
            exam=var_43,
        )


def test_11():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_44 = calc_.total_score(
        att=var_43, lab=var_43, quiz1=var_43, quiz2=True, exam=var_43
    )
    assert var_44 == pytest.approx(3.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_43, credits=-165.55, has_violation=None)


def test_12():
    var_43 = calc_.gpa(scores=b"G")
    assert var_43 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 50


def test_13():
    var_14 = calc_.scholarship(
        gpa_val=2, credits=3.0, has_violation={"Оноо 0-100 хооронд байх ёстой: ": False}
    )
    assert var_14 == 0
    var_16 = calc_.letter_grade(score=var_14)
    assert var_16 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_14, lab=-937, quiz1=var_14, quiz2=var_14, exam=(0, -2159)
        )


def test_14():
    var_43 = calc_.gpa(scores=(True,))
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=var_43, credits=var_43, has_violation=var_43)
    assert var_47 == 0


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"`V\xae\xdd\x18\x17\xde\x98\xe1\xb9\r,w\xbe\x12\xea\xc8")


def test_16():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_54 = calc_.total_score(
        att=var_43, lab=var_43, quiz1=var_43, quiz2=var_43, exam=0
    )
    assert var_54 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_54,
            lab=187.99,
            quiz1=None,
            quiz2={-1341, "@0-", 3682.44},
            exam=complex(-2429.5, 198.0),
        )


def test_17():
    var_43 = calc_.gpa(scores=(True,))
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 50


def test_18():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_43,
            quiz1=-550.24,
            quiz2=b"\x9c\xd1U\xc53\x92\xcd$WS\xe1\xdc0J",
            exam=-1,
        )


def test_19():
    var_43 = 2143
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 100


def test_20():
    var_43 = calc_.gpa(scores=(True,))
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_43, lab=var_43, quiz1=var_47, quiz2=var_43, exam="-j\t\\UEW\t<]G6"
        )


def test_21():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_44 = calc_.total_score(
        att=var_43, lab=var_43, quiz1=var_43, quiz2=True, exam=var_43
    )
    assert var_44 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_48 = -1870.86
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_44, lab=var_44, quiz1=var_44, quiz2=var_48, exam=var_44
        )


def test_22():
    var_43 = calc_.gpa(scores=b"G")
    assert var_43 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=3.8, credits=var_43, has_violation=False)
    assert var_47 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_43, lab=var_47, quiz1=var_43, quiz2=var_47, exam=b"Uk"
        )


def test_23():
    var_43 = calc_.gpa(scores=b"C\x14")
    assert var_43 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_43, lab=var_43, quiz1=var_43, quiz2=var_43, exam=483)

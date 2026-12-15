# Lab13 — Автомат тест үүсгэлт

## 1. Оюутны мэдээлэл

- Хичээл: F.CSA313
- Оюутан: С.Төгөлдөр
- Оюутны код: B232270801

## 2. Ашигласан орчин

- Үйлдлийн систем: WSL Ubuntu
- Python: 3.14.4
- Hypothesis: 6.170.36
- Mutmut: 3.10.0
- Pynguin: 0.48.0
- pytest: 8.4.2
- pytest-cov: 7.1.0

## 3. Лабораторийн зорилго

calc.py модуль дээр хайлтад суурилсан,
шинж чанарт суурилсан болон LLM-д суурилсан
автомат тест үүсгэх аргуудыг харьцуулах.

Эх кодыг лабораторийн турш өөрчлөхгүй.

## 4. Хэсэг A — Pynguin

### 4.1. Туршилтын үр дүн

| Үзүүлэлт | Үр дүн |
|---|---|
| Хайлтын хугацааны тохиргоо | 60 секунд |
| Нийт тест | 24 |
| Passed | 24 |
| Failed | 0 |
| Xfailed | 0 |
| Ажилласан хугацаа | 0.68 секунд |
| Line coverage | 97.4% (38/39) |
| Branch coverage | 96.7% (29/30) |
| Хамрагдаагүй мөр | 53 |
| Нуугдсан алдаа | Илрүүлээгүй |

### 4.2. Үүсгэсэн тестүүдийн ажиглалт

1. test_0 нь letter_grade(-1062) оролтод
   ValueError үүсэж байгааг pytest.raises
   ашиглан шалгасан.

2. test_2 нь letter_grade(50) функцийн
   буцаах утга F байгааг assert хийсэн.
   Энэ нь одоогийн зан төлөвийг хадгалсан
   regression тестийн жишээ юм.

3. test_19 нь scholarship(3.8, 2143, False)
   оролтод 100 буцааж байгааг шалгасан.
   Pynguin бодит хэрэглээнд түгээмэл биш
   кредитийн утга автоматаар үүсгэсэн.

### 4.3. Xfail тэмдэглэгээ

Энэ удаагийн Pynguin ажиллуулалтаар xfail
тэмдэглэгээтэй тест үүсээгүй.

Ерөнхийдөө Pynguin зарим exception үүсгэсэн
тестийг xfail(strict=True) гэж тэмдэглэдэг.
Энэ нь заавал програмын алдаа илрүүлсэн
гэсэн үг биш юм.

### 4.4. Нуугдсан алдааг илрүүлсэн эсэх

Pynguin-ийн үүсгэсэн 24 тест бүгд амжилттай
ажилласан боловч нуугдсан алдааг илрүүлсэн
нотолгоо гараагүй.

Pynguin нь спецификацид тулгуурлан зөв
зан төлөвийг тодорхойлохын оронд одоогийн
зан төлөвийг assertion болгон хадгалдаг.

Line coverage 97.4%, Branch coverage 96.7%
гарсан боловч өндөр хамралт нь програм
алдаагүй гэсэн баталгаа биш юм.

### 4.5. Туршилтын нотолгоо

- results/environment.txt
- results/pynguin-run.txt
- results/pytest-pynguin.txt
- results/cov-pynguin.json
- results/coverage-pynguin.txt


## 5. Хэсэг B — Hypothesis

### 5.1. Property-based testing

Нийт 14 шинж чанарын тест бичсэн.

Ашигласан шинж чанарын төрлүүд:

- Output set
- Range
- Monotonicity
- Metamorphic property
- Invariant
- Error contract

total_score функцийн таван талбарын доод
болон дээд хязгаарыг тус тусад нь шалгасан.
Нэг талбарт буруу утга өгөх үед бусад
талбаруудад зөв утга өгсөн.

### 5.2. B1 — Туршилтын үр дүн

| Үзүүлэлт | Үр дүн |
|---|---|
| Нийт тест | 14 |
| Passed | 13 |
| Failed | 1 |
| Хугацаа | 2.44 секунд |
| Нуугдсан алдаа | Илрүүлсэн |
| Алдаа илрүүлсэн тест | test_invalid_lab |

### 5.3. Shrinking болон сөрөг жишээ

Hypothesis-ийн олсон сөрөг жишээ:

    att = 0
    lab = 41
    quiz1 = 0
    quiz2 = 0
    exam = 0

Спецификацийн дагуу lab нь 0-40 хооронд
байх ёстой.

Expected: ValueError
Actual: DID NOT RAISE ValueError

Hypothesis нь lab=41 гэсэн хялбар
сөрөг жишээ олсон.

Энэ нь лабораторийн онооны дээд хязгаарын
шалгалт алдаатай байгааг харуулж байна.

Pynguin өндөр coverage гаргасан боловч
нуугдсан алдааг илрүүлээгүй.
Hypothesis нь спецификацид суурилсан
шинж чанараар уг алдааг илрүүлсэн.

### 5.4. Туршилтын нотолгоо

- results/hypothesis-initial.txt
- results/hypothesis-bug.txt


### 5.5. B2 — Explicit example болон strict xfail

Hypothesis-ийн илрүүлсэн сөрөг жишээг
@example ашиглан тестэд хадгалсан.

    @example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)

Мэдэгдэж байгаа алдааг
@pytest.mark.xfail(strict=True)
тэмдэглэгээгээр тэмдэглэсэн.

strict=True нь алдаа засагдаж тухайн тест
амжилттай болбол XPASS-ийг алдаа гэж үзнэ.

calc.py эх кодыг өөрчлөөгүй.

### 5.6. Hypothesis coverage

| Үзүүлэлт | Үр дүн |
|---|---|
| Нийт тест | 14 |
| Passed | 13 |
| Xfailed | 1 |
| Failed | 0 |
| Хугацаа | 1.24 секунд |
| Line coverage | 94.9% (37/39) |
| Branch coverage | 93.3% (28/30) |
| Хамрагдаагүй мөр | 47, 63 |
| Нуугдсан алдаа | Илрүүлсэн |

### 5.7. Pynguin болон Hypothesis харьцуулалт

| Арга | Line coverage | Branch coverage | Алдаа илрүүлсэн |
|---|---|---|---|
| Pynguin | 97.4% | 96.7% | Үгүй |
| Hypothesis | 94.9% | 93.3% | Тийм |

Pynguin нь Hypothesis-ээс өндөр хамралттай
боловч нуугдсан алдааг илрүүлээгүй.

Hypothesis нь спецификацид суурилсан
шинж чанараар лабораторийн онооны
дээд хязгаарын алдааг илрүүлсэн.

Иймээс coverage өндөр байх нь програмын
зөв ажиллагааны бүрэн баталгаа биш юм.

### 5.8. B2 туршилтын нотолгоо

- results/pytest-hypothesis.txt
- results/cov-hypothesis.json
- results/coverage-hypothesis.txt


## 6. Хэсэг C — AI-assisted test generation

### 6.1. AI1 — ChatGPT

- AI: ChatGPT
- Model: GPT-6.2
- Date: 2026-12-15
- Prompt: prompts/ai1.md
- Test: tests_ai1/test_calc_ai1.py

### 6.2. AI1 Before/After үр дүн

| Үзүүлэлт | Before | After |
|---|---|---|
| Нийт тест | 46 | 58 |
| Passed | 45 | 56 |
| Failed | 1 | 0 |
| Xfailed | 0 | 2 |
| Line coverage | 100.0% | 100.0% |
| Branch coverage | 100.0% | 100.0% |
| Хугацаа | 0.31 сек | 0.31 сек |

### 6.3. Амжилтгүй тестийн ангилал

| Тест | Алдаа | Ангилал | Арга хэмжээ |
|---|---|---|---|
| test_total_score_invalid[values3] | Line 109: DID NOT RAISE ValueError | Code bug | Strict xfail |
| test_total_score_upper_bound_bug | Нийт оноо 101 болсон | Code bug | Strict xfail |

AI hallucination илрээгүй.

Спецификацид lab нь 0-40 хооронд байх
ёстой боловч эх код 50 хүртэл зөвшөөрсөн.

Энэ алдаанаас болж нийт оноо 100-аас
хэтрэх боломжтой.

Хоёр xfail нь хоёр өөр үндсэн алдаа биш,
нэг алдааны хоёр өөр илрэл юм.

### 6.4. AI1 сайжруулалтын давталт

Анхны тест 100% line болон branch coverage
гаргасан тул хамрагдаагүй мөр байгаагүй.

Хоёр дахь prompt-оор дараах тестүүдийг нэмсэн:

- Тэтгэлгийн кредитийн хязгаарын 5 тест
- Бутархай онооны хязгаарын 6 тест
- Нийт онооны invariant шалгах 1 тест

Нийт 12 тест нэмэгдсэн.

Coverage өөрчлөгдөөгүй боловч тестийн
оролтын хамрах хүрээ өргөжсөн.

### 6.5. Туршилтын хязгаарлалт

ChatGPT нь өмнөх Hypothesis туршилтын
үр дүнг мэдэж байсан учраас нуугдсан
алдааг бие даан илрүүлсэн гэж үзэхгүй.

### 6.6. AI1 туршилтын нотолгоо

- prompts/ai1.md
- results/pytest-ai1-before.txt
- results/cov-ai1-before.json
- results/coverage-ai1-before.txt
- results/pytest-ai1-after.txt
- results/cov-ai1-after.json
- results/coverage-ai1-after.txt


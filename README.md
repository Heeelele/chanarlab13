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


## 7. AI2 — Google Gemini

### 7.1. Зорилго

Google Gemini ашиглан calc.py модулийн спецификацид
суурилсан pytest тестүүдийг автоматаар үүсгэж,
ChatGPT болон бусад автомат тестийн аргуудтай харьцуулах.

### 7.2. Анхны тестийн үр дүн

- Нийт тест: 80
- Passed: 77
- Failed: 3
- Line coverage: 100.0% (39/39)
- Branch coverage: 100.0% (30/30)
- Missing lines: байхгүй
- Missing branches: байхгүй
- Ажилласан хугацаа: 0.38 секунд

### 7.3. Алдааны ангилал

| Тест | Алдаа | Ангилал | Авсан арга хэмжээ |
|---|---|---|---|
| test_normal_and_boundary_gpa[scores6-expected6] | 15/6 гэсэн буруу expected утга | AI-ийн алдаа | 14/6 болгож зассан |
| test_out_of_range_component_raises_value_error[0-40.01-5-5-15] | ValueError үүсээгүй, тестийн 160-р мөр | Програмын алдаа | Strict xfail |
| test_out_of_range_component_raises_value_error[10-50-10-10-30] | ValueError үүсээгүй, тестийн 160-р мөр | Програмын алдаа | Strict xfail |

GPA-ийн зөв тооцоолол:

    (4 + 4 + 3 + 2 + 1 + 0) / 6 = 14 / 6

Gemini анхны тестэд 15/6 гэж буруу тооцоолсон.
Энэ нь үндсэн програмын алдаа биш, AI-ийн үүсгэсэн
тестийн expected утгын алдаа юм.

### 7.4. Нуугдсан алдаа

Спецификацийн дагуу лабораторийн оноо 0-40 байна.
Гэвч calc.py нь лабораторийн оноог 50 хүртэл зөвшөөрдөг.

Gemini нь lab=40.01 болон lab=50 утгуудаар
нэг үндсэн алдааг хоёр өөр тестээр илрүүлсэн.

Үндсэн calc.py файлыг өөрчлөөгүй.

### 7.5. Сайжруулалтын давталт

Gemini-д анхны тестийн үр дүн, coverage болон
алдааны ангиллыг өгч тестүүдийг сайжруулсан.

- GPA-ийн expected утгыг зассан.
- Бодит програмын алдаатай хоёр тестийг strict xfail болгосон.
- Илүүдэл нөхцөлт илэрхийллийг хялбарчилсан.
- Нэмэлт 18 boundary тестийн тохиолдол оруулсан.
- Нэг давхардсан тест байгаа.
- Зарим бутархай онооны нарийвчлал спецификацид
  тодорхой бичигдээгүй тул босго утгын тайлбараар шалгасан.

### 7.6. Before / After харьцуулалт

| Үзүүлэлт | Before | After |
|---|---:|---:|
| Нийт тест | 80 | 98 |
| Passed | 77 | 96 |
| Failed | 3 | 0 |
| Xfailed | 0 | 2 |
| Line coverage | 100.0% | 100.0% |
| Branch coverage | 100.0% | 100.0% |
| AI-ийн буруу expected утга | 1 | 0 |

Coverage анхнаасаа 100% байсан тул сайжруулалтын
давталтаар coverage нэмэгдээгүй. Харин тестийн
зөв байдал болон boundary шалгалтууд сайжирсан.

### 7.7. Нотлох файлууд

- prompts/ai2.md
- tests_ai2/test_calc_ai2.py
- results/ai2-before.py.txt
- results/pytest-ai2-before.txt
- results/pytest-ai2-after.txt
- results/cov-ai2-before.json
- results/cov-ai2-after.json
- results/coverage-ai2-before.txt
- results/coverage-ai2-after.txt


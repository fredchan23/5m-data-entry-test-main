# Repository: data-science-entry-test (Completed Solutions)

**Purpose:** This repository contains completed solutions for the SCTP data-science entry assessment. All seven question files are implemented under the `src/` directory and have been executed; combined outputs are saved in `results.txt` at the repository root for the assessor to review.

**Status:** Tasks completed — code implemented, verified by running each script, and outputs captured in `results.txt`.

**Files of interest:**

- `src/q1.py` through `src/q7.py` : Implementations for Questions 1–7.
- `results.txt` : Combined run outputs from all scripts (assessor's quick view).

**Quick summary of implementations:**

- `q1.py`: `swap(x, y)` — validates numeric inputs, returns `-1` for non-numeric, prints swapped values.
- `q2.py`: `find_and_replace(lst, find_val, replace_val)` — validates `lst` is a list, replaces occurrences and returns modified list.
- `q3.py`: `update_dictionary(dct, key, value)` — validates `dct` is a dict, prints original value if key exists, updates and returns dict.
- `q4.py`: `string_reverse(s)` — validates `s` is a string, returns reversed string.
- `q5.py`: `check_divisibility(num, divisor)` — validates numeric inputs, handles division-by-zero, returns boolean.
- `q6.py`: `find_first_negative(lst)` — uses a `while` loop to locate and return first negative or "No negatives".
- `q7.py`: `Car` class — implements `__init__` and `describe_car()`; example instance created for `2020 Toyota Corolla`.

**How to run (PowerShell):**
Run individual scripts:

```
python src\q1.py
python src\q2.py
...
python src\q7.py
```

Run all and recreate `results.txt` (PowerShell one-liner):

```
$results = 'results.txt'; '=== q1.py ===' | Out-File $results -Encoding utf8; python src\q1.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q2.py ===' | Out-File $results -Encoding utf8 -Append; python src\q2.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q3.py ===' | Out-File $results -Encoding utf8 -Append; python src\q3.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q4.py ===' | Out-File $results -Encoding utf8 -Append; python src\q4.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q5.py ===' | Out-File $results -Encoding utf8 -Append; python src\q5.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q6.py ===' | Out-File $results -Encoding utf8 -Append; python src\q6.py | Out-File $results -Encoding utf8 -Append; '' | Out-File $results -Encoding utf8 -Append; '=== q7.py ===' | Out-File $results -Encoding utf8 -Append; python src\q7.py | Out-File $results -Encoding utf8 -Append;
```

**View results:**

- Open `results.txt` in a text editor to review the combined outputs from all seven scripts.

**Notes for the assessor:**

- All functions return the values specified by the problems; for invalid inputs some functions return `-1` as requested.

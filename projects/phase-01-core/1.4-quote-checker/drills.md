# C.1 — Nano-drills

**Atom:** 1.4 — Basic operators
**Time per drill:** 60 seconds or less
**Tools:** the Python REPL only. No editor, no file, no `print()`.

## How to use this file

1. Read the drill.
2. Say the answer out loud before you press Enter.
3. Press Enter. Compare.
4. If you were wrong, write down the number and the reason. Then reread the note section named in the last column.
5. Come back to the wrong ones after one day.

A drill is done when you get it right twice, on two different days, without a hint.

## Set A — arithmetic

| # | Type this | Your answer | If wrong, reread |
|---|---|---|---|
| A1 | `17 // 5` | | The rules — arithmetic |
| A2 | `17 % 5` | | The rules — arithmetic |
| A3 | `17 / 5` | | The rules — arithmetic |
| A4 | `-17 // 5` | | Traps — floor, not truncate |
| A5 | `-17 % 5` | | Traps — sign follows the divisor |
| A6 | `2 ** 3 ** 2` | | Precedence ladder — right to left |
| A7 | `-3 ** 2` | | Precedence ladder — unary minus |
| A8 | `(-3) ** 2` | | Precedence ladder — brackets first |

## Set B — comparison

| # | Type this | Your answer | If wrong, reread |
|---|---|---|---|
| B1 | `3 == 3.0` | | Mixed types |
| B2 | `True == 1` | | Mixed types — bool is an int |
| B3 | `"Z" < "a"` | | Comparison — character codes |
| B4 | `"10" < "9"` | | Traps — text sorts as text |
| B5 | `0 < 5 > 2` | | Precedence — chained comparison |
| B6 | `0.1 + 0.2 == 0.3` | | Traps — never compare floats with `==` |

## Set C — logical

| # | Type this | Your answer | If wrong, reread |
|---|---|---|---|
| C1 | `0 or "x"` | | Logical — returns an operand |
| C2 | `"x" and 0` | | Logical — returns an operand |
| C3 | `not ""` | | Logical — always a real bool |
| C4 | `True or False and False` | | Precedence — `and` before `or` |
| C5 | `(True or False) and False` | | Precedence — brackets first |
| C6 | `not 1 == 2` | | Precedence — `not` is looser than `==` |
| C7 | `(not 1) == 2` | | Precedence — brackets first |

## Set D — the anchor's traps

| # | Do this | Your answer | If wrong, reread |
|---|---|---|---|
| D1 | `qty = 0`, then `qty or 1` | | Traps — a real zero hidden by `or` |
| D2 | `100 // 3`, `100 % 3`, `100 // 3 + 100 % 3` | | The anchor — exact split |
| D3 | `net_total - 108.7065` after you load the anchor | | Success criteria — tolerance |

D3 only works after you run `python3 -i quote_checker.py` from the project folder. The drill is to explain why the value is tiny and not zero.

---

## Answers

Do not read past this line until you have written your own answers.

| # | Result | Why, in one line |
|---|---|---|
| A1 | `3` | floor division drops the fraction |
| A2 | `2` | `17 - (3 * 5)` |
| A3 | `3.4` | `/` always gives a float |
| A4 | `-4` | floor goes to the lower number, not toward zero |
| A5 | `3` | the sign of `%` follows the divisor |
| A6 | `512` | `**` groups right to left: `2 ** 9` |
| A7 | `-9` | unary minus applies after `**` |
| A8 | `9` | brackets force `(-3) ** 2` |
| B1 | `True` | int and float compare by value |
| B2 | `True` | `bool` is a kind of `int` |
| B3 | `True` | uppercase letters have lower character codes |
| B4 | `True` | text compares character by character, not as a number |
| B5 | `True` | `(0 < 5) and (5 > 2)` |
| B6 | `False` | floats store binary fractions; the sum has a tail |
| C1 | `'x'` | `or` returns the first truthy operand |
| C2 | `0` | `and` returns the first falsy operand, and `"x"` is truthy |
| C3 | `True` | `not` always returns a real bool |
| C4 | `True` | `True or (False and False)` |
| C5 | `False` | brackets make the left side `True`, then `True and False` |
| C6 | `True` | `not (1 == 2)` |
| C7 | `False` | `False == 2` is `False`, because `bool` is an `int` |
| D1 | `1` | `0` is falsy, so `or` returns the right operand |
| D2 | `33`, `1`, `34` | base plus remainder restores part of the deposit |
| D3 | about `-1.4e-14` | float storage noise, not a calculation error |

## Score

| Date | Set A | Set B | Set C | Set D | Wrong numbers |
|---|---|---|---|---|---|
| | /8 | /6 | /7 | /3 | |

Two clean runs on two days means the drills are done.

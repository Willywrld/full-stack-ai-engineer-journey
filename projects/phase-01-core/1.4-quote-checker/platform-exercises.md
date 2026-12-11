# C.3 — Real platform exercises

**Atom:** 1.4 — basic operators: arithmetic, comparison, logical
**Allowed:** atoms 1.1 to 1.4 only. Numbers, names, `+ - * / // % **`, comparisons, `and or not`.
**Not yet:** `print()` and `input()` (1.5), `if` (1.6), loops (1.9), functions (1.12), lists (1.8).

## The adaptation rule

Every platform task below was written for a later atom. Most of them wrap the answer in a
function, and several read the input with `input()`. You cannot submit a full solution yet.

So you do this instead:

1. Read the task statement.
2. Copy the sample input values into the REPL as plain names. Do not call `input()`.
3. Do the maths at the `>>>` prompt, or in a scratch file with no output calls.
4. Write your result in the box under the task.
5. Skip the function wrapper. Come back and submit after atom 1.12.

This is not cheating. It is the same work with the parts you have not learned yet cut away. The
note keeps the rule: no syntax from a later atom, ever.

## Tier 1 — pure operators, do it now

| # | Platform | Task | What it needs | Link |
|---|---|---|---|---|
| 1 | HackerRank | Arithmetic Operators | `+ - *` | https://www.hackerrank.com/challenges/python-arithmetic-operators/problem |
| 2 | HackerRank | Python: Division | `/` and `//` | https://www.hackerrank.com/challenges/python-division/problem |
| 3 | HackerRank | Integers Come In All Sizes | `**` on big integers | https://www.hackerrank.com/challenges/python-integers-come-in-all-sizes/problem |
| 4 | HackerRank | Power — Mod Power | `**` then `%` | https://www.hackerrank.com/challenges/python-power-mod-power/problem |
| 5 | HackerRank | Mod Divmod | `//` and `%` | https://www.hackerrank.com/challenges/python-mod-divmod/problem |
| 6 | LeetCode | 2235. Add Two Integers | `+` on signed numbers | https://leetcode.com/problems/add-two-integers/ |
| 7 | CodeSignal | Arcade Intro, level 1: `centuryFromYear` | `//` and grouping | https://app.codesignal.com/arcade/intro/level-1 |
| 8 | Exercism | Guido's Gorgeous Lasagna | `-` and `*` | https://exercism.org/tracks/python/exercises/guidos-gorgeous-lasagna |
| 9 | Exercism | Currency Exchange | `//` and `%` | https://exercism.org/tracks/python/exercises/currency-exchange |
| 10 | Exercism | Black Jack | comparisons and `and` | https://exercism.org/tracks/python/exercises/black-jack |

## Tier 1 cards

### 1. Arithmetic Operators

**Task:** given two integers, show their sum, their difference and their product.
**Sample input:** `3` and `5`.

```text
a, b = 3, 5
a + b
a - b
a * b
```

**Answer:** `8`, `-2`, `15`.
**Trap:** the difference is not the absolute difference. Order matters.

### 2. Python: Division

**Task:** show integer division and float division of the same pair.
**Sample input:** `4` and `3`.

```text
a, b = 4, 3
a // b
a / b
```

**Answer:** `1`, `1.3333333333333333`.
**Trap:** `/` always gives a float, even when the division is exact. `4 / 2` is `2.0`.

### 3. Integers Come In All Sizes

**Task:** compute `a**b + c**d` for four integers.
**Sample input:** `9 29 7 27`.

```text
a, b, c, d = 9, 29, 7, 27
a**b + c**d
```

**Answer:** `4710194409608608369201743232`.
**Trap:** no overflow, no `int` limit. Do not add a cast. Python grows the integer.

### 4. Power — Mod Power

**Task:** show `a**b` and then `a**b % m`.
**Sample input:** `3 4 5`.

```text
a, b, m = 3, 4, 5
a**b
a**b % m
```

**Answer:** `81`, `1`.
**Trap:** `%` binds looser than `**`, so `a**b % m` already means `(a**b) % m`. Do not write
`a ** (b % m)`; that is a different number.
**Deferred:** `pow(a, b, m)` gives the same answer faster. It is a built-in function call, so it
waits for atom 1.12.

### 5. Mod Divmod

**Task:** show the quotient and the remainder of a division.
**Sample input:** `177 10`.

```text
a, b = 177, 10
a // b
a % b
a / b
```

**Answer:** `17`, `7`, `17.7`.
**Trap:** the task uses `divmod()`, which returns a pair. A pair is a tuple, and tuples are
deferred. Use `//` and `%` as two separate expressions.
**Check the rule:** `17 * 10 + 7` gives `177` again. Say that rule out loud: `a == (a // b) * b + a % b`.

### 6. LeetCode 2235 — Add Two Integers

**Task:** return the sum of two integers, which may be negative.
**Sample input:** `12` and `5`, then `-10` and `4`.

```text
12 + 5
-10 + 4
```

**Answer:** `17`, `-6`.
**Trap:** `-10 + 4` reads as `(-10) + 4`. Unary minus is tighter than `+`.

### 7. CodeSignal — centuryFromYear

**Task:** a year belongs to a century. Year 1 to 100 is century 1. Year 101 starts century 2.
**Sample input:** `1905`, `1700`, `1601`.

```text
year = 1905
(year - 1) // 100 + 1
```

**Answer:** `20` for 1905, `17` for 1700, `17` for 1601.
**Trap:** `year // 100 + 1` is wrong. It gives 20 for 1905 by luck, then 18 for 1700 instead of
17. The `- 1` moves the boundary so that the last year of a century stays inside it.
**Why this is an operator drill:** two operators, one boundary, one off-by-one that costs a mark.

### 8. Guido's Gorgeous Lasagna

**Task:** a lasagna bakes for 40 minutes and takes 2 minutes of work per layer. Write the time
left after 30 minutes in the oven.

```text
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2
EXPECTED_BAKE_TIME - 30
layers = 3
layers * PREPARATION_TIME
```

**Answer:** `10` minutes left, `6` minutes to prepare three layers.
**Trap:** `40 - 30` is a number, not a duration type. Nothing to import, nothing to format yet.

### 9. Currency Exchange

**Task:** how many whole bills fit in an amount, and how much is left over.

```text
amount = 2000
bill = 300
amount // bill
amount % bill
(amount // bill) * bill + amount % bill
```

**Answer:** `6`, `200`, `2000`.
**Trap:** the last line is the same rule as card 5. If it does not give the amount back, one of
the two operators is wrong.
**Deferred:** the real task multiplies by an exchange rate and returns floats with many digits.
That is the same tolerance problem as the anchor. Read `breaks.md`, break 4.

### 10. Black Jack

**Task:** compare card values and decide a winner.

```text
card_k = 10
card_a = 1
card_k > card_a
card_k == 10 and card_a == 1
```

**Answer:** `True`, `True`.
**Trap:** an ace counts as 1 or 11 depending on the hand. That choice needs `if`, so it waits for
atom 1.6. Compare values now; decide later.
**Deferred:** the task also returns `None` for a draw. `None` arrives with atom 1.8.

## Not yet — do not open these

| Task or page | Why it waits | Atom |
|---|---|---|
| HackerRank Python If-Else | needs `if` | 1.6 |
| HackerRank Loops | needs `for` | 1.9 |
| HackerRank Print Function | needs `print()` | 1.5 |
| Any task with `input()` | reads from the keyboard | 1.5 |
| Any LeetCode answer with `class Solution` | needs `def` and `return` | 1.12 |
| Bit tricks, XOR, `<<`, `>>` | bitwise operators | 8.3 |

Put these on a "later" list. Do not read the discussions yet. They are full of list
comprehensions, `round()`, and imports, and each one is a rule break for this atom.

## Result log

Write the date, the task number, your answer and whether it was right the first time.

| Date | Task | Your answer | First time right? | Note |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## What this set proves

- Ten tasks, ten sources, one rule set. Only atoms 1.1 to 1.4 appear.
- Four of the ten turn on a boundary: `//` vs `/`, `%` sign, `**` grouping, the century edge.
- Three of the ten are the anchor in disguise: quotient and remainder, then check the parts.
- Every deferred item names its atom. Nothing is left as a vague "later".

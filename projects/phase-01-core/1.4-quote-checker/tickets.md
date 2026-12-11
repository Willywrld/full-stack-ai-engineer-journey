# C.2 — Junior tickets

**Atom:** 1.4 — Basic operators
**How to use:** each ticket is a small job in the Quote Checker. Read the ticket, make the change in `quote_checker.py`, then check the acceptance criteria at the REPL. Answers are at the bottom. Do not read them first.

**Rules for every ticket:**

- Use atoms 1.1 to 1.4 only. No `print()`, `if`, loop, function or import.
- Change only what the ticket asks for.
- Report the exact REPL echo in the ticket's result table.
- Put the file back to the reference state after the ticket, unless the ticket says to keep the change.

---

## T-1 — The tax total is wrong

**Reporter:** Lena Ortiz, sales-ops
**Priority:** high

**Context:** A colleague wrote a one-line price check for a 25% tax rate:

```python
price = 80.0
tax_rate = 0.25
price * 1 + tax_rate
```

The result is `80.25`. The customer should pay `100.0`. The tax is missing almost all of its value.

**Task:** Explain the grouping. Write the corrected expression in the file as a comment, under the name `price_with_tax`, with `price = 80.0` and `tax_rate = 0.25`.

**Acceptance criteria:**

| Check | Required |
|---|---|
| `price * 1 + tax_rate` | `80.25` |
| `price * (1 + tax_rate)` | `100.0` |
| One sentence in a comment | names which operator runs first in the wrong line |

**Hint:** the ladder puts `*` before `+`. The `1` joins the price before the rate is added.

---

## T-2 — A 12% discount gets approved

**Reporter:** Marco Bell, finance
**Priority:** high

**Context:** A quote asked for a 12% discount. The file said `approved` was `True`. Policy allows 10% at most.

**Task:** Set `discount_pct = 0.12` and `policy_max = 0.10`. Keep every other input. Read the three verdicts.

**Acceptance criteria:**

| Name | Required echo |
|---|---|
| `discount_pct <= policy_max` | `False` |
| `within_budget` | `True` |
| `within_policy` | `False` |
| `approved` | `False` |

**Hint:** `approved` joins two verdicts with `and`. One false operand is enough.

---

## T-3 — Four payers, one unit left over

**Reporter:** Lena Ortiz, sales-ops
**Priority:** medium

**Context:** A customer wants to split a 101.00 deposit between 4 payers. The current file splits between 3 payers only and has three part names.

**Task:** Set `deposit_whole = 101` and `payers = 4`. Add `deposit_fourth = deposit_base`. Change `deposit_check` so it adds all four parts.

**Acceptance criteria:**

| Name | Required echo |
|---|---|
| `deposit_base` | `25` |
| `deposit_remainder` | `1` |
| `deposit_first` | `26` |
| `deposit_second` | `25` |
| `deposit_third` | `25` |
| `deposit_fourth` | `25` |
| `deposit_check` | `True` |

**Hint:** `101 // 4` is `25`. `101 % 4` is `1`. The first payer takes the remainder.

---

## T-4 — A free sample line adds 12.50

**Reporter:** Marco Bell, finance
**Priority:** high

**Context:** Someone "fixed" an empty line with this:

```python
line_a = unit_a * (qty_a or 1)
```

This is wrong. A quantity of `0` is a real quantity, not a missing value. The line must cost `0.0`.

**Task:** Set `qty_a = 0`. First read `unit_a * (qty_a or 1)`. Then restore the correct rule `unit_a * qty_a` in the file and read the line totals and the subtotal.

**Acceptance criteria:**

| Expression | Required echo |
|---|---|
| `unit_a * (qty_a or 1)` | `12.5` |
| `line_a` | `0.0` |
| `line_b` | `34.0` |
| `line_c` | `30.0` |
| `subtotal` | `64.0` |

**Hint:** `or` returns an operand. It cannot tell `0` from a missing value. Only `is None` can, and the anchor has no `None` input.

---

## T-5 — The money check says False

**Reporter:** Marco Bell, finance
**Priority:** medium

**Context:** Finance added a check to the end of the file:

```python
net_total == 108.7065
```

It echoes `False`, but the arithmetic is right. Someone wants to change the numbers to make it `True`. Do not do that.

**Task:** Keep `net_total` as it is. Replace the equality check with a tolerance chain that proves the value is within one thousandth of `108.7065`. Name it `net_total_ok`.

**Acceptance criteria:**

| Expression | Required echo |
|---|---|
| `net_total == 108.7065` | `False` |
| `net_total_ok` | `True` |
| `net_total` | `108.70649999999999` |

**Hint:** two comparisons joined by `and` can form one chain: `low < value < high`. `not` and `and` are both allowed.

---

## T-6 — New quote, same rule

**Reporter:** Lena Ortiz, sales-ops
**Priority:** medium

**Context:** A new order arrives:

- 4 boxes at 9.99
- 10 packs at 2.50
- 2 wrenches at 45.00
- discount 8%, policy ceiling 10%, tax 19%, budget 200.00
- deposit 100.00, 3 payers

**Task:** Change the six input constants. Do not change any rule. Echo the full 17-name report.

**Acceptance criteria:**

| Name | Required echo |
|---|---|
| `line_a` | `39.96` |
| `line_b` | `25.0` |
| `line_c` | `90.0` |
| `subtotal` | `154.96` |
| `discount_amount` | `12.3968` |
| `discounted` | `142.5632` |
| `tax_amount` | `27.087008` |
| `net_total` | `169.650208` |
| `within_budget` | `True` |
| `within_policy` | `True` |
| `approved` | `True` |
| `deposit_base` | `33` |
| `deposit_remainder` | `1` |
| `deposit_first` | `34` |
| `deposit_second` | `33` |
| `deposit_third` | `33` |
| `deposit_check` | `True` |

**Hint:** the deposit split does not depend on the quote total. Only `deposit_whole` and `payers` feed it.

---

## Answer key

### T-1

```python
price = 80.0
tax_rate = 0.25
price * 1 + tax_rate        # 80.25   the 1 joins the price, then the rate is added
price * (1 + tax_rate)      # 100.0   the rate joins the 1 first
```

The wrong line groups as `(price * 1) + tax_rate`. Multiplication is tighter than addition. The brackets make the rate apply to the whole price.

### T-2

With `discount_pct = 0.12`: `discount_amount` is `12.18`, `discounted` is `89.32`, `tax_amount` is `16.9708`, `net_total` is `106.29079999999999`. The net total is still under 150, so `within_budget` is `True`. The discount is over the ceiling, so `within_policy` is `False`. `True and False` is `False`.

### T-3

```python
deposit_base = 101 // 4          # 25
deposit_remainder = 101 % 4      # 1
deposit_first = 25 + 1           # 26
deposit_fourth = 25
deposit_check = 26 + 25 + 25 + 25 == 101   # True
```

The remainder is always smaller than `payers`. One part can take it, and no part loses a unit.

### T-4

`qty_a or 1` returns `1` when `qty_a` is `0`, so the line becomes `12.5 * 1`. The correct line is `12.5 * 0` = `0.0`. A real zero is data. A missing value is `None`, and this anchor has no missing values.

### T-5

```python
net_total_ok = 108.7055 < net_total < 108.7075
```

The chain is two comparisons joined by `and`. The value `108.70649999999999` sits inside the range. One thousandth is wide enough for a money check at this scale. A tighter range also passes, for example one millionth on each side.

### T-6

All 17 values come from the same rules with new inputs. The only values that stay the same are the three deposit values that do not depend on the quote: `deposit_base` `33`, `deposit_remainder` `1`, `deposit_first` `34`.

## Result log

| Ticket | Done | First-try echo correct? | What went wrong |
|---|---|---|---|
| T-1 | [ ] | | |
| T-2 | [ ] | | |
| T-3 | [ ] | | |
| T-4 | [ ] | | |
| T-5 | [ ] | | |
| T-6 | [ ] | | |

A ticket is done when the acceptance table matches, the file is back to the reference state, and you can say why the fix works without reading the answer key.

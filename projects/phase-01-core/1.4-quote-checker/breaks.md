# Break-it evidence

**Atom:** 1.4 — basic operators
**File under test:** `quote_checker.py`
**Method:** change one name, rebuild the affected expressions, read the result, put the file back.

All values below are copied from real runs, not predicted. The run that made this file is
`python3 .scratch/evidence.py` against the solved file.

## Base run first

| # | Name | Value |
|---|---|---|
| 1 | `line_a` | `37.5` |
| 2 | `line_b` | `34.0` |
| 3 | `line_c` | `30.0` |
| 4 | `subtotal` | `101.5` |
| 5 | `discount_amount` | `10.15` |
| 6 | `discounted` | `91.35` |
| 7 | `tax_amount` | `17.3565` |
| 8 | `net_total` | `108.70649999999999` |
| 9 | `within_budget` | `True` |
| 10 | `within_policy` | `True` |
| 11 | `approved` | `True` |
| 12 | `deposit_base` | `33` |
| 13 | `deposit_remainder` | `1` |
| 14 | `deposit_first` | `34` |
| 15 | `deposit_second` | `33` |
| 16 | `deposit_third` | `33` |
| 17 | `deposit_check` | `True` |

---

## Break 1 — policy ceiling

**Change:** `discount_pct = 0.15`
**Expect:** the discount leaves policy, `approved` turns false, the money still computes.

| Name | Result |
|---|---|
| `discount_amount` | `15.225` |
| `discounted` | `86.275` |
| `tax_amount` | `16.39225` |
| `net_total` | `102.66725000000001` |
| `within_budget` | `True` |
| `within_policy` | `False` |
| `approved` | `False` |

**Why this is the right result:** 15% is above the 10% ceiling, so `0.15 <= 0.10` is false.
The budget check still passes, because a bigger discount makes the quote cheaper. One false
operand is enough to make `and` false.

**What it teaches:** `<=` keeps the boundary inclusive. `and` reports the second operand only
when the first is true; with two real bools here, the answer is a real bool.

**Restore:** `discount_pct = 0.10`

---

## Break 2 — budget

**Change:** `budget = 100.0`
**Expect:** the quote is too dear, so `within_budget` and `approved` turn false. Policy still passes.

| Name | Result |
|---|---|
| `net_total` | `108.70649999999999` |
| `within_budget` | `False` |
| `within_policy` | `True` |
| `approved` | `False` |

**Why this is the right result:** 108.71 is above 100.0, so the first operand of `and` is false.

**What it teaches:** `and` stops at the first false operand. The left side is checked first, so
put the cheap check on the left when the order matters. Here both checks are equally cheap.

**Restore:** `budget = 150.0`

---

## Break 3 — deposit split with four payers

**Change:** `payers = 4`
**Expect:** base `25`, remainder `0`, three parts `25`, and `deposit_check` **false**.

| Name | Result |
|---|---|
| `deposit_base` | `25` |
| `deposit_remainder` | `0` |
| `deposit_first` | `25` |
| `deposit_second` | `25` |
| `deposit_third` | `25` |
| `deposit_check` | `False` |

**Why this is the right result:** the file holds exactly three part names. Three parts of 25
make 75, and the check compares 75 with 100. The division is exact for four payers, but the
split is not: one payer has no name yet.

**What it teaches:** `//` and `%` divide any count exactly, but a fixed list of names cannot
hold a count that changes. The fix is a fourth part, as ticket T-3 does by hand. A loop in
atom 1.9 makes the count free. Do not "fix" this by rounding the check.

**Restore:** `payers = 3`

---

## Break 4 — float equality on money

**Type at the `>>>` prompt:** `net_total == 108.7065`

| Expression | Result |
|---|---|
| `net_total == 108.7065` | `False` |
| `net_total - 108.7065` | `-1.4210854715202004e-14` |
| `-0.000001 < net_total - 108.7065 < 0.000001` | `True` |

**Why this is the right result:** the net total is mathematically 108.7065. A float stores it as
the nearest binary fraction, so the stored value is a very small step below the decimal literal.
The difference is about minus 1.4 times ten to the power of minus 14.

**What it teaches:** never test money floats with `==`. Compare a rounded cent value in a later
atom, or use a tolerance chain now. The chain is a chained comparison, so it means
`(-0.000001 < diff) and (diff < 0.000001)`.

**Restore:** nothing to change. This break only reads.

---

## Break 5 — the zero trap

**Change:** `qty_a = 0`, then compare the plain product with the guarded one.

| Expression | Result |
|---|---|
| `unit_a * qty_a` | `0.0` |
| `unit_a * (qty_a or 1)` | `12.5` |

**Why this is the right result:** an order of zero boxes is a real order with a real total of
zero. `or` returns the right operand when the left is falsy, and `0` is falsy. So the guard
hides a true zero and prints a full line total instead.

**What it teaches:** `or` is not a default-value tool. It returns an operand, not a bool. Use it
only when the falsy case and the missing case are the same thing, and here they are not.

**Restore:** `qty_a = 3`

---

## What the five breaks prove

1. The policy boundary is inclusive, and one false operand kills `approved`.
2. A false budget kills `approved` on its own.
3. The exact split works for three payers and stops at three names.
4. Money floats carry a tail, so `==` is the wrong test.
5. `or` hides a real zero.

No break needed a later atom to explain. That is the test that this evidence stays inside 1.4.

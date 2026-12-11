# Quote Checker

**Phase:** 1 — Python Foundations
**Atom:** 1.4 — Basic operators: arithmetic, comparison, logical
**Status:** solved — solution, drills, tickets, platform exercises and evidence are in this folder
**Folder:** `projects/phase-01-core/1.4-quote-checker/`

## Realism Contract

| Part | Answer |
|---|---|
| **Stakeholder** | Lena Ortiz, sales-ops lead at Northline Fasteners. She quotes small hardware orders by hand and sends them to the customer the same day. |
| **Input** | Three line items, each with a unit price and a quantity. One tax rate, one discount rate, one discount ceiling from company policy, one customer budget, one deposit amount and one payer count. All of these are named constants at the top of `quote_checker.py`. |
| **Output** | A fixed list of 17 named values, echoed by the Python REPL in a fixed order: three line totals, the subtotal, the discount, the discounted amount, the tax, the net total, three verdicts, and a five-part exact deposit split. |
| **Failure** | A discount above the 10% ceiling still gets approved, or the deposit parts do not add up to the deposit. Either one costs money or trust. The file must make both failures impossible to miss. |

**Why this is real work, not an exercise:** the numbers come from a quote that Lena sent on a Friday. The rule lives in a file so that the next quote gives the same answer, and so that anyone can read the rule.

**Scope note:** this atom has no formatted report. `print()` arrives in atom 1.5. The report is the REPL echo, and the evidence is a copy of that echo.

## The job

Lena quotes a fastening job with three lines:

- 3 boxes of anchor bolts at 12.50 each
- 8 packs of washers at 4.25 each
- 1 torque wrench at 30.00 each

The customer asks for a 10% trade discount. Company policy allows at most 10%. The customer budget is 150.00. The customer pays a 100.00 deposit, split between 3 payers.

Lena needs four answers before she can send the quote:

1. What is the net total after discount and 19% tax?
2. Is the quote inside the customer budget?
3. Is the discount inside company policy, and is the quote approved?
4. How do the three payers split the 100.00 deposit, to the cent, with no money lost?

## Spec

### 1. Inputs

These names and values are fixed. Do not rename them. The checks use them.

| Name | Value | Meaning |
|---|---|---|
| `unit_a`, `qty_a` | `12.5`, `3` | anchor bolts, price per box and box count |
| `unit_b`, `qty_b` | `4.25`, `8` | washers, price per pack and pack count |
| `unit_c`, `qty_c` | `30.0`, `1` | torque wrench, price and count |
| `tax_rate` | `0.19` | 19% tax |
| `discount_pct` | `0.10` | the discount Lena asks for |
| `policy_max` | `0.10` | the largest discount policy allows |
| `budget` | `150.0` | the customer budget |
| `deposit_whole` | `100` | deposit in whole currency units |
| `payers` | `3` | number of people who share the deposit |

### 2. Calculation order

Use this order exactly. A different order gives different numbers.

| Step | Name | Rule |
|---|---|---|
| 1 | `line_a` | `unit_a * qty_a` |
| 2 | `line_b` | `unit_b * qty_b` |
| 3 | `line_c` | `unit_c * qty_c` |
| 4 | `subtotal` | the sum of the three line totals |
| 5 | `discount_amount` | `subtotal * discount_pct` |
| 6 | `discounted` | `subtotal - discount_amount` |
| 7 | `tax_amount` | `discounted * tax_rate` |
| 8 | `net_total` | `discounted + tax_amount` |
| 9 | `within_budget` | `net_total <= budget` |
| 10 | `within_policy` | `discount_pct <= policy_max` |
| 11 | `approved` | `within_budget and within_policy` |
| 12 | `deposit_base` | `deposit_whole // payers` |
| 13 | `deposit_remainder` | `deposit_whole % payers` |
| 14 | `deposit_first` | `deposit_base + deposit_remainder` |
| 15 | `deposit_second` | `deposit_base` |
| 16 | `deposit_third` | `deposit_base` |
| 17 | `deposit_check` | the three parts add up to `deposit_whole` |

**Why discount comes before tax:** the customer pays tax on the price they actually pay, not on the list price.

**Why payer one takes the remainder:** the remainder is at most `payers - 1` whole units. One payer must take it, or the parts do not add up. The spec gives it to the first payer. A later atom will make the rule fair over time.

**Boundary rule:** `discount_pct <= policy_max` allows exactly 10%. A value of `0.1000001` fails. Use `<=`, not `<`.

### 3. Output contract

There is no `print()` in this atom. The file holds expressions. You run the file in interactive mode, then type each name at the `>>>` prompt.

Required order of the echo:

```text
line_a
line_b
line_c
subtotal
discount_amount
discounted
tax_amount
net_total
within_budget
within_policy
approved
deposit_base
deposit_remainder
deposit_first
deposit_second
deposit_third
deposit_check
```

Copy the whole session into `output.txt` when you finish, prompts included. A real transcript cannot be retyped by accident.

### 4. Constraints — no time travel

This project uses atoms 1.1 to 1.4 only. The file must not use a tool from a later atom.

| Not allowed here | Why | Arrives in |
|---|---|---|
| `print()` | output formatting | Atom 1.5 |
| `input()` | reading a quote from a person | Atom 1.5 |
| `if` / `else` | branch on the verdicts | Atom 1.6 |
| `for` / `while` | repeat over line items | Atom 1.9 |
| `def` / functions | factor the rule | Atom 1.12 |
| lists / dicts | hold the line items together | Atoms 1.8 and 1.10 |
| `import` / `Decimal` | exact decimal money | Phase 2 |
| `round()` | round the net total | Atom 1.5 |

[Deferred to Phase 2: `Decimal` and whole-cent arithmetic make the money exact. Atom 1.4 uses floats and accepts the last-digit noise.]

## Milestones

Work in order. Do not start the next milestone until the current one is right.

### M1 — Line totals and subtotal

- Write the nine input constants exactly as the spec gives them.
- Build `line_a`, `line_b`, `line_c` and `subtotal`.
- **Done when:** the four names echo `37.5`, `34.0`, `30.0`, `101.5`.

### M2 — Discount, tax and net total

- Build `discount_amount`, `discounted`, `tax_amount` and `net_total` in the spec order.
- **Done when:** the four names echo `10.15`, `91.35`, `17.3565`, `108.70649999999999`.
- **Do not** "fix" the last value by hand. The tail is float storage, not a mistake. Check it with a tolerance chain, or compare a rounded cent value in a later atom.

### M3 — Three verdicts

- Build `within_budget`, `within_policy` and `approved`.
- **Done when:** all three echo `True`.
- Then change `discount_pct` to `0.15` in memory only. `within_policy` and `approved` must echo `False`. Change it back.

### M4 — Exact deposit split

- Build `deposit_base`, `deposit_remainder`, the three parts and `deposit_check`.
- **Done when:** the six names echo `33`, `1`, `34`, `33`, `33`, `True`.
- Then change `payers` to `4` in memory only. The base becomes `25`, the remainder `0`, and all three parts become `25`.
- **Expect `deposit_check` to become `False`.** Three parts of 25 make 75, not 100. The file splits the deposit three ways only, so a fourth payer has no slot yet. This is the honest limit of atom 1.4. Ticket T-3 adds the fourth part by hand. Change `payers` back to `3`.

### M5 — Evidence

- Run the file in interactive mode.
- Type the 17 names in the required order.
- Copy the real session into `output.txt`. Do not retype it.
- Run the five breaks in the success criteria below.
- Write each break, its error or wrong value, and its fix into `breaks.md`.
- **Done when:** `output.txt` and `breaks.md` exist and hold real output, and the 17 values match the success table.

## Success criteria

### A. Values

The table is the acceptance test. Your echo must match it, in this order.

| # | Name | Required echo | Note |
|---|---|---|---|
| 1 | `line_a` | `37.5` | `12.5 * 3` |
| 2 | `line_b` | `34.0` | `4.25 * 8`; the `.0` stays |
| 3 | `line_c` | `30.0` | `30.0 * 1` |
| 4 | `subtotal` | `101.5` | sum of the three |
| 5 | `discount_amount` | `10.15` | 10% of the subtotal |
| 6 | `discounted` | `91.35` | subtotal minus discount |
| 7 | `tax_amount` | `17.3565` | 19% of the discounted amount |
| 8 | `net_total` | `108.70649999999999` | float tail is expected |
| 9 | `within_budget` | `True` | 108.71 is below 150.0 |
| 10 | `within_policy` | `True` | 10% is exactly at the ceiling |
| 11 | `approved` | `True` | both verdicts are true |
| 12 | `deposit_base` | `33` | `100 // 3` |
| 13 | `deposit_remainder` | `1` | `100 % 3` |
| 14 | `deposit_first` | `34` | base plus remainder |
| 15 | `deposit_second` | `33` | base |
| 16 | `deposit_third` | `33` | base |
| 17 | `deposit_check` | `True` | `34 + 33 + 33 == 100` |

The net total is mathematically 108.7065. The extra digits are how a float stores that value. Do not write `net_total == 108.7065` in a check. It returns `False`. Use a tolerance chain: `-0.000001 < net_total - 108.7065 < 0.000001` is `True`.

### B. Break-it experiments

You must run all five. Record each result in `breaks.md`.

| Break | What to do | What must happen | What it teaches |
|---|---|---|---|
| 1. Policy ceiling | Set `discount_pct = 0.15` | `within_policy` and `approved` become `False`; the net total still computes | `<=` at the boundary, and `and` joins two verdicts |
| 2. Budget | Set `budget = 100.0` | `within_budget` and `approved` become `False` | one false operand makes `and` false |
| 3. Deposit split | Set `payers = 4` | base `25`, remainder `0`, all three parts `25`, and `deposit_check` becomes `False` | `//` and `%` divide any count exactly, but the file has only three slots; the parts must be rebuilt for a new payer count |
| 4. Float equality | Type `net_total == 108.7065` | `False` | never compare money floats with `==` |
| 5. Zero trap | Set `qty_a = 0`, then type `unit_a * (qty_a or 1)` | `12.5`, not `0.0` | `or` returns an operand and hides a real zero |

After each break, put the value back. The final file must match the spec.

### C. Style and honesty

- [ ] One name per idea. No single-letter names except the loop-free constants the spec gives.
- [ ] No comment restates the code. A comment says why, or names the spec step.
- [ ] The file has no `print()`, `if`, `for`, `def`, `import`, list or dict.
- [ ] The evidence is a real copy, not a retyped approximation.
- [ ] The README contract and the file agree. If they disagree, the README is wrong or the code is wrong, never both.

### D. Definition of done for this project

- [ ] All 17 values match table A.
- [ ] All 5 breaks are recorded in `breaks.md`.
- [ ] `output.txt` holds the real session with all 17 values, prompts included.
- [ ] The atom note links this folder and pastes the same echo.
- [ ] A reader can open the folder and see what the file does, why, and how it fails.

## Files in this folder

| File | State | What it holds |
|---|---|---|
| `README.md` | this file | contract, spec, milestones, success criteria |
| `quote_checker.py` | solved | constants and the 17 named expressions, with no later-atom tools |
| `drills.md` | ready | C.1 nano-drills and their answers |
| `tickets.md` | ready | C.2 junior tickets and their answer key |
| `platform-exercises.md` | ready | C.3 real platform exercises, filtered to atoms 1.1–1.4 |
| `output.txt` | evidence | the real REPL session |
| `breaks.md` | evidence | the five breaks, their real results and their fixes |

## How to run

```bash
python3 -i quote_checker.py
```

Then type the names at the `>>>` prompt, one per line. Type `exit()` to leave.

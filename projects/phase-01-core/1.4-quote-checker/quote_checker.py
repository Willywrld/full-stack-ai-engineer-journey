# Quote Checker — starter skeleton
# Phase 1, Atom 1.4: arithmetic, comparison and logical operators only.
#
# Run:  python3 -i quote_checker.py
# Then type each required name at the >>> prompt.
# The full output contract and the expected values are in README.md.
#
# No print(). No if. No loop. No function. No import. Those arrive later.

# --- Inputs: change only these when a new quote arrives --------------------
unit_a, qty_a = 12.5, 3
unit_b, qty_b = 4.25, 8
unit_c, qty_c = 30.0, 1
tax_rate = 0.19
discount_pct = 0.10
policy_max = 0.10
budget = 150.0
deposit_whole = 100
payers = 3


# --- M1: line totals and subtotal -----------------------------------------
# Rule: price times quantity. The subtotal is the sum of the three lines.
line_a = unit_a * qty_a
line_b = unit_b * qty_b
line_c = unit_c * qty_c
subtotal = line_a + line_b + line_c


# --- M2: discount, tax and net total --------------------------------------
# Rule: discount the subtotal, then tax the discounted amount.
# TODO: build discount_amount, discounted, tax_amount and net_total.


# --- M3: verdicts ---------------------------------------------------------
# Rule: net_total <= budget; discount_pct <= policy_max; the two joined by and.
# TODO: build within_budget, within_policy and approved.


# --- M4: exact deposit split ---------------------------------------------
# Rule: whole units per payer, remainder to the first payer, then prove the sum.
# TODO: build deposit_base, deposit_remainder, deposit_first,
#       deposit_second, deposit_third and deposit_check.

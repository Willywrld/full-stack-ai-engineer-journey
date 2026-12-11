# Quote Checker — reference solution
# Phase 1, Atom 1.4: arithmetic, comparison and logical operators only.
#
# Run:  python3 -i quote_checker.py
# Then type each required name at the >>> prompt, in the order in README.md.
# Expected echo: see README.md table A. Real output: see output.txt.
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
# Price times quantity. The float stays a float on purpose: money is not
# rounded here, because round() arrives in atom 1.5.
line_a = unit_a * qty_a
line_b = unit_b * qty_b
line_c = unit_c * qty_c
subtotal = line_a + line_b + line_c


# --- M2: discount, tax and net total --------------------------------------
# Discount the subtotal first, then tax the price the customer really pays.
# Net total is a float. Never test it with ==. The tolerance chain in
# README.md is the current way to check it.
discount_amount = subtotal * discount_pct
discounted = subtotal - discount_amount
tax_amount = discounted * tax_rate
net_total = discounted + tax_amount


# --- M3: verdicts ---------------------------------------------------------
# <= keeps the policy boundary inclusive: exactly 10% is allowed.
# and returns the second operand only when the first is truthy. Both
# operands here are real bools, so approved is a real bool too.
within_budget = net_total <= budget
within_policy = discount_pct <= policy_max
approved = within_budget and within_policy


# --- M4: exact deposit split ---------------------------------------------
# Whole units per payer. The remainder is smaller than payers, so one payer
# takes it and the parts still add up. deposit_check proves the split.
deposit_base = deposit_whole // payers
deposit_remainder = deposit_whole % payers
deposit_first = deposit_base + deposit_remainder
deposit_second = deposit_base
deposit_third = deposit_base
deposit_check = deposit_first + deposit_second + deposit_third == deposit_whole

# Git Bisect Investigation Log

## Objective
Identify the commit that introduced an incorrect price calculation.

## Known Commits
- Good commit: 1be97f3
- Bad commit: a8a8f47

## Test
python -c "from pricing import calculate_final_price; assert calculate_final_price(100, 10) == 90.0"

## Result
First bad commit: 22e6c70

Commit message:
bug: apply discount in wrong direction

## Root Cause
The discount calculation used addition instead of subtraction.

## Fix
Fix commit: 915e1de

## Cherry-pick
Target branch: release/weekly-pricing
Cherry-picked commit: 0ef6d81

## Verification
Pricing calculation fixed

The pricing calculation now returns 90.0 for a price of 100 with a 10% discount.
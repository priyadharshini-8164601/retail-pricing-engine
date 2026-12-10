# Merge Conflict Resolution – Retail Pricing Engine

## Branches Involved
- feature/festive-discount
- feature/loyalty-pricing
- integration/resolve-pr-conflicts

## Conflicting Files
1. README.md
2. pricing.py
3. tests/test_pricing.py

## Conflict Resolution

### README.md
Combined festive and loyalty pricing descriptions.

### pricing.py
Preserved both festive and loyalty discount functions.
Added input validation for negative prices and membership years.
Reused the standard pricing calculation function.

### tests/test_pricing.py
Combined all festive and loyalty test cases.
Added negative price and negative membership validation tests.

## Verification
- All 10 unit tests passed.
- git diff --check passed.
- All conflicts resolved successfully.

## Merge Commit
b2fef0d

## Result
Both pricing features were integrated successfully into the temporary integration branch.
The main branch was not modified.
# Code Review – Retail Pricing Engine

## Pull Request
Add loyalty-based pricing calculation

## Review Type
Simulated peer code review

## Review Checklist

### 1. Correctness – Needs Changes
- Negative product prices are not validated in calculate_loyalty_price().
- Invalid prices can produce incorrect results.
- Recommendation: Add price validation.

### 2. Tests – Incomplete
- Tests cover 5-year and below-5-year membership discounts.
- Negative price validation is not tested.
- Recommendation: Add a negative-price test case.

### 3. Security – Passed
- No unsafe operations or exposed credentials observed.

### 4. Readability – Passed
- Function names and variable names are understandable.
- Code structure is simple and readable.

## Final Review Decision
Changes Requested

## Reviewer Comments
Please add validation for negative product prices and include a corresponding unit test before merging.
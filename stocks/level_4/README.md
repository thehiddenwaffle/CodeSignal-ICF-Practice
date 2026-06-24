# Stocks — Level 4

## Scenario

Associate accounts with mutual funds.

## Methods

- `add_mutual_fund(timestamp, account_id, fund_name, included_stocks: list[int]) -> list[int] | None`
  - The first call for a given `fund_name` defines its `included_stocks`
    permanently; later calls for the same `fund_name` (by any account)
    ignore the `included_stocks` argument and just join that account to
    the existing fund.
  - Joins `account_id` to `fund_name` and returns the sorted list of
    `stock_id`s the account currently holds (qty > 0) that belong to the
    fund.
  - Returns `None` if `account_id` doesn't exist.
- `check_mutual_fund(timestamp, account_id, fund_name) -> int | None`
  - Returns the account's current investment (sum of cost basis) in
    still-held shares whose `stock_id` belongs to the fund.
  - Returns `None` if `account_id` hasn't joined `fund_name` (or either
    doesn't exist).

## Notes

Once joined, every subsequent `buy` and accepted `transfer` for a stock in
the fund's list is automatically reflected in `check_mutual_fund`, since
investment is computed live from the account's holdings rather than
tracked separately.

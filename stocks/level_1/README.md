# Stocks — Level 1

## Scenario

Implement a simplified stock trading account system.

## Methods

- `create_account(timestamp, account_id) -> bool`
  - Creates a new account. Returns `False` if `account_id` already exists.
- `buy(timestamp, account_id, stock_id, qty, cost) -> bool`
  - Buys `qty` shares of `stock_id` at `cost` per share for `account_id`.
    Returns `False` if the account doesn't exist.
- `sell(timestamp, account_id, stock_id, qty, cost) -> bool`
  - Sells `qty` shares of `stock_id` at `cost` per share for `account_id`.
    Returns `False` if the account doesn't exist or doesn't hold at least
    `qty` shares of `stock_id`.

`qty` and `cost` are always valid (positive `qty`, non-negative `cost`) —
no need to guard against those.

## Notes

Holdings track a running cost basis per stock so later levels (mutual
funds) can report investment value without recomputing history.

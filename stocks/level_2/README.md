# Stocks — Level 2

## Scenario

Rank accounts by trading activity.

## Methods

- `activity_leaders(n) -> list[str]`
  - Returns the top `n` account ids ranked by churn — the cumulative
    `qty * cost` traded by that account across `buy`, `sell`, and accepted
    transfers (introduced in level 3).
  - Ties in churn are broken by ascending total quantity traded; further
    ties are broken by ascending `account_id`.
  - `n` is always a positive integer. If `n` exceeds the number of
    accounts, all accounts are returned, sorted.

## Notes

Builds on level 1's `buy`/`sell`, which already accumulate `churn` and
`total_qty_traded` on each `Account`.

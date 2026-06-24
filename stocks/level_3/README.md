# Stocks — Level 3

## Scenario

Support direct user-to-user stock transfers.

## Methods

- `start_transfer(timestamp, src_account_id, dst_account_id, stock_id, qty, cost) -> str | None`
  - Deducts `qty` of `stock_id` from `src_account_id`'s holdings immediately
    (held by the system in escrow) and creates a pending transfer. Returns
    the new `transfer_id`.
  - Returns `None` if `src_account_id == dst_account_id`, either account
    doesn't exist, or `src_account_id` doesn't hold at least `qty` shares.
  - Does **not** affect churn for either account yet.
- `accept_transfer(timestamp, transfer_id) -> str`
  - If accepted within 604800 seconds (1 week) of `start_transfer`: credits
    `qty` of `stock_id` to `dst_account_id`'s holdings (at `cost`), adds
    `qty * cost` to **both** accounts' churn and total quantity traded, and
    returns `f"Transfer {transfer_id} Successful"`.
  - If called after the 1-week window: releases the escrowed `qty` back to
    `src_account_id` (restoring its original cost basis) and returns
    `"Transfer Failed"`.
  - If `transfer_id` is unknown, or already accepted/expired, returns
    `"Transfer Failed"` with no state change.

## Notes

`cost` is supplied by `start_transfer` (rather than derived from the
source's cost basis) so churn can be credited without ambiguity once the
transfer is accepted.

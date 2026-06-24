# File Hosting — Level 4

## Scenario

Support rolling back the entire file store to an earlier point in time.

## Methods

- `rollback(timestamp) -> bool`
  - Restores the file store (and therefore its capacity usage) to exactly
    how it looked at `timestamp`, undoing any `upload_file`/`copy_file`
    calls that happened after it. Always returns `True`.
  - Rollback is not destructive to history: rolling back to an earlier
    point and then rolling back again to a later point restores whatever
    state existed at that later point.
  - Every file's `ttl`-based expiry continues to work correctly for calls
    made after a rollback, with no separate recalculation needed.

## Notes

This works because TTL is stored as an absolute expiry
(`upload_timestamp + ttl`) rather than a countdown, so replaying history up
to a given point naturally reproduces the right expiry for every
surviving file.

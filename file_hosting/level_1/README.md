# File Hosting — Level 1

## Scenario

Implement a simplified file hosting service with a fixed total storage
capacity of 24000 bytes.

## Methods

- `upload_file(timestamp, file_name, file_size) -> bool`
  - Stores a new file. Returns `False` if `file_name` already exists, or if
    `file_size` would exceed the remaining capacity. Returns `True`
    otherwise.
- `get_file(timestamp, file_name) -> int | None`
  - Returns the file's size, or `None` if it doesn't exist.
- `copy_file(timestamp, source, dest) -> bool`
  - Copies `source`'s bytes to `dest`, overwriting `dest` if it already
    exists. Returns `False` if `source` doesn't exist, or if there isn't
    enough remaining capacity for the copy. When `dest` already exists,
    the capacity check nets out the bytes `dest` would free:
    `needed = max(0, source_size - existing_dest_size)`.

`file_size` is always a valid positive integer — no need to guard against
it.

## Notes

Total storage capacity is a fixed constant of the system
(`STORAGE_CAPACITY_BYTES`), not configurable per instance.

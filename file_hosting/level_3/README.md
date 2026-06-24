# File Hosting — Level 3

## Scenario

Files can now have a limited lifetime.

## Methods

- `upload_file(timestamp, file_name, file_size, ttl=None) -> bool`
  - Extends level 1's `upload_file` with an optional `ttl`: the number of
    seconds the file stays available starting at `timestamp`. `ttl=None`
    means the file never expires (same as level 1's behavior). A file is
    expired once `current_timestamp - upload_timestamp >= ttl`.
- `get_file`, `copy_file`, `search_files`
  - Unchanged signatures, but now treat an expired file as if it doesn't
    exist: `get_file` returns `None`, `copy_file` rejects an expired
    `source`, and `search_files` excludes expired files from its results.
    An expired file's bytes count as free capacity again.

## Notes

`copy_file` does not carry a `ttl` forward onto `dest` — a copy is always
created with `ttl=None` (infinite), regardless of the source's `ttl`.

# File Hosting — Level 2

## Scenario

Search stored files by name prefix.

## Methods

- `search_files(timestamp, prefix) -> list[str]`
  - Returns the top 10 file names starting with `prefix`, ordered by size
    descending; ties are broken by file name ascending.

## Notes

Builds on level 1's `upload_file`/`copy_file`, which already maintain the
file table this searches over.

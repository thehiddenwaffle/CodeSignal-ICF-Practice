STORAGE_CAPACITY_BYTES = 24000


class Solution:
    def __init__(self):
        self.files: dict[str, tuple[int, int, int | None]] = {}
        self._events: list[tuple[str, int, tuple]] = []

    def _is_expired(self, entry: tuple[int, int, int | None], timestamp: int) -> bool:
        _, upload_timestamp, ttl = entry
        if ttl is None:
            return False
        return timestamp - upload_timestamp >= ttl

    def _live_files(self, timestamp: int) -> dict[str, tuple[int, int, int | None]]:
        return {
            name: entry
            for name, entry in self.files.items()
            if not self._is_expired(entry, timestamp)
        }

    def _upload(
        self, timestamp: int, file_name: str, file_size: int, ttl: int | None, record: bool
    ) -> bool:
        live = self._live_files(timestamp)
        if file_name in live:
            return False
        usage = sum(entry[0] for entry in live.values())
        if usage + file_size > STORAGE_CAPACITY_BYTES:
            return False
        self.files[file_name] = (file_size, timestamp, ttl)
        if record:
            self._events.append(("upload", timestamp, (file_name, file_size, ttl)))
        return True

    def _copy(self, timestamp: int, source: str, dest: str, record: bool) -> bool:
        live = self._live_files(timestamp)
        if source not in live:
            return False
        source_size = live[source][0]
        existing_dest_size = live[dest][0] if dest in live else 0
        usage_without_dest = sum(entry[0] for entry in live.values()) - existing_dest_size
        if usage_without_dest + source_size > STORAGE_CAPACITY_BYTES:
            return False
        self.files[dest] = (source_size, timestamp, None)
        if record:
            self._events.append(("copy", timestamp, (source, dest)))
        return True

    def upload_file(
        self, timestamp: int, file_name: str, file_size: int, ttl: int | None = None
    ) -> bool:
        return self._upload(timestamp, file_name, file_size, ttl, record=True)

    def get_file(self, timestamp: int, file_name: str) -> int | None:
        live = self._live_files(timestamp)
        entry = live.get(file_name)
        return entry[0] if entry else None

    def copy_file(self, timestamp: int, source: str, dest: str) -> bool:
        return self._copy(timestamp, source, dest, record=True)

    def search_files(self, timestamp: int, prefix: str) -> list[str]:
        live = self._live_files(timestamp)
        matches = [name for name in live if name.startswith(prefix)]
        matches.sort(key=lambda name: (-live[name][0], name))
        return matches[:10]

    def rollback(self, timestamp: int) -> bool:
        self.files = {}
        for kind, event_timestamp, args in sorted(self._events, key=lambda e: e[1]):
            if event_timestamp > timestamp:
                continue
            if kind == "upload":
                file_name, file_size, ttl = args
                self._upload(event_timestamp, file_name, file_size, ttl, record=False)
            else:
                source, dest = args
                self._copy(event_timestamp, source, dest, record=False)
        return True

import asyncio
import time
from typing import Any


class InMemoryRepo:
    def __init__(self):
        self.storage = {}
        self.last_saved_at = None

    async def save(self, key: int, value: Any) -> None:
        await asyncio.sleep(0.05)
        self.storage[key] = value
        self.last_saved_at = time.time()

    def get(self, key: int, default=None):
        return self.storage.get(key, default)

    def all(self) -> dict[int, Any]:
        return self.storage

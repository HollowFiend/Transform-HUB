"""
Connector base contracts.

Purpose:
- Define a small, consistent interface:
  - extract(stream, limit, entity) -> iterable[dict]
  - load(stream, rows) -> int
"""
from typing import Iterable, Any

class BaseConnector:
    def extract(self, stream: str, limit: int = 10, entity: int | None = None) -> Iterable[dict]:
        raise NotImplementedError

    def load(self, stream: str, rows: list[Any]) -> int:
        raise NotImplementedError

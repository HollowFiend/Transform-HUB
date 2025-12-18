"""
GoodX CloudPrac-style connector (/api/*).

Purpose:
- Read from the startaprac.cloudprac.web.za style endpoints you are already using.
- Cookie-based authentication.
- Provides streams like: patients, debtors, workflow_events, etc.
"""
from transform_hub.connectors.base import BaseConnector

class GoodXCloudPracConnector(BaseConnector):
    def __init__(self, base_url: str, cookie: str):
        self.base_url = base_url.rstrip("/")
        self.cookie = cookie

    def extract(self, stream: str, limit: int = 10, entity: int | None = None):
        # TODO: Implement HTTP GET calls using httpx.
        # NOTE: entity filtering may be via session context, not query param (GoodX behavior).
        yield from []

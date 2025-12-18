"""
Supabase connector (target).

Purpose:
- Load canonical/target rows into Supabase tables using REST or direct PostgREST.
- Standard behavior: upsert on conflict keys.
"""
from transform_hub.connectors.base import BaseConnector

class SupabaseConnector(BaseConnector):
    def __init__(self, url: str, service_role_key: str):
        self.url = url.rstrip("/")
        self.key = service_role_key

    def load(self, stream: str, rows):
        # TODO: Implement upsert using Supabase REST/PostgREST.
        return 0

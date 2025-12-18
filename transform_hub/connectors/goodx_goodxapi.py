"""
GoodX "goodxapi/*" connector (PDF-described interface).

Purpose:
- Integrate with GoodX endpoints like /goodxapi/searchDebtorApi, /goodxapi/createInvoiceApi, etc.
- Uses api_key / entitynr patterns and consistent {result,msg,data} responses.
"""
from transform_hub.connectors.base import BaseConnector

class GoodXGoodxApiConnector(BaseConnector):
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def extract(self, stream: str, limit: int = 10, entity: int | None = None):
        # TODO: Implement when needed, mapped by stream name to endpoint + params.
        yield from []

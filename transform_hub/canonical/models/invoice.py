"""
CanonicalInvoice model.

Purpose:
- Stable representation of invoices across systems.
- Later: line items, tax rules, medical aid splits, etc.
"""
from pydantic import BaseModel

class CanonicalInvoice(BaseModel):
    external_id: str
    source_system: str

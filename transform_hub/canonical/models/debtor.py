"""
CanonicalDebtor model.

Purpose:
- Stable representation of a debtor/account across systems.
- Later: support medical aid / billing-specific canonical fields.
"""
from pydantic import BaseModel

class CanonicalDebtor(BaseModel):
    external_id: str
    source_system: str

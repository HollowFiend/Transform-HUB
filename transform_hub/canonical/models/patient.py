"""
CanonicalPatient model.

Purpose:
- Stable representation of a patient regardless of source system.
- Prevent downstream targets from depending on source-specific quirks.
"""
from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class CanonicalPatient(BaseModel):
    external_id: str = Field(..., description="Source system unique identifier")
    source_system: str = Field(..., description="e.g. GOODX_CLOUDPRAC, ZOHO, SAP")
    entity_uid: Optional[int] = None

    first_name: Optional[str] = None
    last_name: Optional[str] = None
    id_number: Optional[str] = None
    date_of_birth: Optional[date] = None

    phone: Optional[str] = None
    email: Optional[str] = None

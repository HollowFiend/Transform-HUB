"""
Transform: GoodX Patient -> CanonicalPatient

Purpose:
- Convert the GoodX patient payload into CanonicalPatient.
- Keep GoodX quirks isolated here (field names, missing fields, normalization rules).
"""
from transform_hub.transforms.base import BaseTransform
from transform_hub.canonical.models.patient import CanonicalPatient

class GoodXPatientToCanonical(BaseTransform):
    def transform(self, row: dict) -> CanonicalPatient:
        return CanonicalPatient(
            external_id=str(row.get("uid")),
            source_system="GOODX_CLOUDPRAC",
            entity_uid=row.get("entity_uid"),
            first_name=row.get("name"),
            last_name=row.get("surname"),
        )

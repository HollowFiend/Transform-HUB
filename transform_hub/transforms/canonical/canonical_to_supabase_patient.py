"""
Transform: CanonicalPatient -> Supabase patient row

Purpose:
- Convert CanonicalPatient into the exact dict/shape you store in Supabase.
- Keep Supabase schema decisions isolated here.
"""
from transform_hub.transforms.base import BaseTransform
from transform_hub.canonical.models.patient import CanonicalPatient

class CanonicalToSupabasePatient(BaseTransform):
    def transform(self, p: CanonicalPatient) -> dict:
        return {
            "external_id": p.external_id,
            "source_system": p.source_system,
            "entity_uid": p.entity_uid,
            "first_name": p.first_name,
            "last_name": p.last_name,
            "email": p.email,
            "phone": p.phone,
        }

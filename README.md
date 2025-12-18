# Transform-HUB

A modular integration/transform hub that:
- Extracts data from source systems (GoodX, Zoho, SAP, etc.)
- Normalizes into Canonical models
- Transforms Canonical into target system shapes
- Loads into targets (e.g., Supabase)

## Goals
- Clean, human-readable structure
- Easy to add new systems and mappings
- Clear CLI to list/graph/run pipelines

## Next steps
1. Add CLI entrypoint (transform-hub)
2. Implement first pipeline: GoodX CloudPrac Patients -> CanonicalPatient -> Supabase patients upsert

"""
Registry for connectors, transforms, and pipelines.

Purpose:
- Provide a single place to register:
  - connectors (extract/load)
  - transforms (source->canonical, canonical->target)
  - pipelines (source stream + transform chain + target sink)
- Keep the system modular and easy to extend.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class PipelineDef:
    source: str
    to_canonical: str
    from_canonical: str
    target: str

class Registry:
    def __init__(self):
        self._connectors = {}
        self._transforms = {}
        self._pipelines = {}

    def register_connector(self, name: str, connector: object) -> None:
        self._connectors[name] = connector

    def register_transform(self, name: str, transform: object) -> None:
        self._transforms[name] = transform

    def register_pipeline(self, name: str, pipeline: PipelineDef) -> None:
        self._pipelines[name] = pipeline

    def list_connectors(self):
        return sorted(self._connectors.keys())

    def list_transforms(self):
        return sorted(self._transforms.keys())

    def list_pipelines(self):
        return sorted(self._pipelines.keys())

    def get_connector(self, name: str):
        return self._connectors[name]

    def get_transform(self, name: str):
        return self._transforms[name]

    def find_pipeline(self, source: str, target: str) -> PipelineDef:
        for p in self._pipelines.values():
            if p.source == source and p.target == target:
                return p
        raise KeyError(f"No pipeline found for {source} -> {target}")

REGISTRY = Registry()

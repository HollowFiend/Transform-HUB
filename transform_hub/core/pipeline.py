"""
Pipeline execution.

Purpose:
- Orchestrate: extract -> transform_to_canonical -> transform_from_canonical -> load
- Handle consistent logging, counts, and errors.
- Keep business logic out of connectors/transforms.
"""
import logging
from transform_hub.core.errors import PipelineNotFound

log = logging.getLogger("transform_hub.pipeline")

def run_pipeline(registry, source: str, target: str, limit: int = 10, entity: int | None = None):
    try:
        pipe = registry.find_pipeline(source=source, target=target)
    except KeyError as e:
        raise PipelineNotFound(str(e))

    log.info("pipeline.start source=%s target=%s limit=%s entity=%s", source, target, limit, entity)

    src_connector_name, src_stream = source.split(".", 1)
    tgt_connector_name, tgt_stream = target.split(".", 1)

    src = registry.get_connector(src_connector_name)
    to_can = registry.get_transform(pipe.to_canonical)
    from_can = registry.get_transform(pipe.from_canonical)
    tgt = registry.get_connector(tgt_connector_name)

    extracted = list(src.extract(stream=src_stream, limit=limit, entity=entity))
    canonical = [to_can.transform(r) for r in extracted]
    mapped = [from_can.transform(c) for c in canonical]
    loaded_count = tgt.load(stream=tgt_stream, rows=mapped)

    log.info("pipeline.done extracted=%s canonical=%s loaded=%s", len(extracted), len(canonical), loaded_count)

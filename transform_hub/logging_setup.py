"""
Logging configuration.

Purpose:
- Ensure consistent logs across CLI, connectors, transforms, and pipeline runs.
- Keep console output clean and structured (easy to read during demos/debugging).
"""
import logging
from transform_hub.config import Settings

def setup_logging():
    s = Settings()
    logging.basicConfig(
        level=getattr(logging, s.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

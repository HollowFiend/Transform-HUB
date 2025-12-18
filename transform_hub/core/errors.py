"""
Core error types.

Purpose:
- Provide domain-specific exceptions for clearer debugging and control flow.
"""
class TransformHubError(Exception):
    """Base exception for Transform-HUB."""

class PipelineNotFound(TransformHubError):
    """Raised when a source->target pipeline is not registered."""

class ConnectorError(TransformHubError):
    """Raised for connector-level failures (HTTP errors, auth, etc.)."""

class TransformError(TransformHubError):
    """Raised for transform/validation failures."""

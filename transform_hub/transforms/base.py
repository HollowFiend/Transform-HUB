"""
Transform base contract.

Purpose:
- Provide a small interface:
  - transform(input) -> output
- Keep transforms easy to unit test.
"""
class BaseTransform:
    def transform(self, obj):
        raise NotImplementedError

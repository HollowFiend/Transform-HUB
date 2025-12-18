"""
Configuration / settings.

Purpose:
- Centralize environment-variable loading.
- Keep all connector configuration in one predictable place.
- Make runtime behavior explicit (e.g., log level, write toggles).
"""
from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    log_level: str = os.getenv("TRANSFORM_HUB_LOG_LEVEL", "INFO")

    # GoodX CloudPrac-style API
    goodx_base_url: str = os.getenv("GOODX_BASE_URL", "")
    goodx_cookie: str = os.getenv("GOODX_COOKIE", "")

    # GoodX goodxapi/* interface
    goodxapi_base_url: str = os.getenv("GOODXAPI_BASE_URL", "")
    goodxapi_api_key: str = os.getenv("GOODXAPI_API_KEY", "")

    # Supabase
    supabase_url: str = os.getenv("SUPABASE_URL", "")
    supabase_service_role_key: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")

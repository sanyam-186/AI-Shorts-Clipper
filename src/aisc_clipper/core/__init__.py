"""Core configuration and constants for AI Stream Clipper.

Responsibilities:
- Environment loading via Pydantic BaseSettings
- Hardware limits awareness (VRAM, CPU cores, RAM)
- NO database schemas, AI integrations, or processing logic
"""
from .config import get_settings
from .hardware import get_hardware_limits

__all__ = ["get_settings", "get_hardware_limits"]
"""Hardware detection and limits awareness for AI Stream Clipper."""

from .config import HardwareLimits


def get_hardware_limits() -> HardwareLimits:
    """Get the current hardware limits configuration.

    Returns:
        HardwareLimits instance with VRAM, system RAM, and CPU core counts.
    """
    from ..core.config import get_settings
    settings = get_settings()
    return settings.hardware
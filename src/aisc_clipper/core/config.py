"""Configuration and settings for AI Stream Clipper using Pydantic.

Responsibilities:
- Load environment variables from .env
- Provide typed settings object
- NO database schemas, no AI integrations, no processing logic

Key exposures:
- get_settings() — Pydantic BaseSettings instance
- settings — global config object
- get_hardware_limits() — VRAM/RAM/CPU awareness
"""
from pydantic import Field, BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class HardwareLimits(BaseModel):
    """Hardware constraints for pipeline operations.

    Used by pipeline and other modules to make resource-aware decisions.
    """
    vram_gb: float = Field(default=6.0, description="NVIDIA GPU VRAM in GB")
    system_ram_gb: float = Field(default=16.0, description="System RAM in GB")
    cpu_cores: int = Field(default=8, description="Available CPU cores for parallel work")

    def check_vram_available(self, requested_gb: float, label: str) -> bool:
        """Check if requested VRAM is within limits."""
        if requested_gb > self.vram_gb:
            raise ValueError(
                f"{label} requires {requested_gb:.1f} GB VRAM but only {self.vram_gb:.1f} GB available"
            )
        return True


class Settings(BaseSettings):
    """Application settings loaded from environment variables.

    Responsibilities:
    - Load from .env file
    - Never expose API keys in code
    - Hardware overrides are allowed but auto-detected
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # LLM Configuration (populate via .env; never hardcode)
    anthropic_api_key: str = Field(default="", description="Anthropic API key")
    openai_api_key: str = Field(default="", description="OpenAI API key alternative")

    # Hardware overrides (auto-detected; override only if needed)
    whisper_vram_gb: float = Field(default=6.0, description="VRAM allocated for Whisper CUDA")
    system_ram_gb: float = Field(default=16.0, description="System RAM in GB")
    default_highlight_threshold: float = Field(
        default=0.7, ge=0.0, le=1.0,
        description="LLM highlight scoring threshold (0.0=lenient, 1.0=strict)"
    )

    # Audio extraction
    audio_sample_rate: int = Field(
        default=16000, ge=8000, le=48000,
        description="Audio sample rate for extraction and transcription"
    )

    # Pipeline settings
    chapter_mode: str = Field(
        default="transcript",
        description="Chapter segmentation mode: transcript, scene, hybrid"
    )

    @property
    def hardware(self) -> HardwareLimits:
        """Get hardware limits as a typed object."""
        return HardwareLimits(
            vram_gb=self.whisper_vram_gb,
            system_ram_gb=self.system_ram_gb,
        )


# Global settings instance (lazy initialization)
_settings: Settings | None = None


def get_settings() -> Settings:
    """Get the global settings instance, initializing once."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def get_hardware_limits() -> HardwareLimits:
    """Convenience function to get hardware limits."""
    return get_settings().hardware
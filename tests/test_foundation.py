"""Foundation smoke tests for AI Stream Clipper."""

from aisc_clipper import __version__
from aisc_clipper.core.config import get_settings, get_hardware_limits
from aisc_clipper.models.video_spec import VideoSpec, ClipMetadata, TranscriptSegment, HighlightScore


def test_version():
    """Verify package version is defined."""
    assert __version__ == "0.1.0"


def test_settings_and_hardware():
    """Verify settings and hardware limits load correctly."""
    settings = get_settings()
    assert settings is not None

    hw = get_hardware_limits()
    assert hw.vram_gb == 6.0
    assert hw.system_ram_gb == 16.0
    assert hw.cpu_cores == 8


def test_video_spec_model():
    """Verify VideoSpec validation and properties."""
    spec = VideoSpec(
        path="test_stream.mp4",
        width=1920,
        height=1080,
        fps=60.0,
        duration=3600.0,
        format="mp4",
        has_audio=True,
    )
    assert spec.width == 1920
    assert spec.height == 1080
    assert not spec.is_vertical


def test_clip_metadata_model():
    """Verify ClipMetadata validation and duration calculation."""
    clip = ClipMetadata(
        clip_id=1,
        source_video_path="test_stream.mp4",
        clip_start=10.0,
        clip_end=40.0,
        title="Test Highlight",
        highlight_score=0.85,
    )
    assert clip.duration == 30.0
    assert clip.highlight_score == 0.85

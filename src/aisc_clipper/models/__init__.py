"""Pydantic data models and data contracts for AI Stream Clipper."""
from .video_spec import VideoSpec, ClipMetadata, TranscriptSegment, HighlightScore

__all__ = ["VideoSpec", "ClipMetadata", "TranscriptSegment", "HighlightScore"]
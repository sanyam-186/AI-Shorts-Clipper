"""Video specification and data contracts shared across modules."""

from pydantic import BaseModel, Field, validator
from typing import List, Optional


class VideoSpec(BaseModel):
    """Describes a video file's essential properties.

    Used by pipeline and other modules to identify format and dimensions.
    """
    path: str = Field(..., description="Absolute or resolved path to the video file")
    width: int = Field(..., description="Video width in pixels")
    height: int = Field(..., description="Video height in pixels")
    fps: float = Field(..., description="Frames per second")
    duration: float = Field(..., description="Duration in seconds")
    format: str = Field(..., description="Container format (mp4, mkv, mov, etc.)")
    has_audio: bool = Field(default=True, description="Whether the video has an audio track")

    @property
    def is_vertical(self) -> bool:
        """Check if video is in vertical orientation (height > width)."""
        return self.height > self.width


class ClipMetadata(BaseModel):
    """Metadata for a clipped segment produced by the pipeline."""

    clip_id: int = Field(default=..., description="Unique database ID")
    source_video_path: str = Field(..., description="Path to the original video")
    clip_start: float = Field(..., description="Start timestamp in seconds")
    clip_end: float = Field(..., description="End timestamp in seconds")
    title: str = Field(default="", description="Generated title for the clip")
    description: str = Field(default="", description="Generated description")
    highlight_score: float = Field(
        default=0.0, ge=0.0, le=1.0,
        description="LLM-computed highlight quality score (0.0-1.0)"
    )
    created_at: float = Field(
        default_factory=lambda: __import__("time").time(),
        description="Unix timestamp when clip was created"
    )

    @property
    def duration(self) -> float:
        """Clip duration in seconds."""
        return self.clip_end - self.clip_start


class TranscriptSegment(BaseModel):
    """A segment from transcription with timing data contract."""

    id: int = Field(default=..., description="Database-unique segment ID")
    text: str = Field(..., description="The transcribed text")
    start: float = Field(..., description="Start time in seconds")
    end: float = Field(..., description="End time in seconds")
    language: str = Field(default="en", description="Detected language code")
    confidence: float = Field(
        default=1.0, ge=0.0, le=1.0,
        description="Transcription confidence"
    )


class HighlightScore(BaseModel):
    """LLM-scored highlight candidate with rationale data contract."""

    clip_id: int = Field(..., description="Reference to clip metadata")
    score: float = Field(..., ge=0.0, le=1.0, description="Highlight quality score (0.0-1.0)")
    rationale: str = Field(..., description="LLM's reasoning")
    timestamp_start: float = Field(..., description="Video timestamp where highlight occurs")
    timestamp_end: float = Field(..., description="Video timestamp where highlight ends")
    highlight_type: str = Field(default="", description="Category: funny, mechanical, etc.")
    ad_friendly: bool = Field(default=True, description="Whether content is ad-friendly")

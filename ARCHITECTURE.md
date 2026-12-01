# AI Stream Clipper — Architecture Documentation

## Overview

This project uses a **modular monolith** architecture. All code lives in a single Python package
(`src/aisc_clipper/`) with well-defined module boundaries. The pipeline is **audio-first**:
audio extraction and transcription happen before expensive visual analysis.

## Audio-First Pipeline

The data flow follows these stages in order:

1. **Source validation and media ingestion** — Validate URL/file; probe container metadata
2. **Media metadata probing** — FFprobe: duration, streams, codecs
3. **Audio extraction** — Extract audio track to temporary WAV; do NOT load full video into RAM
4. **GPU-accelerated transcription with word-level timestamps** — Faster-Whisper CUDA; produces
   timestamp-aligned segments
5. **Audio activity analysis** — Detect speech/non-silence boundaries; segment candidates
6. **AI-powered highlight candidate selection and ranking** — LLM scores candidates against
   highlight criteria
7. **Timestamp validation and overlapping candidate deduplication** — Prune invalid/duplicate
   time ranges
8. **Targeted visual analysis of selected candidate clips** — Only extract frames from the
   narrowed clip windows (not the full stream)
9. **Face tracking and layout selection** — MediaPipe faces/pose; decide vertical layout
10. **Automatic editing, subtitles, and vertical reframing** — FFmpeg: resize, position, burn
    subtitles
11. **FFmpeg rendering with NVIDIA NVENC where supported** — GPU-accelerated H.264/HEVC encode;
    CPU fallback with libx264
12. **Final clip export** — 1080×1920 MP4 with burned-in subtitles

## Pipeline Responsibility

The `pipeline/` module **orchestrates** all processing stages. It does not implement processing
itself — it coordinates the flow of data between supporting modules.

### Supporting components (responsibilities):

| Module | Responsibility |
|--------|---------------|
| `core/` | Configuration, environment loading, hardware limits awareness |
| `models/` | Pydantic data models, type definitions, data contracts |
| `storage/` | SQLite job state, clip metadata, timestamps, artifact references |
| `core/` (settings) | .env loading, API key management (never commit secrets) |

### What pipeline does NOT do:
- ❌ Implement transcription, analysis, or editing logic
- ⌛ Load entire videos into memory
- ❌ Define database schemas (storage uses simple JSON columns)
- ❌ Contain LLM integration details

### What pipeline DOES do:
- ✅ Sequence stages in the correct audio-first order
- ✅ Pass data (models, timestamps) between stages
- ✅ Manage `PipelineState` (progress, errors, checkpoints)
- ✅ Coordinate GPU/CPU resource usage
- ✅ Persist job state to SQLite between pipeline runs

## Hardware Constraints

- **GPU**: NVIDIA RTX 4050, 6 GB VRAM — used for Faster-Whisper CUDA acceleration
  and NVENC-accelerated encoding
- **CPU**: Intel Core i7-13650HX (14 cores: 6P + 8E) — handles analysis, encoding,
  misc compute; conservative concurrency
- **RAM**: 16 GB DDR5 — careful memory budgeting; never load full video into RAM

### Performance Requirements:

| Concern | Requirement | Rationale |
|---------|-------------|-----------|
| GPU concurrency | Start conservative (1 GPU job at a time) | RTX 4050 6GB VRAM limits parallelism |
| Memory usage | Bounded; never load entire video | 16GB system RAM + 6GB VRAM constraint |
| Video in memory | Stream/audio chunk processing | Avoid `VideoReader` loading full file |
| Reusable results | Cache intermediate (audio, transcript) | Avoid re-transcribing same segments |
| Processing time per stage | Log/record for monitoring | Debugging and optimization insights |
| External LLM API | Anthropic or OpenAI via .env | Semantic highlight detection; cannot be pure signal processing |
| GPU encoding | NVENC preferred; CPU fallback `libx264` | Maximize throughput; degrade gracefully if NVENN unavailable |

## Data Flow Diagram (Audio-First)

```text
┌─────────────────────┐
│ YouTube URL / File  │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ ingestion module    │
│ • validate URL      │
│ • probe metadata    │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ audio extraction    │
│ • extract track to  │
│   temp WAV file     │
│ • do NOT load video │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ transcription       │
│ • Faster-Whisper CUDA│
│ • word-level timestamps│
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ audio activity      │
│ • detect speech/silence│
│ • segment candidates │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ intelligence        │
│ • LLM highlight scoring│
│ • rank candidates    │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ visual (targeted)   │
│ • sample frames only│
│ • selected candidates│
│ • face tracking     │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ editing             │
│ • FFmpeg reframing  │
│ • subtitle burning  │
│ • NVENC encode      │
└───────┬─────────────┘
        │
        ▼
┌─────────────────────┐
│ output: .mp4 vertical │
│   Shorts (1080×1920) │
│   with subtitles     │
└─────────────────────┘
```

## Dependency Management

**pyproject.toml** uses minimal dependencies. New packages are added only when a module
genuinely requires them. **No Poetry** — use `pip` + `venv` directly.

### Current planned minimal dependencies (Phase 1):

| Package | Purpose |
|---------|---------|
| `pydantic>=2.7` | Data validation & settings management |
| `pytest>=7.4` | Testing framework |
| `black>=23.0` | Code formatter |
| `isort>=5.12` | Import sorting |
| `ruff>=0.1.0` | Linter & formatter |

### Dependencies deferred to later phases:

- `faster-whisper` — Phase 2 (GPU transcription)
- `yt-dlp` — Phase 2 (ingestion)
- `opencv-python` — Phase 3 (visual analysis)
- `mediapipe` — Phase 3 (face tracking)
- `anthropic` or `openai` — Phase 3 (LLM)
- `ffmpeg-python` — Phase 4 (editing)

## Design Rationale

| Concern | Decision | Rationale |
|---------|----------|-----------|
| Architecture | Modular monolith | Single-machine deployment; avoids inter-process overhead for GPU buffer sharing |
| Database | SQLite | Zero-config; fits 16GB RAM constraint; JSON columns for flexible metadata |
| Transcription | Faster-Whisper + CUDA | Best RTX 4050 performance; ~2-3x realtime on this hardware |
| Feature detection | Lightweight frame sampling (not full-stream) | Avoid O(N) visual analysis; only analyze selected candidate clips |
| Subtitles | SubRip (.srt) with word timing | Platform-compatible; enables animated effects per word |
| Vertical format | 9:16 first | Target platforms (Shorts/Reels) are vertical |
| Config | .env + Pydantic | No API keys in code; easy per-environment overrides |
| LLM integration | Provider-abstracted | Swap OpenAI↔Anthropic↔Gemini without changing pipeline code |

## Roadmap (High-Level)

| Phase | Focus |
|-------|-------|
| 1 | **Foundation** — project structure, configs, models, docs, CI basics |
| 2 | **Ingestion & Transcription** — yt-dlp probing, Faster-Whisper CUDA init, audio extract |
| 3 | **Analysis & Intelligence** — LLM highlight scoring, targeted visual sampling |
| 4 | **Editing & Output** — FFmpeg reframing, subtitle burning, NVENC encoding |
| 5 | **Pipeline & UX** — end-to-end orchestration, CLI, checkpoint/resume support |
| 6 | **Polish & Hardening** — GPU memory management, batch mode, performance benchmarks |

## API Surface (Future)

When Phase 2+ features are implemented, the public API will consist of:

```python
from aisc_clipper import PipelineRunner

runner = PipelineRunner.from_youtube_url(
    url="https://youtube.com/live/abc123",
    api_key="ANTHROPIC_KEY",
    highlight_threshold=0.7,
)

result = runner.run()  # Returns ClipMetadata with paths to generated Shorts
```
# AI Stream Clipper

Local AI-powered application that converts YouTube live streams and past live streams into fully edited YouTube Shorts and Instagram Reels.

## Audio-First Pipeline

This application converts YouTube streams into vertical Shorts/Reels using an **audio-first** processing order:

1. Source validation and media ingestion
2. Media metadata probing
3. **Audio extraction** (to temporary WAV; do not load full video into RAM)
4. **GPU-accelerated transcription** with word-level timestamps
5. **Audio activity analysis** (speech/silence detection)
6. **AI-powered highlight candidate selection and ranking**
7. Timestamp validation and overlapping candidate deduplication
8. Targeted visual analysis of selected candidate clips only
9. Face tracking and layout selection
10. Automatic editing, subtitles, and vertical reframing
11. FFmpeg rendering with NVIDIA NVENC where supported
12. Final clip export (1080×1920 MP4)

## Quick Start

```bash
# 1. Clone and set up
git clone https://github.com/your-org/ai-shorts-clipper.git
cd ai-shorts-clipper

# 2. Install dependencies (pip + venv)
python -m pip install -e ".[dev]"

# 3. Configure environment
cp .env.example .env
# Edit .env with your API keys (ANTHROPIC_API_KEY, etc.)

# 4. Run foundation smoke test
python -m pytest tests/ -v --timeout=60

# 5. Hardware verification
python -c "from aisc_clipper.core.config import get_hardware_limits; h = get_hardware_limits(); print(f'VRAM: {h.vram_gb}GB, CPU cores: {h.cpu_cores}')"
```

## Hardware Requirements

- **GPU**: NVIDIA RTX 4050 or higher (6 GB VRAM minimum; 8 GB+ recommended for transcription + encoding)
- **CPU**: Intel Core i7/i9 or AMD equivalent (12+ threads recommended; i7-13650HX target)
- **RAM**: 16 GB DDR5 minimum (32 GB recommended for batch processing)

## Project Philosophy

- **Modular monolith**: Single codebase with clear module boundaries — easier to debug and extend than microservices for a single-machine deployment
- **Audio-first pipeline**: Transcribe audio before expensive visual analysis; only sample frames from selected candidate clips
- **GPU-aware**: Designed for the target hardware (RTX 4050 6GB, i7-13650HX, 16GB RAM)
- **No secrets in code**: All API keys via .env; .env.example never committed

## Architecture

See `ARCHITECTURE.md` for detailed module boundaries, the audio-first data flow diagram, and design rationale.

## Development

This project follows a phased roadmap from foundation (Phase 1) through pipeline orchestration (Phase 5) and polishing (Phase 6).

Each phase has documented goals and completion criteria in `TASKS.md`.

## License

TBD — will add open source license (MIT or Apache-2.0 recommended).
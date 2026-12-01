# AI Stream Clipper

A local AI-powered application that converts YouTube live streams and past live streams into fully edited YouTube Shorts and Instagram Reels.

## Development

**Always use the project-local `.venv/Scripts/python.exe` for all commands.**

- Run tests: `.venv/Scripts/python.exe -m pytest`
- Format code: `.venv/Scripts/python.exe -m black .`
- Lint: `.venv/Scripts/python.exe -m ruff check .`
- Type check: `.venv/Scripts/python.exe -m mypy src/`

## Hardware Notes

- GPU: NVIDIA RTX 4050 with 6 GB VRAM — GPU-accelerated transcription (Faster-Whisper CUDA)
- CPU: Intel Core i7-13650HX
- RAM: 16 GB DDR5

## Audio-First Pipeline

The pipeline processes audio before visual analysis to optimize performance for long streams.

Key stages:
1. Source validation and media ingestion
2. Media metadata probing
3. **Audio extraction**
4. **GPU-accelerated transcription with word-level timestamps**
5. Audio activity analysis
6. AI-powered highlight candidate selection and ranking
7. Timestamp validation and overlapping candidate deduplication
8. Targeted visual analysis of selected candidate clips
9. Face tracking and layout selection
10. Automatic editing, subtitles, and vertical reframing
11. FFmpeg rendering with NVIDIA NVENC where supported
12. Final clip export

## Project Structure

```
src/aisc_clipper/     # Main Python package
  core/               # Configuration, constants, hardware limits
  models/             # Pydantic data models and data contracts
  ingestion/          # yt-dlp interface (stubbed)
  analysis/           # Lightweight visual sampling (future)
  intelligence/       # LLM integration (stubbed)
  editing/            # FFmpeg wrapper (stubbed)
  pipeline/           # Pipeline orchestration
  storage/            # SQLite job state and clip metadata
  tests/              # pytest tests
```

See `ARCHITECTURE.md` for full architectural decisions.

## Adding New Dependencies

Wait for approval before adding dependencies. Each new package must be justified by a current development phase need.

See `pyproject.toml` for current dependency list.

## Smoke Test

Run: `python -m pytest tests/ -v --timeout=60`
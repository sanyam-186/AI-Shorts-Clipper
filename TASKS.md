# AI Stream Clipper — Development Roadmap

## Phase 1: Project Foundation ✅

### Goals
- [x] Project scaffolding (CLAUDE.md, ARCHITECTURE.md, TASKS.md, README.md)
- [x] Python package structure with module boundaries (src/aisc_clipper)
- [x] Minimal dependency configuration (pyproject.toml, pip/venv, no Poetry)
- [x] Documentation and architectural decisions recorded
- [x] .gitignore and .env.example setup
- [x] Foundation smoke test passes

### Completed Tasks
- 2026-12-01: Project initialization — created all foundation files per corrected spec
- Defined audio-first pipeline architecture (visual analysis only on selected candidates)
- Established modular monolith module boundaries: core, models, ingestion, analysis, intelligence, editing, pipeline, storage
- Hardware constraints documented (RTX 4050 6GB, i7-13650HX, 16GB DDR5)
- Audio-first pipeline: audio extraction → transcription → activity analysis → LLM highlighting → targeted visual → editing → render
- Pipeline module orchestrates; does not implement processing logic
- Storage uses SQLite for job state + clip metadata; large files remain on filesystem
- Configuration via .env + Pydantic; no API keys in code
- Package initialization: __init__.py files remain minimal (no configs, schemas, or implementations)
- **Verified Python 3.11.9 execution in project-local `.venv` — all foundation smoke tests passed successfully.**

### Pending
- Proceed to Phase 2: Ingestion & Transcription

---

## Phase 2: Ingestion & Transcription

### Goals
- [ ] yt-dlp URL validation and metadata probing
- [ ] Audio extraction from video files to temporary WAV
- [ ] Faster-Whisper CUDA initialization and benchmark
- [ ] GPU-accelerated transcription with word-level timestamps
- [ ] Audio activity analysis (speech/silence detection)
- [ ] Bounded memory usage verification

### Completed Tasks
- (To be documented as work begins)

### Pending
- Proceed to Phase 3: Analysis & Intelligence

---

## Phase 3: Analysis & Intelligence

### Goals
- [ ] LLM highlight candidate selection and ranking
- [ ] Timestamp validation and overlapping candidate deduplication
- [ ] Targeted visual analysis of selected candidate clips (not full stream)
- [ ] Face tracking and layout selection (MediaPipe, only on candidate windows)
- [ ] AI-powered highlight scoring

### Completed Tasks
- (To be documented as work begins)

### Pending
- Proceed to Phase 4: Editing & Output

---

## Phase 4: Editing & Output

### Goals
- [ ] FFmpeg vertical reframing (16:9 → 9:16) with smart positioning
- [ ] Subtitle burning with word-level timing
- [ ] NVENC-accelerated encoding with CPU fallback (libx264)
- [ ] Final clip export (1080×1920 MP4)

### Completed Tasks
- (To be documented as work begins)

### Pending
- Proceed to Phase 5: Pipeline & UX

---

## Phase 5: Pipeline & UX

### Goals
- [ ] End-to-end PipelineRunner orchestration with checkpoint/resume
- [ ] CLI interface for single-command operation
- [ ] SQLite job state persistence (progress, errors, stage timing)
- [ ] Performance logging per pipeline stage

### Completed Tasks
- (To be documented as work begins)

### Pending
- Proceed to Phase 6: Polish & Hardening

---

## Phase 6: Polish & Hardening

### Goals
- [ ] GPU memory management and OOM recovery
- [ ] Batch mode for multiple streams
- [ ] Error handling and graceful degradation
- [ ] Testing suite expansion with integration tests
- [ ] Performance benchmarking against hardware limits

### Completed Tasks
- (To be documented as work begins)

---

# Legend

- ✅ = Complete
- 🔄 = In progress
- ⏳ = Pending/Scheduled

# Quick Commands

```bash
# Run tests
python -m pytest tests/ -v --timeout=60

# Format code
black .
isort .

# Lint
ruff check .

# Type check
mypy src/
```
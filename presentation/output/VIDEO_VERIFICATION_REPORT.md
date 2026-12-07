# Video verification report

Production date: 3 December 2026 (Asia/Colombo).

| Check | Clean MP4 | Subtitled MP4 |
|---|---|---|
| Duration (seconds) | 269.133333 | 269.133008 |
| Resolution width | 1920 | 1920 |
| Resolution height | 1080 | 1080 |
| Frames / second | 30.0 | 30.0 |
| Video codec | h264 | h264 |
| Audio codec | aac | aac |
| Audio sample rate | 48000 | 48000 |
| Full decode | PASS | PASS |
| Black intervals ≥ 0.12 seconds | [] | [] |
| Audio peak dBFS | -1.8 | -1.8 |
| Audio mean dBFS | -17.7 | -17.7 |
| File bytes | 14646919 | 15316726 |

## Actual checks and evidence

- Full `ffmpeg -v error -xerror -i … -f null -` decode passed for both outputs. FFprobe and signal-analysis logs are retained under `presentation/evidence/`.
- `ffmpeg blackdetect=d=0.12:pix_th=0.10` found no sustained black frames. Intentional ivory fades are not treated as defects.
- Audio uses the original PCM WAV, resampled to 48 kHz AAC, with -2 dB headroom and short endpoint fades. Narration duration and speaking speed are preserved. No music or replacement voice was added.
- Captions contain the supplied script, not raw speech-recognition spelling. Local base.en word timing plus deterministic sequence matching aligned 528/533 words directly; the remaining words use neighbouring timestamps. SRT and ASS are retained. Automated timing is approximate, not certified forced alignment.
- Representative frames from every edit segment are in `VIDEO_CONTACT_SHEET.jpg`; full-resolution opening, middle, reasoning and ending frames are also exported.
- Application screenshots, native traces and source palette data were visually inspected. Final visual review notes are recorded separately in `visual_review.md`. No claim of exhaustive human audio listening is made.

## Current Expert System verification

- Fresh suite: 278 passed in 117.17 seconds, no failures/errors/skips. Includes 34 acceptance scenarios and native production-firing tests.
- `scripts/verify_knowledge.py` passes with original source counts and cross-references. The test suite checks original evidence hashes.
- CLIPS compiled production count: 219; family implementation: 30 partial / 52 advisory-only / 158 unimplemented. No family claimed fully implemented.
- Recorded living-room reproduction: 6,531 candidates, 215,563 firings, three provisional alternatives, zero unparsed native watch records.
- Detailed witnesses: `reasoning_chain.json`; full raw trace: `native_trace.txt`; compressed full inference: `consultation_result.json.gz`.
- Contradictory essential spatial goals: all 6,531 arrangements rejected, no recommendation selected. A separate low-daylight/luxury run is retained in `luxury_result.json.gz`.

## Capture/render limitations and repairs

- Linux desktop is Wayland. Actual headless Chromium CDP frame capture was used rather than X11 desktop capture. Browser security sandbox remained enabled.
- Native browser frame events are change-driven; unchanged frames are held at their timestamp duration. MP4 export is 1920×1080 CFR30. Millisecond image-demuxer timing corrected an initial duration-quantization issue.
- Initial attempts encountered icon-label selectors, browser/server lifetime interruptions, a dropdown lookup and an overly broad graph focus. Logs and source captures remain; final chosen takes avoid those problems.
- Final graph views use native search, depth, fit and canvas-pan controls. Static dependencies do not establish runtime causality.
- Optional reference video absent; no unrelated file was assumed to be it.
- Rendering/transcription dependencies are isolated from the Expert System. The application still runs offline with no LLM/ML/API decision service.
- Passing software tests does not validate aesthetic quality or certify architectural, product, safety or regulatory suitability.

## Reproduce

```bash
.venv/bin/python presentation/prepare_evidence.py
presentation/.tools-venv/bin/python presentation/transcribe.py
.venv/bin/python presentation/align_narration.py
.venv/bin/python presentation/build_slides.py
.venv/bin/python presentation/build_video.py
.venv/bin/python presentation/verify_video.py
.venv/bin/python presentation/write_reports.py
```

Saved assets suffice for offline rendering; transcription is optional when its retained alignment already exists. `requirements-transcription.lock.txt` pins auxiliary local packages. Browser capture uses installed Chromium plus existing websockets; `run_capture.py` owns the application and browser lifetime.

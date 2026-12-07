# Colour & Place presentation

The final delivery is in `output/`: clean and subtitled 1080p MP4s, captions, storyboard, verification report, asset manifest and contact sheet.

Rebuild from the retained assets, without network access:

```bash
.venv/bin/python presentation/build_slides.py
.venv/bin/python presentation/build_video.py
.venv/bin/python presentation/verify_video.py
.venv/bin/python presentation/write_reports.py
```

The rendering script is incremental. It fingerprints each scene's source and edit instructions, then concatenates H.264 scenes and adds the supplied WAV narration. The subtitle edition uses the same edit and audio. Original recordings, raw CDP frame events, screenshots, slides, inference evidence and intermediate encodes are retained.

`capture_browser.py` provides browser-control and genuine screencast utilities. `run_capture.py` owns localhost Streamlit/Chromium lifetime; browser sandbox remains enabled. Supplemental capture scripts use actual application controls and offline graph controls. All demonstration briefs are fictional software demonstrations.

The supplied narration is copied intact into `narration/colour_place_voiceover.wav`. User-supplied wording is in `narration/supplied_script.txt`. Auxiliary speech timing used local faster-whisper/base.en in `presentation/.tools-venv`; its lockfile is separate from application dependencies. It is not part of the Expert System and makes no design decisions. The recording was not uploaded. Existing retained transcript/alignment files make transcription unnecessary for re-rendering.

No original evidence, application code or CLIPS rule was changed. Software tests do not establish aesthetic quality or professional suitability. See the verification report for actual checks, repairs and timing limitations.

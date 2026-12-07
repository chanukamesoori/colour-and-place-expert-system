# GitHub upload preparation — 2026-12-07

- Read parent repository instructions, project specification, lecturer requirements,
  conflict resolution, fact contract, conflict policies and existing progress log.
- `git -C .. status --short`: existing repository has two commits, modified parent
  PROGRESS.md and untracked lecturer PDF and presentation directory.
- `git remote -v`: no remote configured. `command -v gh`: GitHub CLI unavailable.
- Added presentation/.gitignore for the local tooling virtual environment,
  downloaded model/intermediate work, raw recordings, generated native trace and
  local assistant configuration. Files are retained on disk.
- `find` identified evidence/native_trace.txt as 117,153,583 bytes and a downloaded
  model blob as 145,216,508 bytes. Both are covered by the new exclusions.
- No application code, CLIPS rules, source evidence or existing commits changed.
- Upload is pending GitHub sign-in and repository creation through VS Code.
  Open the parent InteriorColour_Codex folder to publish the complete application.
- Raw recordings and local model/intermediate assets will not accompany the
  upload; the presentation README's full media rebuild needs those retained files.

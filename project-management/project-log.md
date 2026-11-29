# Project Log

## 28 November 2026 — Stage 3 repository finalization

- Repository: `https://github.com/nsdmlk/bit-ai-and-cs`
- Work performed: automated Stage 3 audit, broken robotics-image cleanup, source-navigation correction, Stage 3 README/report mapping updates, and final package preparation.
- Significant AI assistance: GitHub Copilot assisted with repository auditing and documentation edits. AI assistance was used to identify broken references, stale Stage 1/2 status text, and missing package elements; technical claims and package status remain subject to human verification.
- Human team verification: pending where no member-specific sign-off is available in the repository.
- Evidence: final commit identifier and package inventory are recorded in `Submission_Report.md`.

## 28 November 2026 — final package restructuring

- Work performed: replaced the slide-deck PDF that had been submitted as the content PDF with a PDF rendered from the Markdown (`tools/render_final_pdf.py`); removed duplicate and Stage 1/2 files from the main structure (moved to `docs/history/`); removed draft and peer-review-pending status text from the learning content; rewrote the README, resource map and references list; rewrote Test Bank distractors and added 24 open-ended questions with model answers; rebuilt the submission report with GitHub history and teacher-feedback screenshots (`report-evidence/`).
- Significant AI assistance: Claude (Anthropic) performed the restructuring and text edits listed above and the automated link/anchor validation. It did not review technical correctness beyond the consistency checks recorded in `Submission_Report.md`.
- Human verification: not recorded here. See the verification section of `Submission_Report.md`.
- Extraction test (28 November 2026): the final ZIP was unpacked into an empty folder outside the working copy; `python3 tools/validate_sources.py` reported 0 errors there and `python3 tools/render_final_pdf.py` rebuilt a PDF of the same page count from the extracted files.

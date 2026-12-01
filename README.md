# Hardware, Networks & Behaviorist AI

**Team:** team · **Institution:** Beijing Institute of Technology (BIT)
**Selected module:** Hardware, Networks & Behaviorist AI
**Repository:** https://github.com/nsdmlk/bit-ai-and-cs
**Final version:** Stage 3 snapshot, 28 November 2026, prepared on top of repository commit `56b382d` (HEAD on `main` when the snapshot was prepared; see [Submission_Report.md](Submission_Report.md))

## Purpose and learners

Beginner learning material that connects three ideas: the computer that executes instructions (Hardware), the network that carries data (Networks), and the agent that learns decisions from experience (Behaviorist AI).

**Learners:** first-year students. No previous hardware, networking or reinforcement-learning course is assumed. School arithmetic and ordinary computer use are enough; each module states any extra prerequisites.

**After the whole path, a learner can:** trace one instruction through fetch, decode and execute; calculate a small CPU-time example; trace a fresh HTTPS request through DNS, TCP, TLS and HTTP; identify an agent, state, action, reward and policy; and calculate a Q-learning update, including a terminal one. Full outcomes are in [CONTENT-OUTLINE.md](CONTENT-OUTLINE.md).

## Team

| Member | GitHub | Coordination role |
|---|---|---|
| Babayev Emir | [@Jerssy-h](https://github.com/Jerssy-h) | CEO |
| Emelyanov Ilya | [@nsdmlk](https://github.com/nsdmlk) | CIO |
| Dobrydin Dmitrii | [@1oogabooga1](https://github.com/1oogabooga1) | Content lead |
| Maidachenko Ivan | [@ivanelloj](https://github.com/ivanelloj) | Visual design lead |
| Shamshiev Adil | [@protoadil](https://github.com/protoadil) | Video lead |
| Nurpeissov Alimzhan | [@Alimbeeeeeek](https://github.com/Alimbeeeeeek) | Quality lead |

A role identifies a coordination responsibility, not proof of work done. Individual contributions are summarised in the submission report. Personal logs and student identifiers are not part of this repository.

## Where to start — recommended reading order

1. [CONTENT-OUTLINE.md](CONTENT-OUTLINE.md) — outcomes, prerequisites and sequence of the whole project (5 minutes).
2. [Hardware guide](content/Hardware/GENERAL.md) — start at its *Reading Order and Teaching Conventions*; the later sections assume them.
3. [Networks guide](content/Networks/GENERAL.md) — start at its *Reading Order and Scope*.
4. [Behaviorist AI](content/Behaviorist%20AI/OUTLINE.md) — module map, then the six chapters in order: [Introduction](content/Behaviorist%20AI/INTRODUCTION.md) → [Agent](content/Behaviorist%20AI/AGENT.md) → [Q-learning](content/Behaviorist%20AI/Q-LEARNING.md) → [On/off-policy](content/Behaviorist%20AI/POLICY-RULE.md) → [DQN](content/Behaviorist%20AI/DQN.md) → [Robotics](content/Behaviorist%20AI/ROBOT.md). The same chapters are also joined in [GENERAL.md](content/Behaviorist%20AI/GENERAL.md).
5. Try each question before opening its explained answer (answers are at the end of each guide, or in [ANSWER-KEY.md](content/Behaviorist%20AI/ANSWER-KEY.md)).

The modules can also be read separately.

## Folder structure

| Location | Contents |
|---|---|
| `content/Hardware/` | One guide (`GENERAL.md`): 9 sections, 33 lessons, explained answers; `assets/` holds its 33 figures |
| `content/Networks/` | One guide (`GENERAL.md`): 9 sections, explained answers; `assets/` holds 2 figures |
| `content/Behaviorist AI/` | 6 chapters, module map, answer key, combined `GENERAL.md`; `assets/` holds 2 figures |
| `REFERENCES.md` | All external sources and attribution in one list |
| `docs/RESOURCE-MAP.md` | Where each topic appears in the Study Guide, Test Bank, slides and videos |
| `docs/ASSET-PROVENANCE.md` | Origin of every figure (all original) |
| `docs/history/stage1/PROJECT-CHANGES.md` | Record of the Stage 1 restructuring |
| `docs/history/` | Earlier Stage 1 plans and checklists, kept for traceability (not part of the learning path) |
| `slides/` | Stage 2 slide deck (`team_Stage2_PPT_V1.pptx`, 35 slides) |
| `videos/` | Storyboards for the tutorial videos |
| `Test_Bank_Final.docx` | 72 multiple-choice questions with key and reasons, plus 24 open-ended questions with model answers |
| `project-management/` | Project log, QA log and team review record |
| `tools/` | Source validator and PDF renderer |
| `report-evidence/` | Screenshots used in the submission report (GitHub history, repository overview, teacher feedback) |
| `Final_Markdown_Content.pdf` | Readable PDF of the whole Markdown content (143 pages), rendered from this folder by `tools/render_final_pdf.py` |
| `Submission_Report.md` / `Final_Submission_Report.pdf` | Final Stage 3 report: revisions, evidence, contributions, verification |

Images use relative paths, so open the Markdown from this folder (or any Markdown viewer that resolves relative links). Figures are local SVG files; no internet connection is needed to read the content. External links only identify sources.

## Learning resources outside this folder

| Resource | Where |
|---|---|
| Study Guide (174-page PDF) | Submitted under its own assignment; page ranges are in [docs/RESOURCE-MAP.md](docs/RESOURCE-MAP.md) |
| Slides | `slides/team_Stage3_FinalPPT.pptx` (included) |
| Tutorial videos (6 MP4) | Submitted under their own assignment; not in this repository (size). Names and storyboards: [docs/RESOURCE-MAP.md](docs/RESOURCE-MAP.md), `videos/` |

## Running the supporting tools

Only Python 3 is needed for validation.

```
python3 tools/validate_sources.py          # checks local links, anchors, images, SVG validity
pip install markdown weasyprint            # only for PDF rendering
python3 tools/render_final_pdf.py          # builds the readable PDF of the whole Markdown
```

`tools/validate_sources.py --root PATH` checks an extracted copy. The validator does not check factual correctness.

## Known limitations

- The Robotics chapter is a qualified case study: five team-supplied GIFs illustrate the earlier FTC robot, but no source code, dataset or training log is included, so it does not demonstrate reinforcement learning. It teaches how to tell a reported system from evidence.
- Hardware examples use one simplified teaching machine (four-byte instructions, no branches in the traces); Networks assumes HTTP/1.1 over TCP; Q-learning is tabular. Each section states its boundaries.
- Example input values differ slightly between resources (for example the `ADD` example and the Q-learning numbers on the slides); the mechanisms agree. Details: [docs/RESOURCE-MAP.md](docs/RESOURCE-MAP.md).
- Slides and videos are separate deliverables and were not regenerated for this snapshot.
- Review and verification status of the final package is stated in [Submission_Report.md](Submission_Report.md).

# Final Submission Report — Hardware, Networks & Behaviorist AI

## 1. Submission information

| Item | Value |
|---|---|
| Team | team |
| Module | Hardware, Networks & Behaviorist AI |
| Members | Babayev Emir (@Jerssy-h), Emelyanov Ilya (@nsdmlk), Dobrydin Dmitrii (@1oogabooga1), Maidachenko Ivan (@ivanelloj), Shamshiev Adil (@protoadil), Nurpeissov Alimzhan (@Alimbeeeeeek) |
| Repository | https://github.com/nsdmlk/bit-ai-and-cs |
| Snapshot date | 28 November 2026 |
| Base commit | `56b382d` — "Delete team_Stage1_StatusReport.pdf" by 1oogabooga1, the latest commit on `main` when this snapshot was prepared (Figure 1). This snapshot contains changes made after that commit and is committed to `main` as the next commit; **its identifier must replace the one in this line once the push is done** |
| Package | `team_Stage3_FinalMarkdown_Repository.zip` |
| Contents | Markdown source snapshot with assets, `Final_Markdown_Content.pdf` (143 pages, rendered from that Markdown), this report |

## 2. Final revision summary

### 2.1 Teacher feedback received (Stages 1–2) and what was done

The gradebook comments below are reproduced as screenshots in `report-evidence/` (Figures 4–10). Nothing is listed as addressed unless the package shows it.

| Feedback (assignment, score) | Revision and reason | Location and verification | Status |
|---|---|---|---|
| **Markdown Content V2.0** (24/30): "PDF and study guide are not the same. The content coverage is fine, but it's just lists of things without much explanation." | The "readable content copy" in the previous package was a Keynote export of the study-guide slides (174 pages, 64 MB, title `ai_almost_final(1)`), and a byte-identical copy was also included as the study guide. It was replaced by a PDF rendered from the Markdown (143 pages, 2.8 MB) so that the content copy is the Markdown itself. | `Final_Markdown_Content.pdf`, `tools/render_final_pdf.py`; sample pages opened (Hardware figure, Q-learning formulas, resource-map tables); text extracted to confirm no raw Markdown headings remain. | PDF part: addressed. "Lists without explanation": no new prose was written in Stage 3. Every lesson already follows objective → why it matters → explanation → example → check yourself → sources (e.g. Hardware section 03, Q-LEARNING.md); no reviewer has re-checked this point. |
| **Study Guide and Test Bank V1.0** (48/60): "there are no open-ended questions in the test bank … no learning activities except for reading … almost no learning design." | Added 24 open-ended questions (one per topic) with model answers and marking points to the Test Bank. All calculations were recomputed. | `Test_Bank_Final.docx`, sections "Open-ended questions" and "Model answers and marking points"; mapping in `docs/RESOURCE-MAP.md`. | Test Bank: addressed. Study Guide: not changed in this package (separate assignment). The Stage 2 guide already carries practice and feedback pages (pp. 44–45, 115–116, 151–152 per slide 33); the Markdown guides carry "Check yourself" questions with explained answers in every lesson. |
| **PPT Slides V1.0** (34/40): "not visual enough. insufficient coverage." | Coverage: the Stage 2 deck has 35 slides (Stage 1 had 13) covering Hardware, Networks and Behaviorist AI; slide numbers per topic are in the resource map. Visual density was not re-assessed. | `slides/team_Stage2_PPT_V1.pptx`; `docs/RESOURCE-MAP.md`. | Coverage: improved in Stage 2. Visuals: not changed in this package. |
| **Live Mini Lecture** (36/40): "wrong file name. must introduce the background." **Video Tutorials V1.0** (50/50): "videos are not named correctly. better have an opening scene for all videos." | File names in this package follow the assignment's naming pattern (`team_Stage3_FinalMarkdown_Repository.zip`). The mini-lecture (topic: Markov Decision Processes, 26 slides, with a timed plan from 0:20 to about 2:40 on the first nine slides) was delivered live (due 20 November; the delivery date was not recorded) and its slides are kept in `report-evidence/Mini_Lecture_MDP_Slides.pdf`; the team reports that it went smoothly. The video files belong to their own assignment and were not changed here. The resource map lists the six actual video file names (`Hardware_CPU`, `Hardware_Fet…_Execute`, `Networks_Explanation`, `Networks_OSI`, `BehAI_Agents`, `BehAI_Reinfor…Learning`; two are truncated in the listing we were given); they differ from the three names on slide 34, and must be checked against the naming rule and given an opening scene before the video submission (due 3 December). | `docs/RESOURCE-MAP.md` (Videos table). | Not changed in this package. |
| **Peer review** (32/40): "better have more details." | The review record now lists who reviewed which resource and summarises the review this team wrote for Team DOOM (full text in `report-evidence/DOOM_PeerReview.docx`) and for Team Fengwei Fried Rice. Findings of the reviews of this team's own resources were not recorded at the time and are not reconstructed; the review of Team Fengwei Fried Rice is in `report-evidence/Fengwei_PeerReview.docx`. | `project-management/peer-review-record.md`, last section. | Partly addressed (DOOM and Fengwei reviews attached; reviews of our own resources lack findings). |
| **Project Log and Meeting Summaries V2** (13/15): "more visuals are expected to show progress easily." **Personal Learning and Work Log V2** (12/15): "must use screenshots as evidence." **Live Status Report** (9/10): "not visual enough, too much text." | This report shows the GitHub history and repository views as captioned screenshots (section 4). The logs and the status report are separate submissions and were not changed here. | Figures 1–3. | Report: addressed. Logs: not in this package. |

### 2.2 Other problems found and corrected in this stage

| # | Problem | Revision and reason | Location and verification |
|---|---|---|---|
| 1 | The report PDF of the previous package described the 7 November snapshot (HEAD `a53dd7d`) while the Markdown report named another commit; three copies existed. | One report remains (this file and its PDF). | `Submission_Report.md`, `Final_Submission_Report.pdf`. |
| 2 | Draft and review-pending wording ("awaiting team peer review", "Next review tasks", "Stage 1 developed topic") stood in the learning path, including in every Hardware lesson. The assignment requires obsolete draft warnings to be removed. | Removed from `content/`; review status is stated once, in section 6. | Searched `content/` for "awaiting", "peer review", "Stage 1", "pending": none left. |
| 3 | The resource mapping was three Stage 1 production notes saying that slides and videos did not exist yet. | Rewritten topic by topic: 24 topics → Study Guide pages, Test Bank questions, slide numbers, videos, "—" where a medium does not cover a topic, plus a shared-example comparison. | `docs/RESOURCE-MAP.md`; page, slide and question numbers read from the Study Guide PDF, the 35-slide deck and the Test Bank. |
| 4 | Test Bank multiple-choice items: the correct option was the longest in 58 of 72 questions, and many distractors came from unrelated topics (for example a "DNS server" as an answer about neural networks). | Rewrote over 200 distractors with plausible same-topic misconceptions; the key was not changed. | `Test_Bank_Final.docx` (previously `Test_Bank_v1.0.docx`): 72 questions, 4 distinct options each, key letters balanced 18/18/18/18. |
| 5 | Repository structure: obsolete files in the root, empty folders, no single reference list, no instructions in the README. | Stage 1/2 files moved to `docs/history/`; empty folders and duplicate PDFs removed; `REFERENCES.md` added (78 sources); README rewritten (reading order, folder guide, tools, version, limitations). | `README.md`, `REFERENCES.md`; `python3 tools/validate_sources.py` reports 0 errors (35 Markdown files, 756 references, 39 SVG files). |

**Before / after excerpts**

*Test Bank, open-ended questions.* Before: none. After (OE-H6): "Program P executes 2 x 10^9 instructions. CPU X runs at 3 GHz with an average CPI of 1.5; CPU Y runs at 4 GHz with an average CPI of 2.5. Which finishes P sooner?" Model answer: X = 1.0 s, Y = 1.25 s; clock rate alone does not decide speed.

*Hardware lesson header.* Before: `**Status:** Revised on 26 October 2026 with AI-assisted technical checks; awaiting team peer review.` (repeated in each lesson). After: removed; lessons begin with the learning objective.

*Test Bank H8 ("What happens during decode?").* Before: (B) The browser verifies a certificate. (C) The CPU permanently saves the program to disk. (D) The RAM is switched off. After: (B) The CPU copies the next instruction from memory into the IR. (C) The ALU writes the final result into the destination register. (D) The PC is replaced by the data address of the instruction.

## 3. Resource mapping

The full mapping is `docs/RESOURCE-MAP.md`. Summary:

| Module | Topics | Study Guide | Test Bank | Slides | Videos |
|---|---|---|---|---|---|
| Hardware | 01–09 | pp. 5–67 | H1–H27, OE-H1–H9 | 3–10 (topic 09 not selected) | two videos cover 02 and 03 |
| Networks | 10–18 | pp. 69–131 | N1–N27, OE-N1–N9 | 11–19 | two videos cover 10 and 11 |
| Behaviorist AI | 19–24 | pp. 133–174 | A1–A18, OE-A1–A6 | 20–31 | two videos cover 19–21 |

Consistency findings:

- The pipeline example (5 instructions → 7 cycles with `n + 2`) agrees between the Markdown, the Test Bank (H21) and OE-H7 (1,000 instructions → 1,002 cycles).
- The `ADD R1, R2` mechanism, notation and PC + 4 rule agree everywhere; input values differ (guide and storyboard R1 = 5, R2 = 3; slide 5 and Study Guide R1 = 4, R2 = 6). Each result is correct for its inputs.
- Q-learning slides use Q 5 → 10.5, also worked in `ANSWER-KEY.md` and OE-A3; the main chapter example is Q 20 → 55. Same formula, different numbers.
- The comparison used the Study Guide PDF and the deck of 7 November. The copies uploaded to GitHub on 28 November (`content/StudyGuide_Stage2_c.pdf`, `content/AIppt_stage2.pptx`, Figure 3) were checked afterwards: the deck is identical to the one mapped, and the guide has the same 174-page structure, so the page and slide numbers hold.
- Slides and videos were compared through slide text and storyboards; the MP4 files themselves were not available.

## 4. Repository evidence

**Figure 1 — Commit history of `main`.** Latest commits on 28 Nov (four by 1oogabooga1: `d91f5ba` PPT slides stage 2, `e8361cc` Study Guide Stage 2, `85db74f` Delete Personal_logs.pdf, `56b382d` Delete team_Stage1_StatusReport.pdf), 7 Nov (protoadil: `fe87c74` video style and topic prompts for NotebookLM, `3d09955` asdf), 6 Nov (nsdmlk: `31d5287` Merge Behaviorist AI files into one General, `13f69cb` Merge Network files, `a53dd7d` Merge Hardware files), 4 Nov (ivanelloj: `847c672` Add files via upload). The deletion of `Personal_logs.pdf` removes personal logs from the public repository.

![Figure 1 — GitHub commit history on main](report-evidence/git-commit-history.png)

**Figure 2 — Repository overview before this snapshot is pushed.** 162 commits, 4 branches, 12 issues, 6 contributors. The root still contains files that this snapshot removes or moves (`.vscode`, `QUALITYCHECKLIST.md` and others to `docs/history/`) and duplicate copies of the robotics GIFs; the snapshot keeps one copy of each in `content/Behaviorist AI/assets/`.

![Figure 2 — GitHub repository overview](report-evidence/repo-overview.png)

**Figure 3 — `content/` folder on GitHub.** Besides the three modules it holds `Alppt_stage2.pptx` and `StudyGuide_Stage2_c.pdf`, uploaded on 28 November by 1oogabooga1.

![Figure 3 — content folder on GitHub](report-evidence/repo-content-folder.png)

**Final organisation in this package.** See `README.md` (folder table, reading order, tools). Top level: `content/` (three modules with local `assets/`), `docs/`, `project-management/`, `slides/`, `videos/`, `tools/`, `report-evidence/`, `REFERENCES.md`, `Test_Bank_Final.docx`, the two PDFs and this report.

**Actual revisions.** The substantive changes are shown as before/after excerpts in section 2. No commit diffs or pull-request pages are attached: the screenshots above are the history that was provided. The Issues tab shows 12 issues; no pull request or review comment has been documented, and none is claimed. Peer reviews are recorded in `project-management/peer-review-record.md`.

## 5. Contribution summary

Stated by the team on 28 November 2026 and set against the commit history of Figure 1. Where the author and the uploader differ, both are named.

**Stages 1–2 (for context)**

| Resource | Made by | Reviewed by |
|---|---|---|
| Study Guide V1.0 and PPT Slides V1.0 | Dobrydin Dmitrii | Emelyanov Ilya |
| Video tutorials | Babayev Emir | Nurpeissov Alimzhan |
| Markdown content | Emelyanov Ilya | Dobrydin Dmitrii |

**Stage 3 (final)**

| Member | Final-stage contribution (stated by the team) | Evidence in the repository |
|---|---|---|
| Emelyanov Ilya (@nsdmlk) | Markdown content; mini-lecture; with Dmitrii and Emir, a full review of the repository and creation of the final Markdown | 6 Nov commits `31d5287`, `13f69cb`, `a53dd7d` consolidated the three modules into the guides |
| Dobrydin Dmitrii (@1oogabooga1) | Study Guide; full repository review and final Markdown (with Ilya and Emir) | 28 Nov commits `e8361cc` (Study Guide Stage 2), `85db74f`, `56b382d` |
| Nurpeissov Alimzhan (@Alimbeeeeeek) | PPT Slides (author per the team) | Slides were uploaded by 1oogabooga1 in `d91f5ba` — **author: Alimzhan, uploader: Dmitrii** |
| Babayev Emir (@Jerssy-h) | Videos; PPT for the mini-lecture; Test Bank; full repository review and final Markdown (with Ilya and Dmitrii) | The Test Bank is in this package; the videos and the mini-lecture deck are separate submissions. No commit by Emir is visible in Figure 1 |
| Maidachenko Ivan (@ivanelloj) | Not stated for Stage 3 | 4 Nov commit `847c672` "Add files via upload" (outside the final stage) |
| Shamshiev Adil (@protoadil) | Not stated for Stage 3 | 7 Nov commits `fe87c74`, `3d09955` (video style and topic prompts, `videos/` folder) |

The detailed contribution scores remain in the project-log submission.

## 6. Verification results

**Done for this package**

- Source validation: `python3 tools/validate_sources.py` — 0 errors (35 Markdown files, 756 references including heading anchors, 41 image insertions, 39 SVG files valid).
- Search of `content/` for draft, pending, peer-review and Stage 1 wording — none left.
- PDF rendering from the final Markdown; sample pages inspected (figure, formulas, tables); the Test Bank was converted to PDF and its layout inspected.
- Test Bank: 72 multiple-choice questions with 4 unique options each and a balanced key; the 24 open-ended answers were recomputed (OE-H3: R1 = 8, PC = 0x104; OE-H6: 1.0 s and 1.25 s; OE-H7: 3,000 and 1,002 cycles; OE-H9: PC 0x108; OE-A1: 7 and 4; OE-A3: 16, 10.5, 10, 15) and compared with the guides.
- Cross-resource comparison of numbers and numbering (section 3).
- Extraction test: the ZIP was unpacked into an empty folder; the validator and the PDF renderer were run there with the same results.

**Not done — to be completed by the members**

- Mutual review of this snapshot: no dated, attributable record exists, so the checklist item "all members have reviewed the final submission" is **not met**.
- Live check of the 78 external links (collected, not re-opened).
- Playing the three MP4 files against the Markdown; learner testing of the activities.
- Updating the mapping if the 28 November Study Guide and slide uploads replace the 7 November files.

## 7. Known limitations

- The robotics chapter is a qualified case study: five team-supplied GIFs (`content/Behaviorist AI/assets/`) show the reported FTC robot, but no source code, dataset or training log is included, so it is not evidence of demonstrated reinforcement learning. The team should confirm the GIFs are of that robot.
- Hardware examples use one simplified teaching machine; Networks assumes HTTP/1.1 over TCP; Q-learning is tabular.
- The multiple-choice Test Bank still shows a mild length cue (correct option strictly longest in 35 of 72; chance level is 18).
- The Study Guide, slides and videos are separate deliverables and were not regenerated; this package contains only `slides/team_Stage2_PPT_V1.pptx` of them. Final versions are due under their own assignments.
- The repository does not yet contain this snapshot (Figure 2 shows the older layout); the base commit line in section 1 must be updated after the push.
- Significant AI use: Claude performed the restructuring, the Test Bank edits and this report (recorded in `project-management/project-log.md`); earlier content was prepared with AI assistance as recorded in the project and personal logs.

## Appendix — Teacher feedback (gradebook screenshots)

**Figure 4 — Markdown Content V2.0** (24/30)

![Figure 4 — feedback on Markdown Content V2.0](report-evidence/feedback-markdown-content.png)

**Figure 5 — Project Log and Meeting Summaries V2** (13/15)

![Figure 5 — feedback on the project log](report-evidence/feedback-project-log.png)

**Figure 6 — Personal Learning and Work Log V2** (12/15)

![Figure 6 — feedback on the personal log](report-evidence/feedback-personal-log.png)

**Figure 7 — Live Status Report** (9/10)

![Figure 7 — feedback on the live status report](report-evidence/feedback-live-status.png)

**Figure 8 — Study Guide and Test Bank V1.0** (48/60)

![Figure 8 — feedback on the Study Guide and Test Bank](report-evidence/feedback-study-guide-test-bank.png)

**Figure 9 — PPT Slides V1.0 (34/40) and Live Mini Lecture (36/40)**

![Figure 9 — feedback on the slides and the mini-lecture](report-evidence/feedback-ppt-and-mini-lecture.png)

**Figure 10 — Peer review (32/40) and Video Tutorials V1.0 (50/50)**

![Figure 10 — feedback on the peer review and the videos](report-evidence/feedback-peer-review-and-video.png)

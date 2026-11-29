# Resource Map — Markdown, Study Guide, Test Bank, Slides, Videos

Final mapping of every major Markdown topic to the other learning resources (28 November 2026).

**How to read it**

- **Markdown** — section in the guide in this repository.
- **Study Guide** — page range in `Study_guide.pdf` (174 pages, submitted under its own assignment).
- **Test Bank** — question numbers in `Test_Bank_Final.docx` (72 multiple-choice questions H/N/A plus 24 open-ended questions OE-…, included in this package).
- **Slides** — slide numbers in `slides/team_Stage2_PPT_V1.pptx` (35 slides, included in this package).
- **Video** — tutorial video (submitted under its own assignment). Storyboards are in [`videos/`](../videos/).
- **—** = *not selected* for that medium. This is deliberate: each medium covers what it does best.

Resources differ in detail. The ideas, definitions and numbers must agree; the table lists where they are used so a correction can be traced to every place.

## Hardware (`content/Hardware/GENERAL.md`)

| # | Markdown topic | Study Guide | Test Bank | Slides | Video |
|---|---|---|---|---|---|
| 01 | What is hardware (CPU, RAM, storage, I/O, kitchen analogy) | pp. 5–11 | H1–H3; OE-H1 | 3 | — |
| 02 | Inside the CPU (PC/IR, registers, ALU, control unit, buses) | pp. 12–18 | H4–H6; OE-H2 | 5 | Hardware_CPU |
| 03 | Fetch, decode, execute (ADD/LOAD traces) | pp. 19–25 | H7–H9; OE-H3 | 5 | Hardware_Fet…_Execute |
| 04 | Memory hierarchy | pp. 26–32 | H10–H12; OE-H4 | 6 | — |
| 05 | How a program runs (stored program, compiler, `a = b + c`) | pp. 33–39 | H13–H15; OE-H5 | 4 | — |
| 06 | Performance (CPI, clock period, CPU time) | pp. 40–46 (practice p. 44, feedback p. 45) | H16–H18; OE-H6 | 7, 8 | — |
| 07 | Pipelining (ideal 3-stage model) | pp. 47–53 | H19–H21; OE-H7 | 9 | — |
| 08 | Hardware, AI and networks (GPU, NIC, latency vs bandwidth) | pp. 54–60 | H22–H24; OE-H8 | 10 | — |
| 09 | Practice and summary | pp. 61–67 | H25–H27; OE-H9 | — | — |

## Networks (`content/Networks/GENERAL.md`)

| # | Markdown topic | Study Guide | Test Bank | Slides | Video |
|---|---|---|---|---|---|
| 10 | Introduction: HTTPS request trace | pp. 69–75 | N1–N3; OE-N1 | 11, 16 | Networks_Explanation |
| 11 | OSI model and encapsulation | pp. 76–82 | N4–N6; OE-N2 | 11 | Networks_OSI |
| 12 | Network types (PAN, LAN, MAN, WAN) | pp. 83–89 | N7–N9; OE-N3 | 11, 18, 19 | — |
| 13 | IP addressing and routing | pp. 90–96 | N10–N12; OE-N4 | 12 | — |
| 14 | TCP and UDP | pp. 97–103 | N13–N15; OE-N5 | 15 | — |
| 15 | DNS | pp. 104–110 | N16–N18; OE-N6 | 14 | — |
| 16 | DHCP (DORA) | pp. 111–117 (practice p. 115, feedback p. 116) | N19–N21; OE-N7 | 13 | — |
| 17 | HTTP, HTTPS and security | pp. 118–124 | N22–N24; OE-N8 | 16 | — |
| 18 | SSH | pp. 125–131 | N25–N27; OE-N9 | 17 | — |

## Behaviorist AI (`content/Behaviorist AI/`)

| # | Markdown topic | Study Guide | Test Bank | Slides | Video |
|---|---|---|---|---|---|
| 19 | Introduction (interaction, reward) — `INTRODUCTION.md` | pp. 133–139 | A1–A3; OE-A1 | 20, 21, 22 | BehAI_Reinfor…Learning |
| 20 | Agents, states, policies — `AGENT.md` | pp. 140–146 | A4–A6; OE-A2 | 20 | BehAI_Agents |
| 21 | Q-learning — `Q-LEARNING.md` | pp. 147–153 (practice p. 151, feedback p. 152) | A7–A9; OE-A3 | 23, 24, 25 | BehAI_Reinfor…Learning |
| 22 | On-policy and off-policy — `POLICY-RULE.md` | pp. 154–160 | A10–A12; OE-A4 | 26 | — |
| 23 | Deep Q-Networks — `DQN.md` | pp. 161–167 | A13–A15; OE-A5 | 27 | — |
| 24 | Robotics case study — `ROBOT.md` | pp. 168–174 | A16–A18; OE-A6 | 28–31 | — |

Cross-module integration (sensor → hardware → network → agent → action): Markdown `CONTENT-OUTLINE.md`; slides 29–32; storyboard [`videos/storyboard-integration.md`](../videos/storyboard-integration.md). No finished integration video exists.

## Videos

| Video file (separate submission) | Markdown source (matched by file name) | Storyboard in repository |
|---|---|---|
| `Hardware_CPU.mp4` | Hardware 02 | [`storyboard-hardware.md`](../videos/storyboard-hardware.md) |
| `Hardware_Fet…_Execute.mp4` | Hardware 03 | [`storyboard-hardware.md`](../videos/storyboard-hardware.md) |
| `Networks_Explanation.mp4` | Networks 10 | [`storyboard-networks.md`](../videos/storyboard-networks.md) |
| `Networks_OSI.mp4` | Networks 11 | [`storyboard-networks.md`](../videos/storyboard-networks.md) |
| `BehAI_Agents.mp4` | Behaviorist AI 20 | [`storyboard-behaviourist-ai.md`](../videos/storyboard-behaviourist-ai.md) |
| `BehAI_Reinfor…Learning.mp4` | Behaviorist AI 19, 21 | [`storyboard-behaviourist-ai.md`](../videos/storyboard-behaviourist-ai.md) |

Six video files exist on a team member's computer and are submitted separately (the video deadline is extended to 3 December). They are not part of this package. File names are as shown in the folder listing; two are truncated there. The topic match is by file name; the video content was not reviewed for this map. Slide 34 of the deck lists three older file names that do not match these files.

## Shared examples and known differences

| Shared example | Markdown | Slides / Test Bank | Status |
|---|---|---|---|
| `ADD R1, R2` at `0x100`, PC → `0x104` | Hardware 03: R1 = 5, R2 = 3 → R1 = 8 | Storyboard: 5 + 3 = 8. Slide 5 and Study Guide p. 19–25: R1 = 4, R2 = 6 → R1 = 10 | Mechanism, notation (`R1 ← R1 + R2`) and the PC + 4 rule agree everywhere. Input values differ between resources on purpose (each result is correct for its own inputs); learners see a second set of numbers in the slides. |
| Ideal 3-stage pipeline: `3n` cycles sequential, `n + 2` pipelined | Hardware 07 | H21 (5 instructions → 7 cycles) | Consistent: 5 + 2 = 7. |
| Q-learning update | `Q-LEARNING.md`: Q(A,X) 20 → 55 | Slides 23–24: Q 5 → 10.5 (reward 4, γ = 0.8, α = 0.5, best next Q = 15) | **Different numbers, same formula.** The 5 → 10.5 example is also worked in `ANSWER-KEY.md` (answer QL-1), so it is in the Markdown too. |
| Return along a route | `INTRODUCTION.md`: move −1, collision −5, exit +10, no discount | Slides 21–22: A = −1 −1 +10 = 8, B = −1 −5 +10 = 4 | Same reward values; different example routes. |

## Topics not selected

- Hardware 01 kitchen analogy, Hardware 09 practice and summary: Markdown, Study Guide and Test Bank only.
- Networks 12–18 except 11 (types, IP, TCP/UDP, DNS, DHCP, HTTPS, SSH): no dedicated video listed.
- Behaviorist AI 22–24 (policies, DQN, robotics): no dedicated video.
- Hardware 04–07: no dedicated video; slides only.
- Mini-lecture topic (Markov Decision Processes: states, actions, transitions, rewards, discount, a 3×3 grid world): the Markdown has no dedicated MDP section, so this topic is not mapped to a chapter. Its slides are in `report-evidence/Mini_Lecture_MDP_Slides.pdf`; the closest chapters are Behaviorist AI 19–21 (reward, agent loop, Q-learning).

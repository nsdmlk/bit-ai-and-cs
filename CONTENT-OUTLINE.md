# Whole-Project Outline and Status

**Selected module:** Hardware, Networks & Behaviorist AI. **Version:** final Stage 3 snapshot, 28 November 2026.

**Purpose:** explain how physical computation, communication and learning fit together without implying that every learning agent needs a GPU or an Internet connection.

## Outcomes

After this resource, a beginner should be able to:

1. Trace a simple instruction using PC, IR, registers and memory under an explicit teaching model.
2. Calculate a small CPU-time example and distinguish latency from throughput.
3. Explain how a configured host resolves a name and exchanges protected web data across networks.
4. Compare the roles of IP, TCP/UDP, DNS, DHCP, HTTP/TLS and SSH.
5. Identify an agent, environment, state/observation, action, reward and policy.
6. Calculate a Q-learning update, including a true terminal transition, and distinguish an RL proposal from demonstrated learning.

## Learning sequence

| Part | Topics and dependencies | Main activity | Scope note |
|---|---|---|---|
| [Hardware](content/Hardware/GENERAL.md) | Physical groups → CPU → fetch/decode/execute → memory → program execution → performance → ideal pipelining → AI/network hardware → review | Instruction traces; independent performance calculation; 179 explained check/reflection answers | Complete: 9 sections, 33 lessons |
| [Networks](content/Networks/GENERAL.md) | Overview → layers → network scale → IP/routes → transport → DNS → DHCP → HTTP/TLS → SSH | HTTPS trace; subnet comparison; lease-expiry scenario; 30 explained answers | Complete: 9 sections |
| [Behaviorist AI](content/Behaviorist%20AI/OUTLINE.md) | RL introduction → agent loop → tabular Q-learning → policy distinction → DQN → qualified robotics account | Nonterminal/terminal updates; policy-target comparison; coordinate exercise | Complete: 6 chapters; robotics is a qualified case study (GIFs only; no code or dataset) |

The Hardware and Behaviorist AI maps list their chapters, prerequisites, boundaries and examples. The Networks guide includes its reading order, nine sections and explained answers in one file. Attempt the questions before opening the answers.

## Prerequisites and connections

Begin with ordinary computer use and school arithmetic. Hardware performance requires multiplication, division and scientific notation, introduced in its map. Networks uses the address/prefix concepts developed within that part. AI starts with finite states and actions; it explains the formula symbols before using them. DQN is conceptual and does not require training a model.

Read the Hardware part first, then Networks, then AI for the full sequence. The parts are also usable separately by following their maps or the Networks guide's reading order. The final hardware sections connect computation and communication; the AI robotics chapter then distinguishes perception, geometric planning and proposed learning.

## Worked anchors

- **Hardware Sections 02–03:** defined machine assumptions; PC/IR and register explanations; worked ADD/LOAD traces; independent questions and explanations.
- **Networks guide, Introduction and HTTP/TLS sections:** a fresh HTTP/1.1 connection over TCP, with route selection, DNS, TCP and TLS in sequence; an original figure, assumptions and explained answers.
- **AI Q-learning:** definitions, exploration, complete procedure, numerical episode, terminal update, original figure and changed-number activity.

These three anchors connect the modules: one instruction trace, one HTTPS request, one Q-learning update. Every other section follows the same pattern of objective, explanation, worked example, activity and explained answer.

## Boundaries

CUDA and assembler appear as conceptual examples, not full programming tutorials. Advanced routing protocols, production SSH administration, deep-learning derivations and reproduction of the earlier FTC robot are out of scope. Hardware examples use one stated teaching machine; real processors differ and the text says so where it matters.

The [resource map](docs/RESOURCE-MAP.md) shows where each topic appears in the Study Guide, Test Bank, slides and videos. [REFERENCES.md](REFERENCES.md) lists all sources. Known limitations of the whole project are listed in the README.

# Behaviorist AI — Module Map

**Audience:** beginners with basic computing familiarity.

## Purpose and reading order

Explain how reward-bearing experience can improve decisions, while distinguishing this learning process from perception, fixed calculations and path planning.

| Order | Chapter | Main outcome | Current material |
|---|---|---|---|
| 1 | [Introduction](INTRODUCTION.md) | Recognize interaction and evaluate a reward scheme | Explanation, maze arithmetic, activity and answers |
| 2 | [Agents](AGENT.md) | Identify state, observation, action, reward and policy | Glossary, original diagram and boundary exercise |
| 3 | [Q-learning](Q-LEARNING.md) | Trace and calculate a tabular learning update | Core topic: complete procedure, worked episode, terminal update and learner activity |
| 4 | [On/off-policy](POLICY-RULE.md) | Compare behavior and target policies | SARSA/Q-learning numerical comparison and conditional cliff example |
| 5 | [DQN](DQN.md) | Explain value approximation, replay and target networks | Plain-language training cycle; qualified hardware and research examples |
| 6 | [Robotics](ROBOT.md) | Separate reported implementation, evidence and proposed RL | Team-account case study plus original coordinate example |

Chapter links specify prerequisites and scope boundaries. [Explained answers](ANSWER-KEY.md) support attempts at the chapter questions. Inline source links identify the specific definitions, algorithm claims and external examples used.

## Core topic

The Q-learning chapter is the module's central worked topic. It supplies explicit assumptions, definitions before the update rule, ε-greedy exploration, a complete learning procedure, a two-step episode ending in the value 55, a terminal update with no future-value term, and changed-number questions with explained answers.

## Evidence and scope of the robotics chapter

The robotics chapter presents the FTC implementation as a team member's account, illustrated with five team-supplied animations (detection sample, algorithm overview, autonomous runs, target tracking). No Java source code, dataset, training log or RL evaluation is included, so the chapter teaches the difference between a reported system and demonstrated reinforcement learning. It is **not** evidence that a robot was trained with RL.

## Original teaching assets

- [Agent/environment loop](assets/agent-environment-loop.svg).
- [Q-learning target/update flow](assets/q-learning-update.svg).

Both diagrams and the small arithmetic/geometry exercises are original teaching material. They are illustrations rather than experimental evidence.


## Connection with the rest of the project

[Hardware](../Hardware/GENERAL.md#introduction) explains how computations run. [Networks](../Networks/GENERAL.md) explains how devices communicate. This module explains a learning objective and decision process that can run on that infrastructure; a network connection or GPU is not compulsory for every example.

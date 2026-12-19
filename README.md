<div align="center">

# Human-in-the-Loop Research with Codex

**Research project management for people working with AI agents**

You bring the question and decide what matters. Codex helps refine the plan, carries out the agreed steps and brings evidence back for review.

**English** · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md)

[![Single project](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![License MIT](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![Researcher and agent discuss the idea and agree on a plan. The agent tests it. The researcher reviews the evidence and decides what changes.](./assets/research-loop.svg)

[Start](#start) · [Review example](#review) · [Project files](#files) · [ChatGPT Bridge and email](#tools) · [Contribute](#contribute) · [Optional portfolio](#portfolio)

</div>

## One project, from an idea to a decision

“Could we get better answers by asking a model five times?” That is enough to start. Perhaps you already tried this, have a limited budget, or care more about new errors than average accuracy. The agent helps uncover that context through discussion before turning the idea into an experiment.

The aim of research automation here is to save time between decisions. You choose which steps to delegate and when to review the results.

1. **Discuss the idea.** Work in the current conversation or bring a question to ChatGPT through a configured bridge. Save what changed in the discussion and what remains open.
2. **Agree on a plan.** Specify the output and acceptance check for each step. Choose what Codex can handle independently and where you want to see the evidence.
3. **Execute and verify.** Codex checks the existing work, completes the next authorized step and records how it was verified. A new session can pick up from the files.
4. **Review the evidence.** At your chosen checkpoints, receive a short decision brief and, if configured and authorized, an email reminder. Work that depends on your decision waits. Other agreed work can continue.

<a id="start"></a>

## Start with one project

The [single-project skill](./skills/iterate-research-project/SKILL.md) includes a [copyable project](./skills/iterate-research-project/assets/project-template/README.md). You can inspect the [worked example](./examples/answer-voting/README.md) without installing anything.

From a parent directory, install the skill once with Git and a POSIX shell. The link follows the local checkout. Keep it in place and check any existing installation before updating it. [Codex skill locations](https://developers.openai.com/codex/skills/) · [Project instructions](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/codex-research-project-skills.git
cd codex-research-project-skills
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

Open Codex in your **research project folder**. For a new project, ask Codex to set up the template in your preferred language. When copying by hand, use the desired language variant as `AGENTS.md`.

```text
Use $iterate-research-project. I want to see whether voting on five answers
is worth the extra work. Ask me about my previous attempts and constraints.
Draft a plan with review points. Do not start an experiment yet.
```

Once you agree on the scope, give the agent a concrete stopping point.

```text
The 20-question pilot in plan v1 is approved. Check existing results first.
Verify the paired counts. When the review is ready, email me once through
my configured channel. Wait for my decision before expanding the sample.
```

<a id="review"></a>

## What the researcher sees

> **Should we inspect the five changed answers before expanding?** Voting got 15 of 20 questions right, compared with 14 of 20 for a single answer. It fixed three mistakes and introduced two. It used 100 generated answers versus 20. I recommend checking the five changes first. Expansion is on hold.

These figures are fictional. Follow the example from [initial discussion](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md) to [agreed plan](./examples/answer-voting/5-plan/plan.md), [paired counts](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md) and [review with email draft](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md). No email was sent.

<a id="files"></a>

## Where the work lives

[AGENTS.md](./skills/iterate-research-project/assets/project-template/AGENTS.md) explains how to discuss a plan, answer a question, request a decision and hand off the work to a researcher who has not followed the intermediate steps.

| In a new project | Purpose |
| --- | --- |
| [0-projects/](./skills/iterate-research-project/assets/project-template/0-projects/README.md) | Studies, experiments, code, checks and evidence |
| [1-docs/](./skills/iterate-research-project/assets/project-template/1-docs/README.md) | Background, methods and comparisons |
| [2-data/](./skills/iterate-research-project/assets/project-template/2-data/DATA.md) | Data provenance, versions and use boundaries |
| [3-paper/](./skills/iterate-research-project/assets/project-template/3-paper/README.md) | Drafts, figures, revisions and the [paper survey](./skills/iterate-research-project/assets/project-template/3-paper/paper-survey/README.md) |
| [4-skills/](./skills/iterate-research-project/assets/project-template/4-skills/README.md) | Procedures worth reusing |
| [5-plan/](./skills/iterate-research-project/assets/project-template/5-plan/README.md) | Overall plan, discussions, progress and human reviews |

The [plan](./skills/iterate-research-project/assets/project-template/5-plan/plan.md) says what should happen. [Progress](./skills/iterate-research-project/assets/project-template/5-plan/progress.md) records what did happen, newest first. [Milestones](./skills/iterate-research-project/assets/project-template/5-plan/milestones.md) preserve decisions and their consequences in order. The [index](./skills/iterate-research-project/assets/project-template/5-plan/README.md) connects them to reviews and study plans.

Existing projects can keep their paths and current plan. Follow the [compatibility guide](./skills/iterate-research-project/references/project-iteration-system.md#existing-projects) for older `_ai/` records or linked literature collections.

<a id="tools"></a>

## ChatGPT Bridge and email

The [review procedure](./skills/iterate-research-project/references/human-review.md) works with your own authorized tools. It also works entirely in the current conversation.

- **ChatGPT Bridge** can bring another conversation into a review. Confirm the target and shareable material. Advice becomes part of the plan when the researcher adopts it.
- **Email** can alert you at specified checkpoints during execution. Configure the recipient privately and authorize the events. The agent checks for earlier sends and reports uncertain delivery. Without a connected mail tool it leaves a draft and asks in the original task.

Installing this skill does not start a background service. No credentials, private conversation IDs or recipient addresses belong in a shared project.

<a id="contribute"></a>

## Contribute

[Contribution guide](./CONTRIBUTING.md) · [Behavior checks](./tests/forward-tests.md) · [MIT license](./LICENSE)

<a id="portfolio"></a>

## Optional extension for multiple projects

When you want a shared registry, data catalog or dashboard across projects, add [manage-research-portfolio](./skills/manage-research-portfolio/SKILL.md). See the [fictional reasoning portfolio](./examples/llm-reasoning-portfolio/reasoning-overview/README.md) for setup and a local preview.

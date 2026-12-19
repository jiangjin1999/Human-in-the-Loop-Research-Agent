<div align="center">

# AgileResearch

**Human-in-the-Loop Research with AI Agents**

Bring an idea. Work with Codex to decide what to test, approve a plan and review the evidence at the points you choose.

**English** · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md)

[![Single project](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![License MIT](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![Discuss the idea and check prior work, agree on the setting, method and main experiments, then test them. Return to the plan when a design problem appears.](./assets/research-loop.svg)

[Research overview](./examples/answer-voting/5-plan/overview.html) · [Start](#start) · [Review example](#review) · [Project files](#files) · [ChatGPT Bridge and email](#tools) · [Contribute](#contribute) · [Optional portfolio](#portfolio)

</div>

## From an idea to initial validation

“Would we get better answers by asking a model five times and taking a vote?”

A few turns later, the real concern emerges. How often would voting spoil a correct answer? That changes the search for earlier work and the results you want from an experiment.

1. **Confirm the question.** Talk it through here or via ChatGPT Bridge. Once the idea is clear, Codex automatically checks earlier project attempts and public research. It records the closest work, differences and gaps in the [survey](./examples/answer-voting/3-paper/paper-survey/README.md). You judge uncertain overlap and confirm what the study could add or why a replication matters.
2. **Confirm this round.** Record the **experimental setting**, **method** and **main experiments** in [the plan](./skills/iterate-research-project/assets/project-template/5-plan/plan.md). Try a small test when the data, baseline, metric or budget is still in question. You can alternate setting and method tests. Agree on the budget, stopping rule and what each outcome changes. Confirm the setting and scope before the main experiment.
3. **Run and verify.** Codex checks the approved steps and brings you evidence at agreed checkpoints, with one email per authorized reminder. A small test should show what it ruled out and what remains open. When you need to choose or a design problem arises, **return to stage 2**. After approval, resume at the first affected step.

Initial validation closes when the method works as specified, the main results are complete and checked, and required reviews are resolved. Report separately whether the findings support the hypothesis.

We are leaving **stage 4, supplementary analyses**, and **stage 5, paper writing**, for later.

<a id="start"></a>

## Start with one project

The [single-project skill](./skills/iterate-research-project/SKILL.md) includes a [copyable project](./skills/iterate-research-project/assets/project-template/README.md). You can inspect the [worked example](./examples/answer-voting/README.md) without installing anything.

From a parent directory, install the skill once with Git and a POSIX shell. The link follows the local checkout. Keep it in place and check any existing installation before updating it. [Codex skill locations](https://developers.openai.com/codex/skills/) · [Project instructions](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/codex-research-project-skills.git AgileResearch
cd AgileResearch
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

Open Codex in your **research project folder**. For a new project, ask Codex to set up the template in your preferred language. When copying by hand, use the desired language variant as `AGENTS.md`.

```text
Use $iterate-research-project to discuss whether voting on five answers is worthwhile.
Help me clarify the question, check prior work and agree on what we could learn.
Once we agree, propose a quick check of the setting or method and outline the main experiments.
```

You can approve a single round while the method is open.

```text
Compare the two voting rules on four invented lists. Change only the order of votes.
Keep the key closed and the 20 questions unscored. Show me what you learn
before we choose a rule for the main experiment.
```

<a id="review"></a>

## Discuss the research path

Open the [example overview](./examples/answer-voting/5-plan/overview.html) locally. Each **I** identifies a question, **P** a plan or revision, and **E** an attempt with its outcome. Dashed arrows lead from results to revised plans.

Open **Method tree** to see the complete routes (**R**) from the idea. Codex uses the data, available resources and early findings to decide which steps (**M**) each route needs. Expand a step to see its attempts. In the example, the same order test **E2** rules out **R1** and lets **R2** proceed to scoring. Switch to **Plans & tests** for the full history.

**Start with the big picture and follow the next question.** “Was voting worth it?” On these 20 illustrative questions, voting fixed three mistakes and introduced two. That’s one extra correct answer for five times as many responses. “How did it spoil a correct answer?” On question 13, the single answer correctly picked A. The votes split 2–2–1, so no label reached three votes. We counted the abstention as a mistake.

After a break, Codex briefly connects the research goal and last decision to the current finding. You can confirm related settings together. When methods compete, discuss one choice at a time.

> “Back to E2. Why did changing the vote order affect our choice of method?”

Select E2 and choose **Discuss this node** to edit a short brief. Use **Add details** for the table and related decisions. You can also cite the ID in conversation. Codex records decisions in the source files and [refreshes the overview](./skills/iterate-research-project/references/research-overview.md) from [the index](./examples/answer-voting/5-plan/README.md). The page works offline.

### Does the comparison work?

In the [voting example](./examples/answer-voting/5-plan/README.md), **E1 · Setting S1** checks whether every question has a scoreable answer. A split vote exposes a missing rule. **E2 · Method S1** tests two possible rules on invented votes. After the researcher approves how to handle missing answers, **E3 · Main S2** scores all 20 original questions. The votes are reusable because only the scoring rule changed.

When a [setting changes](./skills/iterate-research-project/references/human-review.md#testing-an-experimental-setting), show which baselines and results still apply, which need rescoring or a new run and which belong in a separate comparison.

### Choosing a method with a small test

> **One question has a split vote.** Choosing the first tied label guarantees an answer but may depend on order. Requiring three votes might leave the question unanswered. May I test for order dependence on four invented lists before scoring?

| Same counts, different order | First tied leader | At least three votes |
| --- | --- | --- |
| A A B B C → B B A A C | A changes to B | Both unanswered |
| A A A B B → B B A A A | Both A | Both A |

**The first rule depends on order.** That rules it out if the same counts must give the same answer. We need an answer key to evaluate accuracy.

In this fictional example, the researcher then approved the three-vote rule, counting unanswered questions as incorrect. On the original 20 questions the baseline got 14 right and voting got 15 right. Three gains and two losses explain the difference. The four exploratory lists stay separate. No email was sent.

[Discussion](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md) → [Pause and email draft](./examples/answer-voting/5-plan/reviews/2026-07-02__split-vote.md) → [Revised plan](./examples/answer-voting/5-plan/plan.md) → [Paired results](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md) → [Initial validation](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md)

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

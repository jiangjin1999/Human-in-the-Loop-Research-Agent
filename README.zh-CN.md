<div align="center">

# Human-in-the-Loop Research with AI Agents

你提出想法，和 AI 一起定题、确认计划。Codex 按计划做实验，在你关心的节点带着证据回来。

[English](./README.md) · **简体中文** · [日本語](./README.ja.md)

[![单项目技能](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![MIT 许可](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![先讨论想法并查已有工作，再确认实验设置、方法和主要实验。执行中发现设计问题，回到计划修订，确认后继续验证。](./assets/research-loop.svg)

[研究总览](./examples/answer-voting/5-plan/overview.html?lang=zh-CN) · [快速开始](#start) · [审阅示例](#review) · [项目目录](#files) · [ChatGPT Bridge 与邮件](#tools) · [参与贡献](#contribute) · [多项目补充](#portfolio)

</div>

## 从想法到初步验证

“同一道题让模型答五次，再投票选答案，会不会更好？”

聊过几轮才发现，你更在意的是投票会把多少原本答对的题改错。这个区别会改变查文献的方向，也会改变实验要交付的结果。

1. **确认研究问题。** 先在当前对话或通过 ChatGPT Bridge 反复讨论。想法初步明确后，Codex 主动查项目里的旧尝试和公开研究，把重合点、差异和检索局限记入[文献调研](./examples/answer-voting/3-paper/paper-survey/README.md)。区分度存疑时，由你看证据判断。双方确认要回答的新问题或复现价值，再定题。
2. **确认本轮计划。** 把**实验设置、具体方法和主要实验**写入[总计划](./skills/iterate-research-project/assets/project-template/5-plan/plan.md)。数据、基线、指标或预算拿不准时，先做一次小试。设置和方法可以交替探索。约定花多少、何时停、不同结果会怎样影响选择。主实验开始前，由你确认设置版本和执行范围。
3. **执行和验证。** Codex 只做已确认的工作，到约定节点给你看证据，按授权发一次邮件。小实验做完，先说排除了什么、还分不清什么。需要取舍或发现设计问题，就**回到第 2 阶段**。计划修订确认后，从受影响的步骤继续。

方法按计划实现、主要实验结果完整并经核验、必要的人工审阅完成，就可以结束初步验证。研究假设是否得到支持另行说明。

第 4 阶段**补充分析实验**和第 5 阶段**写论文**暂时只保留名称。

<a id="start"></a>

## 先从一个项目开始

[单项目 Skill](./skills/iterate-research-project/SKILL.md) 自带[完整模板](./skills/iterate-research-project/assets/project-template/README.md)。可以先直接看[示例项目](./examples/answer-voting/README.md)，无需安装。

在存放仓库的目录里运行下面的命令，需要 Git 和兼容 POSIX 的终端。软链接会跟随本地仓库更新，请保留仓库目录。已有同名安装时先核对来源。[Codex 技能目录](https://developers.openai.com/codex/skills/) · [项目指令说明](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/Human-in-the-Loop-Research-Agent.git
cd Human-in-the-Loop-Research-Agent
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

在**你的科研项目目录**里打开 Codex。新建时可请 Codex 用中文初始化模板。手动复制时，将模板中的 `AGENTS.zh-CN.md` 作为新项目的 `AGENTS.md`。已有项目保留原有规则。

```text
用 $iterate-research-project 和我讨论，模型答五次再投票值不值得。
先把我关心的问题聊清楚，看看以前谁做过、我们还能回答什么。
确认题目后，列出实验设置和方法的候选方案，给出能快速区分它们的小实验和主要实验的大致方向。
```

如果还不想定下最终方案，可以这样确认本轮范围。

```text
先只试两种投票规则。用四组虚构选票，看看调换顺序会不会改变结果。
不看标准答案，主实验的 20 道题先不计分。把比较结果给我看，再一起定主实验。
```

<a id="review"></a>

## 对照研究总览讨论

在本地打开[示例总览](./examples/answer-voting/5-plan/overview.html?lang=zh-CN)，点开任意节点就能查看依据、决策和对应的讨论问题。**I** 记录研究问题，**P** 记录每轮计划与取舍，**E** 记录具体尝试及结果。虚线箭头指向由实验引出的下一轮计划。

在**技术路线**里，从一个想法出发看完整方案（**R**）。AI 根据现有数据、资源和试验结果，分别拆出每条路线需要的环节（**M**）。展开环节就能看到历次尝试。示例中，同一次顺序检验 **E2** 排除了 **R1**，**R2** 则继续计分。切到**计划与实验**可回看每一轮决定。

**先看全貌，再按追问展开。** 问“投票值得吗？”，先看这 20 道示例题的得失。投票改对 3 道、改错 2 道，净多答对 1 道，回答次数是原来的 5 倍。追问“怎么会改错？”时，再看第 13 题。单次回答选对了 A，五票却分成 2、2、1，没有选项达到三票，按约定未答计错。

隔一段时间再聊，Codex 会用几句话从研究目标讲到上次决定和当前进展。相关实验设置可以一起确认。方法有分歧时，一次只讨论一个会影响下一步的问题。

> “回到 E2。为什么调换选票的顺序会影响我们选方法？”

选中 **E2 → 讨论这个节点**，可以编辑并复制一份简短的讨论稿。需要看数据表和前后决定时，点**补充依据**。你也可以直接在对话里引用编号。Codex 把决定记回原始材料后，从 [`5-plan/README.md`](./examples/answer-voting/5-plan/README.md) [刷新总览](./skills/iterate-research-project/references/research-overview.md)。本地页面无需启动服务。

### 怎么知道实验设置是否合适？

[投票示例](./examples/answer-voting/5-plan/README.md)里，**E1 · 实验设置 S1** 先检查每题能否计分，发现平票时规则不完整。**E2 · 方法探索 S1** 用虚构选票比较两种处理方法。研究者确认未答计错后，**E3 · 主要实验 S2** 才给原来的 20 道题计分。这次只改了计分规则，原始选票可以复用。

每次[调整实验设置](./skills/iterate-research-project/references/human-review.md#testing-an-experimental-setting)，都要说明哪些基线和结果仍可比较，哪些要重算、重跑或分开报告。

### 一个小实验怎样帮你选方法

> **有一道题出现了平票。** 选最先出现的答案，每题都能作答，但结果可能受顺序影响。要求至少三票，可能会留下未答题。建议先用四组虚构选票验证顺序有没有影响，暂缓正式计分。可以先做这一步吗？

| 只调换顺序，票数保持不变 | 并列时取最先出现的答案 | 至少三票才作答 |
| --- | --- | --- |
| A A B B C → B B A A C | A 变成 B | 两次都未答 |
| A A A B B → B B A A A | 两次都选 A | 两次都选 A |

**第一种规则会受顺序影响。** 如果要求相同票数总是得到相同结果，就可以排除它。这个小实验还无法判断准确率。

在这个虚构示例中，研究者随后确认新版计划，采用三票规则，未答计错。AI 用原来的 20 道题核对，单次回答答对 14 道，投票答对 15 道。投票把 3 道错题改对，也把 2 道原本正确的题改错。四组试验选票单独保留。示例未发邮件。

[讨论和定题](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md) → [暂停计分与邮件草稿](./examples/answer-voting/5-plan/reviews/2026-07-02__split-vote.md) → [新版计划](./examples/answer-voting/5-plan/plan.md) → [逐题核验](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md) → [初步验证结论](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md)

<a id="files"></a>

## 一个项目里的文件怎么放

[中文版 AGENTS.md](./skills/iterate-research-project/assets/project-template/AGENTS.zh-CN.md) 约定了如何制定计划、回答问题、请求判断和交接。负责人即使没有跟进中间过程，也能看懂结论和它对下一步的影响。

| 新项目入口 | 用途 |
| --- | --- |
| [0-projects/](./skills/iterate-research-project/assets/project-template/0-projects/README.md) | 具体课题、实验、代码、运行记录和核验依据 |
| [1-docs/](./skills/iterate-research-project/assets/project-template/1-docs/README.md) | 背景、方法说明和方案比较 |
| [2-data/](./skills/iterate-research-project/assets/project-template/2-data/DATA.md) | 数据来源、版本、使用范围与质量检查 |
| [3-paper/](./skills/iterate-research-project/assets/project-template/3-paper/README.md) | 论文写作、图表、修改记录和[文献调研](./skills/iterate-research-project/assets/project-template/3-paper/paper-survey/README.md) |
| [4-skills/](./skills/iterate-research-project/assets/project-template/4-skills/README.md) | 项目内值得复用的工作方法 |
| [5-plan/](./skills/iterate-research-project/assets/project-template/5-plan/README.md) | 整体计划、讨论、进度和人工审阅 |

[总计划](./skills/iterate-research-project/assets/project-template/5-plan/plan.md)写接下来做什么、怎么验收。[执行记录](./skills/iterate-research-project/assets/project-template/5-plan/progress.md)按时间倒序写实际进展。[关键节点](./skills/iterate-research-project/assets/project-template/5-plan/milestones.md)按时间追加重要决定及其影响。[导航页](./skills/iterate-research-project/assets/project-template/5-plan/README.md)把它们和讨论记录、课题计划连起来。

已有项目可沿用原来的路径和唯一总计划。旧版 `_ai/` 记录、文献目录和软链接见[兼容说明](./skills/iterate-research-project/references/project-iteration-system.md#existing-projects)。

<a id="tools"></a>

## ChatGPT Bridge 与邮件提醒

[审阅流程](./skills/iterate-research-project/references/human-review.md)可以接入你自己的工具，也可以完全在当前对话里完成。

- **ChatGPT Bridge** 用于跨对话讨论。先核对目标对话和允许分享的材料。ChatGPT 的建议由研究者决定是否采纳。
- **邮件** 用于执行到约定节点时提醒你。收件人由你私下配置，提醒范围由你指定。AI 先检查是否发过，发送结果不明时先查回执。没有可用的邮件工具时，留下草稿并在原任务里请你判断。

安装 Skill 本身不会启动后台监控。凭据、私密会话标识和收件地址留在项目共享记录之外。

<a id="contribute"></a>

## 参与贡献

[贡献说明](./CONTRIBUTING.md#zh-cn) · [行为检查](./tests/forward-tests.md) · [MIT 许可](./LICENSE)

<a id="portfolio"></a>

## 补充 · 同时管理多个研究项目

当多个项目需要共用项目表、数据目录或总看板时，再使用 [manage-research-portfolio](./skills/manage-research-portfolio/SKILL.md)。[推理研究项目组合示例](./examples/llm-reasoning-portfolio/reasoning-overview/README.md)提供配置方法和本地预览入口。

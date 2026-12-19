<div align="center">

# 用 Codex 做人机协作科研

**由研究者主导的科研项目管理**

你提出问题，决定哪些环节要亲自看。Codex 和你一起把想法变成计划，按约定推进，在关键节点把证据带回来。

[English](./README.md) · **简体中文** · [日本語](./README.ja.md)

[![单项目技能](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![MIT 许可](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![人与 AI 讨论想法、确认计划，AI 执行核验，研究者审阅证据并决定如何调整计划。](./assets/research-loop.svg)

[快速开始](#start) · [审阅示例](#review) · [项目目录](#files) · [ChatGPT Bridge 与邮件](#tools) · [参与贡献](#contribute) · [多项目补充](#portfolio)

</div>

## 从一句想法开始

“同一道题让模型答五次，再投票选答案，会不会更好？”

你可能已经做过类似实验，有成本上限，或者特别在意原本答对的题会不会被改错。先把这些背景聊清楚，AI 才能设计出值得做的比较。

这套工作流把两次决策之间的重复工作交给 AI。研究者决定哪些步骤可以自动执行，哪些结果需要亲自审阅。

1. **讨论想法。** 在当前对话里来回推敲，也可以通过 ChatGPT Bridge 邀请另一个对话参与讨论。每一轮都说清新背景改变了什么，还有什么没定。
2. **确认计划。** 把研究拆成几步，每步写清产物和验收条件。你决定哪些工作交给 AI 独立推进，哪些节点要先看证据。
3. **分步执行。** Codex 核对上次的进展和实际产物，继续下一项已确认的工作。每做完一步就验证结果并留下记录，换个会话也能接上。
4. **关键节点由你判断。** 到约定的节点，AI 给出简短的审阅说明。邮件已配置且获授权时，发一次提醒。需要你决定的步骤先等，其他已授权的工作可以继续。

<a id="start"></a>

## 先从一个项目开始

[单项目 Skill](./skills/iterate-research-project/SKILL.md) 自带[完整模板](./skills/iterate-research-project/assets/project-template/README.md)。可以先直接看[示例项目](./examples/answer-voting/README.md)，无需安装。

在存放仓库的目录里运行下面的命令，需要 Git 和兼容 POSIX 的终端。软链接会跟随本地仓库更新，请保留仓库目录。已有同名安装时先核对来源。[Codex 技能目录](https://developers.openai.com/codex/skills/) · [项目指令说明](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/codex-research-project-skills.git
cd codex-research-project-skills
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

在**你的科研项目目录**里打开 Codex。新建时可请 Codex 用中文初始化模板。手动复制时，将模板中的 `AGENTS.zh-CN.md` 作为新项目的 `AGENTS.md`。已有项目保留原有规则。

```text
用 $iterate-research-project 和我一起想想，让模型答五次再投票值不值得。
先了解我以前试过什么、还有哪些限制。把讨论整理成计划草案，
标出需要我亲自看的地方，先别启动实验。
```

计划确定后，明确这次可以做到哪里。

```text
我确认按计划 v1 做 20 道题的小试。先检查已有结果，再核对两种方法逐题的变化。
审阅材料准备好后，用我已配置的邮件渠道提醒我一次。
扩大样本前等我做决定。
```

<a id="review"></a>

## 到了审阅点，你会看到什么

> **建议先看答案发生变化的五道题，再决定是否扩大实验。** 同样 20 道题，单次回答答对 14 道，投票答对 15 道。投票改对了 3 道，也把原本正确的 2 道改错了。生成的答案从 20 份增加到 100 份。扩大实验已经暂停。是否先检查这五道题？

数字为虚构示例。可以沿着[最初的讨论](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md)、[确认的计划](./examples/answer-voting/5-plan/plan.md)、[结果核对](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md)和[审阅说明及邮件草稿](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md)看完整过程。示例未发送邮件。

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

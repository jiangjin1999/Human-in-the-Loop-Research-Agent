# Contributing

[English](#en) · [简体中文](#zh-cn) · [日本語](#ja) · [Home](README.md)

<a id="en"></a>

## English

A helpful issue describes a research task, what you asked the agent to do, the decision you wanted to keep and the behavior you observed. Use a small fictional example. Contributions in any of the three languages are welcome.

For changes to the workflow, update the relevant skill and template together. Keep single-project use independent. Add a reproducible case to the [behavior checks](tests/forward-tests.md), run the commands below and describe what you verified. Include no real messages, lab records, credentials, private paths or unpublished material.

<a id="zh-cn"></a>

## 简体中文

欢迎用中文、英文或日文提出问题。请用虚构的小例子说明研究任务、你给 AI 的要求、希望自己保留的决定，以及实际发生的情况。

调整流程时，请一起更新相关 Skill 和模板，保持单个项目可以独立使用。补充一个可复现的[行为检查](tests/forward-tests.md)，运行下方命令，说明验证结果。请勿提交真实对话、科研原始记录、凭据、私密路径或未公开材料。

<a id="ja"></a>

## 日本語

日本語、中国語、英語で提案できます。研究の課題、AI への依頼、研究者が自分で判断したかった点、実際の動作を架空の例で説明してください。

手順を変更する場合はスキルとテンプレートを一緒に更新し、一つのプロジェクトだけでも使える状態を保ちます。[動作確認](tests/forward-tests.md)に再現例を追加し、下のコマンドを実行してください。実際の会話、研究記録、認証情報、非公開パスや未発表資料は含めないでください。

## Checks

```sh
python3 -m unittest discover -s tests -v
git diff --check
```

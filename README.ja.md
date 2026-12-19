<div align="center">

# Codex と進める人間主導の研究

**研究者と AI エージェントのためのプロジェクト管理**

研究者が問いと判断の基準を決めます。Codex は計画を一緒に練り、合意した作業を進め、判断が必要な時点で根拠を示します。

[English](./README.md) · [简体中文](./README.zh-CN.md) · **日本語**

[![単一プロジェクト用スキル](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![MIT ライセンス](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![研究者と AI が着想と計画を話し合い、AI が実行と検証を担当し、研究者が根拠を確認して次の方針を決めます。](./assets/research-loop.svg)

[使い方](#start) · [確認例](#review) · [構成](#files) · [ChatGPT Bridge とメール](#tools) · [貢献](#contribute) · [複数プロジェクト](#portfolio)

</div>

## 一つの問いから始める

「同じ問題にモデルが 5 回答えて多数決を取れば、正答率は上がるだろうか」

すでに試した方法や予算の上限があるかもしれません。平均の正答率よりも、それまで正解だった問題を間違えることが気になるかもしれません。実験を設計する前に、対話を通じてこうした背景を整理します。

研究の自動化で、判断と判断の間にある反復作業を減らします。どの手順を任せ、どの結果を確認するかは研究者が決めます。

1. **着想を話し合う。** 今の会話で相談するか、設定済みの ChatGPT Bridge を通じて別の会話から意見を得ます。何が変わり、何が未決かを記録します。
2. **計画に合意する。** 各段階の成果物と受け入れ条件を決めます。AI が自主的に進めてよい作業と、研究者が確認したい点を分けます。
3. **作業を進めて検証する。** Codex は既存の成果を確認し、合意した次の作業を進め、検証の根拠を残します。次の会話でも記録から再開できます。
4. **研究者が判断する。** 指定した時点で短い確認資料を受け取ります。設定と許可があればメールでも通知します。判断に依存する作業だけを保留し、それ以外の合意済み作業は続けられます。

<a id="start"></a>

## 一つのプロジェクトで使う

[単一プロジェクト用スキル](./skills/iterate-research-project/SKILL.md)に[テンプレート](./skills/iterate-research-project/assets/project-template/README.md)が含まれています。まずはインストールせずに[記入例](./examples/answer-voting/README.md)を読めます。

Git と POSIX 互換シェルを使って、リポジトリを置く親ディレクトリから実行します。リンクは手元の変更を反映するのでリポジトリを残してください。同名のスキルがある場合は先に場所を確認します。[スキルの配置](https://developers.openai.com/codex/skills/) · [プロジェクトの指示](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/codex-research-project-skills.git
cd codex-research-project-skills
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

**研究プロジェクトのフォルダ**で Codex を開きます。新規作成時は日本語での初期設定を依頼できます。手動でコピーする場合は `AGENTS.ja.md` を新しいプロジェクトの `AGENTS.md` として使います。既存の指示は維持してください。

```text
$iterate-research-project を使って、5 回の回答で多数決を取る価値があるか
一緒に考えてください。過去の試行と制約について私に聞いてから、
確認したい点を含む計画案を作ってください。まだ実験は始めないでください。
```

計画が固まったら、どこまで進めるかを伝えます。

```text
計画 v1 の 20 問の予備実験を承認します。既存の結果を調べてから、
両手法の正誤を問題ごとに照合してください。資料がそろったら設定済みの
メールで一度知らせてください。問題数を増やす前に私の判断を待ってください。
```

<a id="review"></a>

## 研究者が受け取る確認例

> **まず正誤が変わった 5 問を調べますか。** 同じ 20 問で、1 回の回答では 14 問、多数決では 15 問が正解でした。3 問は改善しましたが、2 問は以前の正解を失いました。回答の生成数は 20 件から 100 件に増えました。次の実験は保留し、まずこの 5 問を確認することを勧めます。

架空の数値です。[最初の相談](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md)、[合意した計画](./examples/answer-voting/5-plan/plan.md)、[集計の検証](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md)、[確認資料とメール案](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md)を順にたどれます。メールの送信は行っていません。

<a id="files"></a>

## ファイルの構成

[日本語版 AGENTS.md](./skills/iterate-research-project/assets/project-template/AGENTS.ja.md)には、計画の相談、質問への回答、判断の依頼、引き継ぎの方針をまとめています。途中経過をすべて読まなくても判断できるようにします。

| 新しいプロジェクトの場所 | 用途 |
| --- | --- |
| [0-projects/](./skills/iterate-research-project/assets/project-template/0-projects/README.md) | 課題、実験、コード、実行記録、根拠 |
| [1-docs/](./skills/iterate-research-project/assets/project-template/1-docs/README.md) | 背景、方法、比較 |
| [2-data/](./skills/iterate-research-project/assets/project-template/2-data/DATA.md) | データの出所、版、利用範囲、品質 |
| [3-paper/](./skills/iterate-research-project/assets/project-template/3-paper/README.md) | 論文草稿、図表、改訂と[文献調査](./skills/iterate-research-project/assets/project-template/3-paper/paper-survey/README.md) |
| [4-skills/](./skills/iterate-research-project/assets/project-template/4-skills/README.md) | 再利用する手順 |
| [5-plan/](./skills/iterate-research-project/assets/project-template/5-plan/README.md) | 全体計画、議論、進捗、研究者による確認 |

[計画](./skills/iterate-research-project/assets/project-template/5-plan/plan.md)には今後の作業と検証条件を、[進捗](./skills/iterate-research-project/assets/project-template/5-plan/progress.md)には実績を新しい順に記録します。[重要な決定](./skills/iterate-research-project/assets/project-template/5-plan/milestones.md)には判断と影響を時系列で追記します。[索引](./skills/iterate-research-project/assets/project-template/5-plan/README.md)から議論と課題別の計画をたどれます。

既存のプロジェクトは現在のパスと計画を維持できます。従来の `_ai/` や文献へのリンクは[互換性の手引き](./skills/iterate-research-project/references/project-iteration-system.md#existing-projects)をご覧ください。

<a id="tools"></a>

## ChatGPT Bridge とメール

[確認手順](./skills/iterate-research-project/references/human-review.md)は普段使っているツールと組み合わせることも、今の会話だけで進めることもできます。

- **ChatGPT Bridge** は別の会話との議論に使います。対象と共有可能な資料を確認します。助言を採用するかは研究者が判断します。
- **メール** は実行中に指定の確認時点に達すると通知します。宛先は非公開で設定し、通知する条件を承認します。送信結果が不明な場合は再送前に記録を確認します。接続がなければ下書きを残し、元のタスクで確認を求めます。

インストールだけで常駐監視は始まりません。認証情報、非公開の会話 ID、宛先は共有記録に含めないでください。

<a id="contribute"></a>

## 貢献

[貢献の手引き](./CONTRIBUTING.md#ja) · [動作確認](./tests/forward-tests.md) · [MIT ライセンス](./LICENSE)

<a id="portfolio"></a>

## 補足 · 複数のプロジェクトを扱う場合

共通の台帳、データ目録やダッシュボードが必要になったら [manage-research-portfolio](./skills/manage-research-portfolio/SKILL.md) を追加できます。[架空の推論研究ポートフォリオ](./examples/llm-reasoning-portfolio/reasoning-overview/README.md)に設定とプレビューの手順があります。

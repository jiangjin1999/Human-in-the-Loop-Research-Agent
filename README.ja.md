<div align="center">

# AgileResearch

**研究者が主導し、AI エージェントと実験を重ねるアジャイルな研究**

研究者が着想を持ち寄り、AI と問いを絞って計画を決めます。Codex は実験を進め、研究者が指定した時点で判断に必要な根拠を示します。

[English](./README.md) · [简体中文](./README.zh-CN.md) · **日本語**

[![単一プロジェクト用スキル](https://img.shields.io/badge/Codex-research_skill-22665a)](./skills/iterate-research-project/SKILL.md) [![MIT ライセンス](https://img.shields.io/badge/license-MIT-335a94)](./LICENSE)

![着想を話し合い、先行研究を調べ、実験設定、手法、主要実験を決めます。設計に問題があれば計画に戻り、改訂版の承認後に検証を再開します。](./assets/research-loop.svg)

[研究の全体像](./examples/answer-voting/5-plan/overview.html?lang=ja) · [使い方](#start) · [確認例](#review) · [構成](#files) · [ChatGPT Bridge とメール](#tools) · [貢献](#contribute) · [複数プロジェクト](#portfolio)

</div>

## 着想から初期検証まで

「同じ問題にモデルが 5 回答えて多数決を取れば、正答率は上がるだろうか」

話してみると、気になるのは、もともと正解だった問題が多数決でどれほど不正解になるかでした。この違いで、調べる先行研究も実験で示す結果も変わります。

1. **問いを確定する。** この会話や ChatGPT Bridge で相談を重ねます。仮の問いが決まると、Codex は過去の試行と公開研究を自ら調べ、共通点、相違点、調査の限界を[文献調査](./examples/answer-voting/3-paper/paper-survey/README.md)に残します。違いが曖昧なら研究者が根拠を見て判断し、研究の貢献や追試の意義を確認します。
2. **今回の計画に合意する。** [計画](./skills/iterate-research-project/assets/project-template/5-plan/plan.md) に**実験設定、手法、主要実験**をまとめます。データ、ベースライン、指標、予算に不確かな点があれば、小実験で確かめます。設定と手法を交互に検証できます。費用、中止条件、結果に応じた判断を決め、主要実験の前に設定の版と実行範囲を確認します。
3. **実験と検証を進める。** Codex は承認された範囲で作業し、指定の時点で根拠を示します。許可があればメールで一度通知します。小実験で除外できた手法と未決の点を整理し、選択が必要なときや設計に問題があれば**第 2 段階に戻り**、改訂版の承認後に影響のある手順から再開します。

手法が計画どおりに実装され、主要な結果がすべて検証され、必要な確認が済めば初期検証は完了です。結果が仮説を支持するかは別に報告します。

**第 4 段階の追加分析**と**第 5 段階の論文執筆**は今後の課題です。

<a id="start"></a>

## 一つのプロジェクトで使う

[単一プロジェクト用スキル](./skills/iterate-research-project/SKILL.md)に[テンプレート](./skills/iterate-research-project/assets/project-template/README.md)が含まれています。まずはインストールせずに[記入例](./examples/answer-voting/README.md)を読めます。

Git と POSIX 互換シェルを使って、リポジトリを置く親ディレクトリから実行します。リンクは手元の変更を反映するのでリポジトリを残してください。同名のスキルがある場合は先に場所を確認します。[スキルの配置](https://developers.openai.com/codex/skills/) · [プロジェクトの指示](https://developers.openai.com/codex/guides/agents-md/)

```bash
git clone https://github.com/jiangjin1999/codex-research-project-skills.git AgileResearch
cd AgileResearch
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/iterate-research-project" && \
  ln -s "$PWD/skills/iterate-research-project" "$HOME/.agents/skills/iterate-research-project"
```

**研究プロジェクトのフォルダ**で Codex を開きます。新規作成時は日本語での初期設定を依頼できます。手動でコピーする場合は `AGENTS.ja.md` を新しいプロジェクトの `AGENTS.md` として使います。既存の指示は維持してください。

```text
$iterate-research-project を使い、5 回の回答で多数決を取る価値があるか一緒に考えてください。
問いを整理し、先行研究を調べ、何が分かりそうか相談しましょう。
問いが決まったら、候補の違いをすぐに確かめられる小実験と、主要実験の大枠を提案してください。
```

手法を決める前に、一回分の小実験だけを承認することもできます。

```text
架空の投票列を 4 つ用意し、順番だけを変えて 2 つの規則を比べてください。
まだ正解を見ず、20 問の採点も保留してください。結果を見てから手法を決めましょう。
```

<a id="review"></a>

## 全体像を見ながら相談する

[記入例のページ](./examples/answer-voting/5-plan/overview.html?lang=ja)を手元で開きます。**I** は研究の問い、**P** は計画と選択、**E** は試行と結果です。破線の矢印は、結果を受けて計画に戻った箇所を示します。

**手法のツリー**で、研究の問いから検証までの各方針（**R**）を見渡せます。AI はデータ、使える資源、試行結果に応じて、方針ごとに工程（**M**）を組み立てます。工程を開くと過去の試行が分かります。例では同じ順序の検証（**E2**）で **R1** を見送り、**R2** で採点に進みます。**計画と実験**では判断の経緯をたどれます。

**全体像から入り、聞かれた部分を掘り下げます。** 「投票には価値があった？」という問いには、例題 20 問で 3 問を正解に変え、2 問を不正解に変えたと答えます。回答数は 5 倍で、正解は差し引き 1 問増えました。「なぜ正解が不正解になるの？」と聞かれたら、13 問目を見ます。単独の回答は正解の A でした。投票は 2 票、2 票、1 票に割れて 3 票に届かず、無回答として不正解になりました。

間が空いたら、研究の目的と前回の決定から現在の状況までを短く振り返ります。関連する実験設定はまとめて確認できます。手法の選択に迷うときは、一度に一つの論点を取り上げます。

> 「E2 に戻って、票の順序が手法の選択に影響した理由を教えてください。」

E2 を選び、**この項目を相談**を押すと短い相談文を編集できます。表や前後の判断が必要なら**根拠を追加**を選びます。会話で番号を直接指定することもできます。Codex は元の資料に決定を記録してから、[目次](./examples/answer-voting/5-plan/README.md)を基に[ページを更新](./skills/iterate-research-project/references/research-overview.md)します。オフラインで利用できます。

### 比較が成立するかを確かめる

[投票の例](./examples/answer-voting/5-plan/README.md)では、**E1 · 実験設定 S1** で全問を採点できるか調べ、同票時の規則が決まっていないことに気づきます。**E2 · 手法の検証 S1** で架空の票を使って二つの規則を比較します。研究者が無回答を不正解とすることを承認した後、**E3 · 主要実験 S2** で元の 20 問を採点します。変わったのは採点規則だけなので、元の票を再利用できます。

[設定を変える](./skills/iterate-research-project/references/human-review.md#testing-an-experimental-setting)たびに、既存のベースラインと結果について、比較可能か、再集計や再実行が必要か、別に報告するかを示します。

### 小実験で手法を選ぶ

> **1 問で最多票が同数になりました。** 同数の選択肢のうち先に出たものを選ぶと、必ず答えられますが順番に左右されるかもしれません。3 票以上を条件にすると無回答が生じます。採点を保留し、まず架空の 4 つの投票列で順番の影響を調べてよいですか。

| 票数を固定して順番だけ変更 | 同数なら先に出た方を選ぶ | 3 票以上で確定 |
| --- | --- | --- |
| A A B B C → B B A A C | A から B に変化 | どちらも無回答 |
| A A A B B → B B A A A | どちらも A | どちらも A |

**最初の規則は順番に左右されます。** 各票の重みを同じにするなら、この候補は除外できます。正答率を調べるには正解との照合が必要です。

この架空の例では、研究者が 3 票以上の規則を承認し、無回答を不正解に数えました。元の 20 問では、1 回の回答で 14 問、多数決で 15 問が正解でした。3 問が改善し、2 問が悪化しました。小実験の 4 列は別に扱います。メールは送っていません。

[相談と問いの確定](./examples/answer-voting/5-plan/reviews/2026-07-01__idea.md) → [採点の保留とメール案](./examples/answer-voting/5-plan/reviews/2026-07-02__split-vote.md) → [改訂計画](./examples/answer-voting/5-plan/plan.md) → [結果の検証](./examples/answer-voting/0-projects/2026-07-02__pilot/README.md) → [初期検証の結論](./examples/answer-voting/5-plan/reviews/2026-07-03__pilot.md)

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

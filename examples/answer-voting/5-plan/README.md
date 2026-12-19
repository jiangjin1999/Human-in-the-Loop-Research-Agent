# Research plan and reviews

[Project](../README.md) · [Plan](plan.md) · [Latest progress](progress.md) · [Decisions](milestones.md)

[Research overview](overview.html) · [中文总览](overview.html?lang=zh-CN) · [日本語](overview.html?lang=ja)

<!-- overview en E3 -->

## Is voting on five answers worth it?

On 20 illustrative questions, voting fixed three mistakes and introduced two. One extra correct answer took five times as many responses.

### I1 · Count gains and losses separately

*2026-07-01 · - · Agreed*

Earlier work covers voting. We want to see what changes on our own questions.

- Five responses per question is the limit. An average can hide newly introduced mistakes.
- The researcher chose a local comparison of a known method.

> Which changes would affect the decision to use voting?

[Discussion](reviews/2026-07-01__idea.md) [Prior work](../3-paper/paper-survey/README.md)

### P1 · Compare the same 20 questions

*2026-07-01 · I1 · v1 agreed*

One answer against a vote of five.

- Record paired outcomes and count both gains and regressions.
- Check for a unique winner first. Keep the key closed if the rule is unclear.

> Do five votes always give a unique winner?

[Original plan](reviews/2026-07-01__idea.md#plan-v1)

### E1 · A split vote on Q13

*2026-07-02 · P1 · Paused · Setting S1*

Two votes for A, two for B and one for C.

- The plan assumed a single winner. One of the 20 vote lists has two leaders.
- Keep all answers. Leave the key closed and pause scoring until a rule is agreed.

| Choice | A | B | C |
| --- | --- | --- | --- |
| Votes | 2 | 2 | 1 |

> Should voting always return a label or allow abstentions?

[Review note](reviews/2026-07-02__split-vote.md) [Votes](../0-projects/2026-07-02__pilot/answers.csv)

### P2 · Vary only the order

*2026-07-02 · E1 · Pilot only*

Try two rules on four invented lists.

- Take the earliest tied leader or require three votes and otherwise abstain.
- Test a split and a majority in two orders each. Reject order dependence. Keep both if the test cannot distinguish them. Main scoring waits.

> Can these four lists reveal an order effect?

[Small test](reviews/2026-07-02__split-vote.md#confirm-one-small-test)

### E2 · Order changed the winner

*2026-07-02 · P2 · Checked · Method S1*

Same split, different winner under the first rule.

- Hold counts fixed and swap the order. A clear majority checks that both methods pick the winner.
- The first rule depends on order. The three-vote rule passed this check. Accuracy is still unknown.

| Split | First tied | Three votes |
| --- | --- | --- |
| 2 / 2 / 1 | A → B | Abstain twice |
| 3 / 2 | Both A | Both A |

> Is order independence worth occasionally abstaining?

[Comparison](reviews/2026-07-02__split-vote.md#compare-the-candidates) [Four lists](../0-projects/2026-07-02__pilot/order-check.csv)

### P3 · Require three votes

*2026-07-02 · E2 · v2 agreed*

Keep all 20 and score abstentions as incorrect.

- The researcher chose a strict majority. Count abstentions separately and keep the denominator fixed.
- Recheck the original votes before opening the key. Leave the four pilot lists out of the main results.

> Why keep unanswered questions in the denominator?

[Decision](reviews/2026-07-02__split-vote.md#confirm-the-main-experiment) [Revised plan](plan.md)

### E3 · Check all 20 pairs

*2026-07-03 · P3 · Reviewed · Main S2*

Voting got one more right and introduced two errors.

- Three answers improved and two got worse. One loss was a split vote and the other a wrong majority.
- The researcher accepted the local comparison. It cannot establish a general benefit. No expansion was authorized.

| Method | Correct | Responses |
| --- | --- | --- |
| Single | 14 / 20 | 20 |
| Vote | 15 / 20 | 100 |

> Is one more correct answer worth 80 extra responses?

[Paired results](../0-projects/2026-07-02__pilot/README.md) [Review](reviews/2026-07-03__pilot.md)

<!-- /overview -->

<!-- routes en M3 -->
- R1 · I1 · Break ties by position · Ruled out · P2, E2
  Count the five votes and take the first tied leader. This always gives an answer, but moving one vote can change it.
  > Why did order dependence rule this out?

- M1 · R1 · Check a reordered split · Failed · P2, E2
  The winner changed from A to B with the same counts. A clear majority stayed unchanged.
  > What did the clear majority check?

- R2 · I1 · Require a majority · Adopted for 20 questions · P2, P3, E3
  Require three votes, allow an abstention and score every question. This route keeps the denominator fixed.
  > When is an abstention acceptable?

- M2 · R2 · Check that order has no effect · Checked · P2, E2
  Both orders of the split gave no answer. Both orders of the control picked A.
  > What can this small check tell us about accuracy?

- M3 · R2 · Evaluate all 20 pairs · Reviewed · P3, E3
  Use the original labels and report both gains and losses. An unanswered vote counts as wrong.
  > Does the net gain justify five answers per question?

- M4 · M3 · Account for the split · One abstention · P1, E1, E3
  Q13 had no unique leader. It stayed in the comparison under the revised rule.
  > How would dropping Q13 change the denominator?
<!-- /routes -->

<details>
<summary>简体中文</summary>

<!-- overview zh-CN E3 -->

## 让模型答五次再投票，值得吗？

在 20 道示例题上，投票改对了 3 道，也把 2 道改错。多答对 1 道，使用的答案数是原来的 5 倍。

### I1 · 投票能纠正多少错误，又会引入多少新错误？

*2026-07-01 · - · 已定题*

已有研究探索过多次采样。我们关心固定预算下逐题的得失。

- 每题最多生成五个答案。只比较平均正确率，可能漏掉本来答对却被改错的题。
- 已有工作覆盖了投票思路。研究者决定只做这组题的对照，不主张提出了新方法。

> 哪些变化会影响我们是否采用投票？

[定题讨论](reviews/2026-07-01__idea.md) [已有工作](../3-paper/paper-survey/README.md)

### P1 · 20 道题，两种答法

*2026-07-01 · I1 · v1 已确认*

每题单答一次，另取五个答案投票。

- 在同一批 20 道题上比较。逐题记录两种方法的正误，分别统计改对和改错的题数。
- 先检查是否都能选出唯一答案。出现歧义就暂停，未解决前不打开标准答案。

> 五张选票一定能选出唯一答案吗？

[原计划 v1](reviews/2026-07-01__idea.md#plan-v1)

### E1 · 第 13 题遇到平票

*2026-07-02 · P1 · 暂停计分 · Setting S1*

A、B 各得两票，C 得一票。

- 核对 20 组投票时发现，原方案假设最高票只有一个选项。
- 保留全部选票，先讨论处理规则。此时没有打开答案，也没有给两种方法打分。

| 选项 | A | B | C |
| --- | --- | --- | --- |
| 得票 | 2 | 2 | 1 |

> 平票时必须给出答案，还是允许未答？

[暂停记录](reviews/2026-07-02__split-vote.md) [原始选票](../0-projects/2026-07-02__pilot/answers.csv)

### P2 · 只改变选票顺序

*2026-07-02 · E1 · 小试获批*

先用四组虚构选票比较两种规则。

- 规则一在并列时取最早出现的选项。规则二要求至少三票，否则未答。
- 一组平票、一组多数票，各试两种顺序。只要顺序改变答案，就排除该规则。若无法区分则保留两者，主实验仍暂停。

> 这四组输入够判断顺序有没有影响吗？

[小试计划](reviews/2026-07-02__split-vote.md#confirm-one-small-test)

### E2 · 调换顺序，答案变了

*2026-07-02 · P2 · 已核验 · Method S1*

票数不变，答案却从 A 变成 B。

- 只调换 A 和 B 的顺序。有三票支持同一个答案时，两种规则都能选出它。
- 并列时取最先出现的答案，会受顺序影响，因此排除这条规则。三票规则通过了顺序检查，准确率还没有比较。

| 票型 | 平票取先出现的选项 | 至少三票 |
| --- | --- | --- |
| 2 / 2 / 1 | A → B | 均未答 |
| 3 / 2 | 均选 A | 均选 A |

> 如果要求结果不受顺序影响，能接受有些题不作答吗？

[小试结果](reviews/2026-07-02__split-vote.md#compare-the-candidates) [四组选票](../0-projects/2026-07-02__pilot/order-check.csv)

### P3 · 三票才作答，未答计错

*2026-07-02 · E2 · v2 已确认*

保留全部 20 道题，另记未答数量。

- 研究者采纳三票规则。未答不删题，避免两个方法的分母不同。
- 复用已收齐的选票，从投票规则检查继续。通过后才看答案，四组小试不进入正式结果。

> 为什么未答也要保留在分母里？

[确认记录](reviews/2026-07-02__split-vote.md#confirm-the-main-experiment) [新版计划](plan.md)

### E3 · 核对 20 道题的得失

*2026-07-03 · P3 · 初步验证完成 · Main S2*

投票多答对 1 道，但引入了 2 个新错误。

- 两种方法各核对 20 道题。3 道由错转对，2 道由对转错，其中 1 道未答，1 道多数票选错。
- 研究者接受本次对照。样本很小，不能据此断言投票普遍更好。未批准扩样。

| 方法 | 正确 | 使用答案 |
| --- | --- | --- |
| 单次回答 | 14 / 20 | 20 份 |
| 五次投票 | 15 / 20 | 100 份 |

> 多用 80 个答案换来多答对 1 道，值不值得？

[逐题结果](../0-projects/2026-07-02__pilot/README.md) [验收记录](reviews/2026-07-03__pilot.md)

<!-- /overview -->

<!-- routes zh-CN M3 -->
- R1 · I1 · 并列时按出现顺序选择 · 已排除 · P2, E2
  统计五票，并列时选最先出现的答案。每题都有回答，但同样的票数可能选出不同答案。
  > 为什么顺序会影响这条路线的取舍？

- M1 · R1 · 交换平票选项的顺序 · 未通过 · P2, E2
  票数相同，胜者从 A 变成 B。有明确多数时，交换顺序不影响结果。
  > 有明确多数的例子起什么作用？

- R2 · I1 · 至少三票才作答 · 限本次 20 题 · P2, P3, E3
  五票中至少三票一致才作答。未答计错，全部问题都保留。
  > 什么情况下可以接受未答？

- M2 · R2 · 核对顺序是否影响结果 · 已核验 · P2, E2
  平票的两种顺序都未作答，有明确多数时两次均选 A。
  > 这次小试能否说明准确率提高？

- M3 · R2 · 核对全部 20 题的得失 · 已审阅 · P3, E3
  复用原答案，分别看改对和改错的题目。未答仍计入分母。
  > 每题回答五次，换来净多答对一题，值得吗？

- M4 · M3 · 单独核对平票题 · 一题未答 · P1, E1, E3
  第 13 题没有唯一胜者。按照修订后的计分规则，这题仍留在比较里。
  > 如果删掉这道题，分母会怎样变化？
<!-- /routes -->

</details>

<details>
<summary>日本語</summary>

<!-- overview ja E3 -->

## 5 回の回答で多数決を取る価値はあるか

架空の 20 問で、3 問が改善し 2 問が悪化しました。正解は 1 問増え、回答数は 5 倍になりました。

### I1 · 改善と悪化を別々に数える

*2026-07-01 · - · 確定*

既存の投票手法を手元の問題で確かめます。

- 上限は 1 問につき 5 回です。平均では新たな誤りを見落とす可能性があります。
- 先行研究を確認し、手法の新規性は主張せず、手元で比較する方針に合意しました。

> どの変化が投票を採用する判断に影響しますか。

[相談](reviews/2026-07-01__idea.md) [先行研究](../3-paper/paper-survey/README.md)

### P1 · 同じ 20 問で比べる

*2026-07-01 · I1 · v1 承認*

1 回の回答と 5 票の結果を比較します。

- 各問で正誤を記録し、改善と悪化を数えます。
- まず答えが一つに決まるか確認し、曖昧な場合は正解を伏せたまま止めます。

> 5 票で必ず答えが一つに決まりますか。

[当初の計画](reviews/2026-07-01__idea.md#plan-v1)

### E1 · 13 問目で最多票が同数

*2026-07-02 · P1 · 採点保留 · Setting S1*

A と B が各 2 票、C が 1 票でした。

- 当初の計画では最多票の選択肢が一つに決まると想定していました。
- 全回答を保存し、正解の確認と採点を保留しました。

| 選択肢 | A | B | C |
| --- | --- | --- | --- |
| 票数 | 2 | 2 | 1 |

> 必ず答えを出すべきですか。無回答も認めますか。

[記録](reviews/2026-07-02__split-vote.md) [投票列](../0-projects/2026-07-02__pilot/answers.csv)

### P2 · 順番だけを変える

*2026-07-02 · E1 · 小実験のみ*

架空の 4 列で規則を比べます。

- 同数なら先に出た方を選ぶ規則と、3 票未満なら無回答とする規則を試します。
- 同数と過半数の各例で順番を変え、答えが変わる規則を除きます。区別できなければ両方残し、採点は保留します。

> この 4 列で順番の影響が分かりますか。

[小実験の計画](reviews/2026-07-02__split-vote.md#confirm-one-small-test)

### E2 · 順番で答えが変わった

*2026-07-02 · P2 · 確認済み · Method S1*

票数は同じでも選択が A から B に変わりました。

- 票数を固定し順番を交換します。過半数が明らかな例でも確かめました。
- 先に出た方を採る規則を除きます。3 票以上の規則はこの確認を通りました。正答率はまだ不明です。

| 票数 | 先に出た方 | 3 票以上 |
| --- | --- | --- |
| 2 / 2 / 1 | A → B | 共に無回答 |
| 3 / 2 | 共に A | 共に A |

> 無回答が生じても順番に依存しない方がよいですか。

[比較結果](reviews/2026-07-02__split-vote.md#compare-the-candidates) [4 つの投票列](../0-projects/2026-07-02__pilot/order-check.csv)

### P3 · 3 票以上で確定

*2026-07-02 · E2 · v2 承認*

全 20 問を残し無回答は不正解とします。

- 研究者は過半数の規則を選びました。無回答は別に数え、分母を揃えます。
- 元の投票を再確認してから正解を照合します。小実験の 4 列は集計から外します。

> 無回答も分母に含める理由は何ですか。

[決定](reviews/2026-07-02__split-vote.md#confirm-the-main-experiment) [改訂計画](plan.md)

### E3 · 20 問の変化を確認

*2026-07-03 · P3 · 初期検証完了 · Main S2*

正解が 1 問増え、新たな誤りは 2 問でした。

- 3 問が改善しました。悪化した 2 問は無回答と多数決による誤答が 1 問ずつでした。
- 研究者は今回の比較を承認しました。一般的な効果は不明で、拡大の承認はありません。

| 手法 | 正解 | 回答数 |
| --- | --- | --- |
| 1 回 | 14 / 20 | 20 |
| 多数決 | 15 / 20 | 100 |

> 正解 1 問を増やすために回答を 80 回増やす価値はありますか。

[問ごとの結果](../0-projects/2026-07-02__pilot/README.md) [確認記録](reviews/2026-07-03__pilot.md)

<!-- /overview -->

<!-- routes ja M3 -->
- R1 · I1 · 同票なら先に現れた答えを採用 · 不採用 · P2, E2
  5 票を集計し、同票なら先の答えを選ぶ。必ず答えは出るが、票数が同じでも順序で結果が変わる。
  > 順序への依存が問題になるのはなぜですか。

- M1 · R1 · 同票の並び順を変える · 未達 · P2, E2
  票数は同じでも A から B に変わった。過半数のある例は変わらなかった。
  > 過半数のある例は何の確認に役立ちましたか。

- R2 · I1 · 3 票以上で回答する · 20 問で採用 · P2, P3, E3
  5 票のうち 3 票以上が一致したら回答する。無回答は不正解とし、全問を残す。
  > どのような場合に無回答を許容できますか。

- M2 · R2 · 順序の影響を確認する · 検証済み · P2, E2
  同票ではどちらの順序でも無回答になり、過半数のある例ではどちらも A だった。
  > この小実験で正解率の改善を判断できますか。

- M3 · R2 · 全 20 問で改善と悪化を確認する · 確認済み · P3, E3
  元の回答を再利用し、改善と悪化を分けて数えた。無回答も分母に含めた。
  > 各問に 5 回答えて正解が 1 問増えることに価値はありますか。

- M4 · M3 · 同票の問題を個別に見る · 無回答 1 問 · P1, E1, E3
  第 13 問は首位が並んだ。改訂した採点規則で比較に残した。
  > この問題を外すと分母はどう変わりますか。
<!-- /routes -->

</details>

# Project research overview

Open `5-plan/overview.html` locally. Select a question, plan or experiment to see the decision, evidence, related nodes and discussion prompt. Use **Discuss this node** to prepare an editable local brief. The draft starts with the project, where the discussion stands, the selected finding and one question. **Add details** appends the evidence, table and neighboring decisions when needed, preserving your edits. The brief asks for the big picture when a question is broad, a direct answer when it is specific and a short example to make the reasoning clear. Copying or opening a brief sends nothing and approves nothing.

## Use the same references in conversation

Start with the answer in ordinary language. [Restore context briefly](human-review.md#how-much-context-to-give) after a gap, then address only the choice at hand. A historical node can be discussed without reopening its decision. When a detail matters, cite the node and the decision it affects. For example, “E2 showed that switching the order changed the winner. P3 therefore required three votes. This tells us about stability. E3 measures accuracy.” Use the title with the ID, and a link such as `5-plan/overview.html#E2`. A plain ID in another project may mean something different.

When discussing a past node, name the current decision as well. Use the researcher's language and ask one question about the actual choice. If a reply changes an agreed setting or method, record the decision in the review and plan before taking action. Treat a copied question, external critique or discussion of a historical choice as discussion. Follow the [review procedure](human-review.md) for notification and authority.

## Record the path

Use the [plan index](../assets/project-template/5-plan/README.md) to summarize the existing records. Add a node when the question, choice, attempted comparison or result materially changes. Keep routine updates in progress. Update the study, plan, reviews, progress and decisions where relevant **first**. Link the specific evidence. Keep each summary short enough to compare with its neighbors.

- **I** records a question, the closest related work and the difference under consideration. Include the researcher's judgment or what remains open.
- **P** records a plan, proposed choice or revision. State candidate methods, the small test or main comparison, the approved scope, what waits and what each outcome would change. Distinguish a proposal from approval.
- **E** records a real attempt under one P. State what was tried, how it was checked, the result and the next decision. Keep failed, negative and inconclusive results. A plan can have multiple attempts.

Keep IDs stable. Never recycle IDs or replace an unsuccessful attempt with a later success. When E1 changes the design, add P2 with E1 as its parent. A pilot can lead to several surviving options. Record exactly what remains undecided. If two experiments inform P3, list both as parents. The page draws adjacent transitions and lists all relationships in the detail. Use the current ID to indicate where discussion or work should resume, even if newer records exist.

## What did the attempt test?

Keep the same E number. For a new experimental attempt add a fourth field to its italic line. Choose the purpose from the question the attempt addressed, independently of whether it passed.

| Field | Purpose |
| --- | --- |
| `Setting S1` | Check whether the task, data, baseline, metric or budget permits a valid comparison. |
| `Method S1` | Test a candidate mechanism or implementation under those conditions. |
| `Main S2` | Evaluate the agreed claim under the confirmed setting. Keep failed main runs visible. |

The optional suffix is a study's setting identifier, independent of its plan version. Use `Setting S1/S2` to compare two settings, or just `Setting` when the version is unknown. Keep the status separate. Record the decision, identifying versions and effects on old baselines in the linked plan. A type or version on a card never authorizes work. Old three-field lines, reviews and administrative records can stay untyped. Use the same codes across translations. The view translates the labels and includes them in discussion briefs.

## Index format

Use one block in the project's language in `5-plan/README.md`. A blank project has a title, one-line description and `-` as the current ID. Replace that with the first actual node when the question is recorded. In the following fictional example the linked projects use the template's standard paths.

```markdown
<!-- overview en E1 -->
## How should we measure typical response time?

One stall ruled out the mean. Two methods are still viable.

### I1 · Agree on the goal

*2026-07-01 · - · Agreed*

One stall in ten should be tolerable.

- Earlier monitoring used the mean.
- The researcher also wants to detect consistently slow responses.

> Which cases should count as too slow?

[Prior work](../3-paper/paper-survey/README.md)

### P1 · Compare three measures

*2026-07-01 · I1 · Pilot approved*

Compare the mean, median and mean of the fastest nine responses.

- Use the same inputs for all three. Check a 200 ms threshold.
- Approve only three invented groups of ten responses.

> Can we eliminate a measure without reading production logs?

[Plan](plan.md)

### E1 · One exceptional delay

*2026-07-02 · P1 · Awaiting review · Method S1*

The mean crossed 200 ms with one stall.

- Nine responses took 100 ms and one took 1,900 ms.
- Both remaining methods return 100 ms. They disagree if a second response stalls.

| Measure | One stall | Two stalls |
| --- | --- | --- |
| Median | 100 ms | 100 ms |
| Fastest nine | 100 ms | 300 ms |

> Should two stalls in ten count as too slow?

[Result](progress.md)
<!-- /overview -->
```

The opening marker contains the language (`en`, `zh-CN` or `ja`) and current ID. Give the project a level-two heading and a single-line takeaway. For each node use a level-three heading with `ID · title`, then an italic line with `date · parents · status`. Experiment lines may append ` · purpose` or ` · purpose S1`. List earlier parent IDs separated by commas. Only an initial question has no parent (`-`). A plan follows a question, plan or experiment. Each experiment names the plan that authorized it.

Write one sentence for the map, two single-line bullets for context and consequence, an optional short Markdown table with two to four columns, one quoted discussion question and a line of space-separated Markdown links. The links must resolve inside the project, relative to the index. Use a safe summary for restricted evidence. The renderer checks file paths and embeds only the index text. It never reads the linked files. Optional translations repeat the block with matching IDs, dates, parents, experiment purposes, setting IDs, evidence paths and current ID.

## Method tree

Start at the research question. Propose a complete way to answer it for each distinct mechanism. One route may suffice. Use evidence, available inputs, cost and dependencies to choose the steps for each route. A simulation might need calibration and a stress test. A direct measurement may need only a paired check. Describe each step's inputs, operation, output, acceptance check and what to do if it fails in the plan. Subdivide only where a separate test, dependency or decision matters. Order siblings in working order. Link shared prerequisites in the plan.

Give each route an **R** number under its **I** and each step an **M** number under a route or another step. Keep IDs stable when wording changes. A retry of the same step gets a fresh **E** when it is a new experiment. Link all attempts, including failed ones, to that step. A resumed run keeps its ID. A new mechanism gets its own route. When a test informs two branches, link both to the same E. A change in design still goes through a new P and the agreed review. Keep the earlier choice and its reason visible.

Append a separate block after the overview in the same index once there is a method to describe. This example develops the response-time question above.

```text
<!-- routes en M3 -->
- R1 · I1 · Average all ten responses · Ruled out · P1, E1
  Compare the mean with 200 ms. A single tolerable stall triggers an alarm.
  > Why did one stall rule this out?

- M1 · R1 · Check one exception · Failed · E1
  The mean rose to 280 ms when only one response was slow.
  > Did the mean track typical experience?

- R2 · I1 · Use the median · Candidate · P1, E1
  Compare the middle pair with 200 ms to detect sustained delays.
  > What fraction of slow responses should trigger an alarm?

- M2 · R2 · Check sensitivity to delays · Open · P1, E1
  The median remains 100 ms in both examples.
  > How many exceptions can we tolerate?

- R3 · I1 · Drop the slowest response · Candidate · P1, E1
  Compare the mean of the remaining nine with 200 ms.
  > Is dropping one response justified?

- M3 · R3 · Test a second stall · Awaiting review · E1
  The trimmed mean reaches 300 ms with two stalls while the median stays at 100 ms.
  > Should two stalls in ten count as too slow?
<!-- /routes -->
```

Each entry has three lines. List the stable ID, earlier parent, title, status and comma-separated P or E references on the first line. A title may include a spaced middle dot, as in `Baseline · first pass`. Keep the status in one field. Follow with a short summary and a single quoted discussion question. List a parent before its children. For a planned step link its P until there is a real attempt. Translations share the same structure, references and focus.

The opening marker sets the language and which R or M to expand on entry. Use `-` to open **Plans & tests** instead. The current I/P/E stays independent of the selected branch. A link ending in `#M3` opens that step directly. Change views to follow the original evidence or return to the method. Without a routes block the original overview works unchanged.

## Refresh and check

Run the bundled [renderer](../scripts/build_overview.py) from the installed skill directory. Pass the project root, including when working from a different directory.

```bash
python3 scripts/build_overview.py /path/to/project
python3 scripts/build_overview.py /path/to/project --check
```

Use the generated page directly from disk. No server or network connection is needed. Verify that the current node matches the actual decision, the preceding steps are connected and the evidence is appropriate. The check catches stale generated output and invalid references. It cannot establish that a summary is accurate.

For an existing project, preserve the established plan and any legacy board. When adding the overview, put the block in the existing `5-plan/README.md` index without replacing its other content. If an existing page already occupies the target, preserve it and resolve the conflict before writing. Do not add this private working view to a public dashboard. An external discussion requires separate authorization for the material and destination.

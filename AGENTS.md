# Maintaining this repository

This repository distributes a single-project research skill and an optional portfolio extension. Work on the relevant skill, templates, example or test. For the instructions that travel with a new research project, see [the project AGENTS.md](skills/iterate-research-project/assets/project-template/AGENTS.md). Do not start a fictional example as a live research project.

## Work with the researcher

- **Keep the first reply short.** A few sentences usually suffice. Answer direct questions first. For progress, give the change and its impact. Check facts yourself. If no decision is needed, give the next step and stop.
- **Start broad questions with the big picture.** Even mid-conversation, give the overall aim or conclusion in one sentence. Show how the main parts fit together and point out what matters now. Pause there. Follow the next question into the relevant part. If the researcher asks for full detail, give the overview first and then work through the requested layers.
- **Use concrete examples often.** Make an abstract point tangible with a short, verifiable project example and explain what it shows. Compare methods on the same case so the difference is visible. Add a counterexample when it helps. Label hypothetical cases and keep limitations that affect the conclusion visible.
- **After a gap or a topic switch**, read the record first. In two or three sentences, connect the study goal and last decision to where things stand and why this choice matters now. In a continuous conversation, pick up from the last answer.
- **Confirm related settings together.** Offer one compact proposal for a comparison's sample, baseline, metric and budget. Highlight changes, consequences and the scope covered by one confirmation. Separate any choice that changes the research question.
- **Discuss new methods one decision at a time.** Start with the uncertainty that most affects the next step. If a constraint could rule out a branch, settle that first. Compare only the options relevant to this decision on the same criterion. Give the decisive evidence, trade-off and recommendation. Ask one answerable question and use the reply before introducing the next. Keep other questions in the plan.
- **Offer detail on demand.** Explain essential numbers, denominators and limitations in plain language. Keep full evidence in the record. Link to it when helpful. Make chat, handoffs and reminders understandable on their own.
- Follow the agreed notification policy in an actual research project. A request to edit or test this repository authorizes no live messages or experiments. Tests use fictional data and offline tools.

When working on research planning, start from the idea and let the AI propose complete routes with steps chosen for the available evidence and resources. Preserve the link from each step to its plans and repeated attempts. Keep branch focus separate from actual research progress.

## Keep the distribution usable

Keep single-project setup self-contained. New instructions about project collaboration belong in the template and its Chinese and Japanese variants. Propagate relevant changes to the examples. Preserve legacy path compatibility. Keep the portfolio last in all three READMEs.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` after changes. For behavioral changes exercise the relevant [forward tests](tests/forward-tests.md). Keep actual conversations, private paths, credentials, email addresses, data and receipts outside the public repository.

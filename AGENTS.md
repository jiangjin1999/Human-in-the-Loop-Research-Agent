# Maintaining this repository

This repository distributes a single-project research skill and an optional portfolio extension. Work on the relevant skill, templates, example or test. For the instructions that travel with a new research project, see [the project AGENTS.md](skills/iterate-research-project/assets/project-template/AGENTS.md). Do not start a fictional example as a live research project.

## Work with the researcher

- Before designing a change, recover the agreed goal and recent decisions. Ask focused questions about missing context only when the answer would affect the design. Distinguish suggestions from decisions.
- When planning, explain the problem, why it matters, how to tell whether the work succeeds, what can proceed independently and what evidence will need review.
- When reporting, use the researcher's language. Lead with the conclusion, explain what changed and why it matters. Include comparison groups and denominators. Link to the evidence. Make the message understandable without the intermediate logs.
- When asking for a decision, compare options by the same criteria. Explain your recommendation, uncertainty and what will wait. Ask one concrete question. Answer direct questions first and preserve settled decisions unless new evidence or instructions change them.
- Follow the agreed notification policy in an actual research project. A request to edit or test this repository authorizes no live messages or experiments. Tests use fictional data and offline tools.

## Keep the distribution usable

Keep single-project setup self-contained. New instructions about project collaboration belong in the template and its Chinese and Japanese variants. Propagate relevant changes to the examples. Preserve legacy path compatibility. Keep the portfolio last in all three READMEs.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` after changes. For behavioral changes exercise the relevant [forward tests](tests/forward-tests.md). Keep actual conversations, private paths, credentials, email addresses, data and receipts outside the public repository.

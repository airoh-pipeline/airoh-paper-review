# my-study paper review (private)

**This repository is private and must stay private.** It is the companion of the paper hub `my-study.paper` and holds what the hub must never publish: co-author email addresses, the emails sent, reply tracking, raw reviewer comments and submission paperwork. Made from the `airoh-paper-review` template.

- Public repositories cite a feedback row by its id (`R2-014`), never its text or its author's address. When this repository is cloned into the hub (`review/`), the hub's `invoke verify` fails if any address or quote from here appears in a tracked file there.
- Corrections are made in the hub or in a component, never here. A row of the feedback log records what was done and where (`commit_or_pr`).
- `invoke verify` here fails if the GitHub remote is not private.

## Set up

Open [Claude Code](https://claude.ai/code) here and run `/init-airoh-paper-review`: it checks that the repository is private before anything personal goes in. When the repository belongs to a paper hub, the hub's `/init-airoh-paper` runs it for you.

## Layout

| Path | Content |
|---|---|
| `rounds/NN-slug/` | One folder per round (a co-author check, an internal review, a journal revision…): `README.md` (dates, deadline, what was asked), `tracking.csv` (one row per person), `emails/` (emails sent, with recipients), `imports/` (artefacts received). Created by `invoke new-round`. |
| `feedback/feedback_log.csv` | Every piece of feedback, from every round and channel, one row each. Columns and allowed values: `feedback/README.md`. |
| `submissions/<venue>/` | Checklist and author-import files for each submission (a preprint server, a journal). |

## Tasks

```bash
uv sync
uv run invoke new-round --slug coauthor-check --title "Co-author check of the preprint"
uv run invoke verify
```

## Rounds

| Round | Title | Folder | Opened |
|---|---|---|---|

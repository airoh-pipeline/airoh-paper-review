# CLAUDE.md

This repository holds the **private** review records of a paper: co-author addresses, the emails sent, reply tracking, raw reviewer comments and submission paperwork. It is made from the `airoh-paper-review` template and is the companion of the paper hub (made from `airoh-paper`), which may clone it into `review/`.

## Rules

- **It stays private.** Never make it public, never push it to a public remote, never copy its content to a public repository. `invoke verify` fails if the GitHub remote is not private.
- **Public repositories cite row ids only.** A commit, PR or issue in the hub cites `R2-014`, never the quote, the reviewer's address or the email. The hub's `privacy` check fails if an address or a quote from here appears in one of its tracked files.
- **Corrections are made upstream** (in the hub or a component), never here. The feedback row records the decision, the action and the commit or PR.
- **Never invent a reply, an approval or an address.** Tracking cells record what happened, with dates.
- Dates are written YYYY-MM-DD.

## Layout

```
README.md                    what is private and why; the table of rounds (new-round appends to it)
rounds/NN-slug/              one folder per round, created by `invoke new-round`
  README.md                  dates, deadline, what was asked
  tracking.csv               name,email,reached,replied,approved,notes — one row per person
  emails/                    emails sent, with recipients
  imports/                   artefacts received (exports, reviewer PDFs)
feedback/feedback_log.csv    every piece of feedback, all rounds; ids R<round>-<nnn>
feedback/README.md           column definitions and allowed values
submissions/<venue>/         checklist and author-import files per submission
```

## Tasks

```bash
uv run invoke new-round --slug <slug> --title "<title>"   # next numbered round
uv run invoke verify                                        # run before committing
```

`invoke verify` checks: the remote is private (`private_remote`); rounds are numbered 01..N, each has `README.md` and `tracking.csv`, and each is listed in `README.md` (`rounds`); feedback ids are unique and match their round, enumerated columns hold allowed values, and a `done` row has a commit/PR or a rationale (`feedback`); plus the generic task list, doc paths and tracked sizes.

## Adding feedback

One row per piece of feedback in `feedback/feedback_log.csv`, with the next free id of its round (`R2-001`, `R2-002`…). Allowed values are in `feedback/README.md`. Update the row as it moves from `new` to `done` or `wont-do`.

## Skills

`.claude/skills/init-airoh-paper-review` sets up a review repository from this template: it confirms the repository is private, fills the study's name, and optionally opens a co-author round. The paper hub's `init-airoh-paper` calls it. Each skill exists as a directory (the source you edit) and a `.zip`. **Re-zip after editing a skill:** `cd .claude/skills && zip -qr <name>.zip <name> -x '*/.*'`.

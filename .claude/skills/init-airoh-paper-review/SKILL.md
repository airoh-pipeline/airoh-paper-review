---
name: init-airoh-paper-review
description: Set up a paper's private review repository from the airoh-paper-review template — confirms the repository is private (and stops if it is not), fills the study's name, and optionally opens a first round to track the co-authors. Works alone or when called by the paper hub's init-airoh-paper, which passes the study's details in. Never invents an address, a reply or an approval. Use when starting a review repository from this template.
---

# Init airoh paper review

This repository holds addresses, emails and reviewer quotes. Its first job is to stay
private; filling it is secondary.

## Rules

- **It must be private before anything personal goes in.** Never make it public, never
  push it to a public remote.
- **Never invent** a name, an address, a reply or an approval. Record only what the
  author gives.
- Do not push, and do not commit unless the author (or the calling hub skill, with the
  author's consent) asks.

## Step 1 — Private, or stop

```bash
git remote get-url origin
gh repo view --json nameWithOwner,visibility -q '.nameWithOwner + " " + .visibility'
```

- No remote: fine (local only). Say that `invoke verify` will check visibility once a
  remote is added.
- A remote that is `PRIVATE`: go on.
- A remote that is `PUBLIC` or `INTERNAL`, or `gh` cannot tell: **stop**. Tell the author,
  and write nothing personal here until they make it private (`gh repo edit <repo>
  --visibility private --accept-visibility-change-consequences`, run by them or with
  their explicit yes).

## Step 2 — Inputs

When called by `init-airoh-paper`, these are passed in: do not ask again. Otherwise ask:

1. **Study name**, short and lowercase (`friends-reasons`).
2. **Authors**, with an email for each one the author wants to track. Never fill
   addresses from memory or from other repositories.

## Step 3 — Fill the template

- Replace `my-study` with the study name in README.md (`my-study.paper` becomes
  `<study>.paper`) and in `pyproject.toml` (`name` = `<study>-paper-review`).
- Leave `rounds/`, `feedback/feedback_log.csv` and `submissions/` empty.

## Step 4 — A first round (only if the author wants one)

Ask whether to open a round for the co-authors now. If yes:

```bash
uv run invoke new-round --slug coauthor-check --title "Co-author check"
```

then add one row per author to `rounds/01-coauthor-check/tracking.csv`
(`name,email,reached,replied,approved,notes`), with `name` and `email` only: every
tracking cell stays empty until something happens.

## Step 5 — Check

Run `uv run invoke verify` and report every FAIL and WARN. A `private_remote` failure
means Step 1 was skipped: say so first.

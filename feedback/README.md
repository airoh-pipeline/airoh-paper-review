# Feedback log

Every piece of feedback on the paper, from every round and channel, gets one row in [`feedback_log.csv`](feedback_log.csv). Reviewer quotes stay here (private); the public repositories only get commits, PRs and issues that cite the row id (`R1-007`).

- `imports/`: raw artefacts received that are not tied to one round (for provenance).
- `invoke verify` checks ids, rounds and the enumerated columns below.

## Columns

| Column | Values |
|---|---|
| `id` | `R<round>-<nnn>`, unique; `<round>` equals the `round` column |
| `round`, `date_received` | round number; YYYY-MM-DD |
| `channel` | `gdoc-comment`, `gdoc-suggestion`, `email`, `github-pr`, `github-issue`, `meeting`, `journal-review` |
| `reviewer`, `location` | name; section and `<file>.md:<line>` in the hub |
| `quote` | short verbatim excerpt (private: never copied to a public repository) |
| `type` | `error`, `missing-ref`, `suggestion`, `question`, `praise`, `metadata-update` |
| `decision` | `accepted`, `accepted-modified`, `declined`, `discussion`, `no-action` |
| `rationale`, `action_taken` | free text |
| `issue` | public issue URL |
| `commit_or_pr` | commit or PR in the hub or a component; a `done` row needs this or a `rationale` |
| `status` | `new`, `triaged`, `in-progress`, `done`, `wont-do` |
| `replied`, `reply_date` | `n`, `gdoc`, `email`, `github`, `letter`; YYYY-MM-DD |

An empty cell is allowed in every enumerated column (a row just received has no decision yet).

from pathlib import Path

from invoke import task


@task(help={
    "slug": "Short name of the round, lowercase with dashes (e.g. journal-revision).",
    "title": "Title of the round, for its README and the table of rounds.",
})
def new_round(c, slug, title=None):
    """
    Create the next numbered round, rounds/NN-slug/, and list it in README.md.

    The folder gets a README.md to fill (dates, deadline, what was asked), an
    empty tracking.csv, and emails/ and imports/ folders.
    """
    from airoh.review import new_round as airoh_new_round
    airoh_new_round(Path.cwd(), slug, title)


@task(help={
    "skip": "Comma-separated check names to skip.",
    "strict": "Treat warnings as failures.",
})
def verify(c, skip=None, strict=False):
    """
    Check that the remote is private, the rounds complete, the feedback log well-formed.

    Fails if the GitHub remote is not private; if a round lacks its README or
    tracking sheet, or is missing from README.md; if a feedback id is
    malformed or duplicated, an enumerated column holds an unknown value, or a
    `done` row has neither a commit/PR nor a rationale.
    """
    from airoh.review import REVIEW_CHECKS
    from airoh.verify import verify_with
    verify_with(c, REVIEW_CHECKS, skip=skip, strict=strict)

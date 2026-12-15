"""CITATION.cff's version and release date are the CHANGELOG's (1.7.4 post-close).

THE DEFECT (post-close methodology v2 delta-check, B1). ``CITATION.cff``'s
``date-released`` was set by exactly one thing, ``scripts/lv_bump.py``, and
no test read it. The 1.7.4 post-close release does not use that script: its
``LAST_VERIFIED`` was moved by hand, after a human CDFI Fund check, in the
audited commit that regenerated and re-keyed the closed-state fixtures. With
the setter gone the field would have shipped 1.7.3's date, 2026-10-08, and
the suite was green with it. Zenodo mints DOI metadata from this file, so a
stale date is a false statement about the release in every citation of it.

WHAT THIS ASSERTS. The newest ``## [X.Y.Z] — YYYY-MM-DD`` heading in
CHANGELOG.md -- the document that declares the release -- and CITATION.cff's
``version`` and ``date-released`` are the same pair. An off-by-one date on
either side is red, by name. ``test_small_claims`` already holds
CITATION.cff's version to pyproject.toml; this holds the DATE, which nothing
held, and the version beside it so the pair is compared as a pair.

WHERE IT RUNS. In a checkout, and in the release workflow's sdist job:
since the 1.7.4 post-close build that job copies CHANGELOG.md and
CITATION.cff out of the unpacked tarball beside tests/, and fails the step
if either is missing, so this gate runs against the tarball's own files
there. It skips only where one of the two files does not sit beside
tests/ -- an installed tree, not a checkout -- and a skip there is the right
answer: there is no release declaration to compare.

IF THE TAG SLIPS past the heading's date, both dates move together in one
commit (methodology v2.1, N2); this gate is what keeps them in step.
"""
from __future__ import annotations

import os
import re

import pytest

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#: A release heading WITH a date. "## [1.7.4] — UNRELEASED" does not match,
#: on purpose: an undated newest entry is not a release this file can cite.
_DATED_RELEASE_HEADING = re.compile(
    r"^##\s*\[(\d+\.\d+\.\d+)\]\s*[—–-]\s*(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE
)
_ANY_RELEASE_HEADING = re.compile(r"^##\s*\[(\d+\.\d+\.\d+)\]", re.MULTILINE)


def _read(name: str) -> str:
    path = os.path.join(_REPO_ROOT, name)
    if not os.path.exists(path):
        pytest.skip(f"{name} absent (installed tree, not a checkout)")
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def _one(pattern: str, text: str, key: str) -> str:
    found = re.findall(pattern, text, re.MULTILINE)
    assert len(found) == 1, (
        f"expected exactly one `{key}:` key in CITATION.cff, found "
        f"{len(found)}: {found}"
    )
    return found[0]


def test_citation_matches_changelog():
    changelog = _read("CHANGELOG.md")
    citation = _read("CITATION.cff")

    headings = _ANY_RELEASE_HEADING.findall(changelog)
    assert headings, "CHANGELOG.md has no `## [X.Y.Z]` heading to compare to"
    newest = _ANY_RELEASE_HEADING.search(changelog)
    dated = _DATED_RELEASE_HEADING.match(changelog, newest.start())
    assert dated, (
        f"CHANGELOG.md's newest heading, [{headings[0]}], carries no date. "
        "A release this file can cite has a date in its heading."
    )
    declared = (dated.group(1), dated.group(2))

    cited = (
        _one(r'^version:\s*"?([0-9][^"\s]*)"?\s*$', citation, "version"),
        _one(r'^date-released:\s*"?([0-9]{4}-[0-9]{2}-[0-9]{2})"?\s*$',
             citation, "date-released"),
    )

    assert cited == declared, (
        f"CITATION.cff cites (version, date-released) = {cited}, but "
        f"CHANGELOG.md's newest release heading declares {declared}. Every "
        "citation of this release would carry the wrong metadata. Move both "
        "together: the CHANGELOG heading date and CITATION.cff's "
        "date-released are the planned tag date, and nothing else sets them."
    )

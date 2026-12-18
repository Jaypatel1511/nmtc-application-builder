"""THE ROUND GATE: the hash pin cannot fail on staleness, so something else must.

THE GATE THAT CANNOT FAIL

``renderers/_question_25`` pins the CY 2024-2025 Application's SHA-256. That pin
is CORRECT -- re-downloaded and re-verified this round, byte count and all 64
hex characters identical. It is also, on its own, the nineteenth recorded
instance in this project of a gate that cannot fail, and the FIRST one caught
before it fired rather than after.

The reason is that it answers the wrong question:

    the hash asks   "is this the document we read?"          -> yes, forever
    nobody asks     "is this the round the CDE FILES?"       -> no, since
                                                                 Dec 2025

When CY 2026 publishes, the hash still matches, the suite is still green, and
every citation in the package is stale. A hash pins an ARTIFACT against
corruption. It says nothing about that artifact's RELEVANCE, and relevance is
the property that decays.

ATTACKING THE OBVIOUS FIX

The candidate design was "a round label and a published-status assertion pinned
beside the hash". Half right. ``_round_provenance`` now carries
``CITED_ROUND``, ``CITED_ROUND_STATUS`` and the published-status booleans,
which makes the staleness a FACT IN THE CODE rather than an omission -- a real
improvement, because a reader of the module now sees it.

But as a GATE it is worthless on its own, and saying so is the point:

    ``UPCOMING_APPLICATION_PUBLISHED = False`` is a sentence somebody typed.
    Nothing flips it. A test asserting the code agrees with itself is the
    tautology ``test_version_sync`` already is (see 1.5.0 S6), and a dated
    assertion nobody re-reads is just another gate that cannot fail.

SO: CAN A TEST DISTINGUISH "CY 2026 HAS NOT PUBLISHED" FROM "NOBODY HAS LOOKED
SINCE AUGUST"?

**Offline, no. Categorically.** Publication is a fact about the world. An
offline test can only read what somebody wrote down, so it can only ever
re-report the writing. No amount of cleverness gets around that, and a gate
that implied otherwise would be worse than none.

What an offline test CAN do is fail on the SECOND condition. That is what this
module does, and it is the honest half:

  ``test_the_round_claim_has_not_expired`` fails when today is past
  ``RECHECK_AFTER``. It detects STALE LOOKING, not stale facts. It cannot tell
  you CY 2026 published yesterday. It CAN tell you nobody has checked in three
  months, which is the failure mode that actually produced this defect -- the
  CY 2024-2025 citation did not go wrong because anyone decided wrongly, it
  went wrong because the world moved and no one was scheduled to look.

  IT DEGRADES TO RITUAL IF BUMPED ROTE, and pretending otherwise would be the
  same self-flattery this suite keeps auditing out. Two things make a rote bump
  less likely and neither makes it impossible: the date lives in the same file
  as the round claim, so the bumper is looking at the claim; and the failure
  message names the two URLs and the specific things to look for, so checking
  properly is cheaper than inventing a reason not to.

  ``test_live_cdfi_fund_check`` is the half that CAN answer the real question:
  it fetches the CDFI Fund program page and asserts CY 2026 materials are still
  absent. It is NOT A GATE -- it is opt-in (``-m network``) and skipped by
  default, because a suite whose greenness depends on a federal website being
  up is a suite that goes red for reasons having nothing to do with this
  repository. A skipped-by-default test cannot fail in CI, and calling it a
  gate would be the vacuity this file exists to name. It is a TOOL, run when
  the expiry fires.

Together: the expiry says WHEN to look, the live check answers WHAT IS TRUE,
and neither pretends to be the other.

IT HAPPENED. 2026-09-14, AND THE SENTENCE ABOVE WAS RIGHT (1.6.2)

The CY 2026 NOAA published -- Federal Register document 2026-18883,
publication date 15 Sep 2026. The hash still matched. The suite was still
green. And the note said "The CY 2026 Allocation Application and NOAA are NOT
YET PUBLISHED", which was now half false.

READ WHAT THIS MODULE GOT RIGHT AND WHAT IT STILL MISSED, because the second
is the useful part:

  RIGHT -- it named the class exactly, in writing, before the event. The
  expiry was the correct instrument and the reasoning above needs no
  correction.

  MISSED -- **it scheduled the check past the event.** ``RECHECK_AFTER`` was
  2026-11-20; the application deadline it protects is 2026-11-10. The expiry
  would have fired for the first time TEN DAYS AFTER the last day a CDE could
  have acted on what it found. A gate that is correct about WHAT to look for
  and wrong about WHEN is not a partial gate, it is a gate that cannot fire in
  time -- the same vacuity in a new costume.

  ``test_the_horizon_is_not_pushed_out_of_reach`` did not catch it and was
  never going to: a 180-day CEILING bounds how far out a horizon goes. It has
  no opinion on whether the horizon lands before the thing it watches. 92 days
  passed it happily.

SO THE THIRD GATE -- AND WHY IT IS GONE (1.6.4 fix round, R2)

1.6.2 added ``test_the_horizon_lands_before_the_deadline_it_watches``: read
``next_hard_deadline()`` and require ``RECHECK_AFTER`` to precede it. It was
the right diagnosis of 1.6.1 and the wrong repair. Once 1.6.4 carried all of
Table 1, "horizon >= today" and "horizon < next deadline" could not both hold
on a deadline day, so the suite was UNSATISFIABLE on 22 Sep, 6 Oct, 3 Nov,
6 Nov and 10 Nov 2026 -- enumerated, not inferred -- and every green window
between them ended in a bump that moved ``LAST_VERIFIED`` across a boundary
and regenerated four baselines and two registries. A regen that happens five
times as calendar servicing is a regen nobody reads.

The gate had fused two questions. "Has a human re-checked recently?" is a
cadence: ``RECHECK_AFTER`` is now ``LAST_VERIFIED + RECHECK_CADENCE_DAYS``
(``test_the_horizon_is_the_verification_plus_the_cadence``), and it does not
read the deadline table. "Has a deadline passed?" is content: paragraphs 2-4
of the note compute it on every generation and ``tests/test_noaa_table_1``
binds the words to the table, live. What survived from the third gate was its
``None`` half, ``test_the_round_is_not_over``: when every filing deadline was
behind the Eastern date the note described a closed round, the one calendar
event that meant "rewrite", not "re-verify". 1.7.4 IS THAT REWRITE: the note
has a closed-round rendering, and the gate became
``test_the_note_states_the_round_phase_it_is_in``.

AND THE CONJUNCTION

``UPCOMING_MATERIALS_PUBLISHED`` was ONE boolean over TWO facts, so the false
sentence could not be half-corrected. It is now
``UPCOMING_NOAA_PUBLISHED`` and ``UPCOMING_APPLICATION_PUBLISHED``, and
``test_the_round_state_is_pinned`` -- the rewrite of what used to be
``test_upcoming_materials_are_still_unpublished`` -- breaks when EITHER
moves. It is still deliberately weak and still not evidence about the world.

IT HAPPENED AGAIN. 2026-09-17, ONE DAY AFTER ``LAST_VERIFIED`` (1.6.5)

The CY 2026 Allocation Application published. ``LAST_VERIFIED`` was
2026-09-16, the cadence was 30 days, and the expiry would have fired on
2026-10-16 -- ten days after the Application Registration deadline. The
sentence "Materials are NOT YET PUBLISHED" was false in all four formats for
as long as nobody happened to look, and THIS FILE REQUIRED IT: two entries in
``_PROVENANCE_FACTS`` and one in ``test_the_disclosure_states_both_directions``
asserted the false string as a literal, so correcting the fact meant editing
the gate that guarded it.

TWO RULES CAME OUT OF IT, AND THIS FILE IS WRITTEN TO BOTH:

  THE PACKAGE MAY ASSERT THAT SOMETHING HAS HAPPENED, NEVER THAT SOMETHING
  HAS NOT. "Published" is monotone; a stale copy of it is still correct.
  "Not published" decays and nothing offline can see it turn. So the
  constant is True, the note derives its Application-status sentences from
  it, and ``test_flipping_the_application_constant_flips_the_note`` proves
  the derivation in BOTH directions -- a constant that governs nothing is
  what 1.6.4 shipped.

  A TEST MAY ASSERT THAT A DISCLOSURE IS PRESENT. IT MAY NOT PIN A PERISHABLE
  FEDERAL FACT AS A STRING LITERAL. The phrases this file looks for in the
  rendered note are the durable halves of the disclosure -- which instrument
  is encoded, that the CY 2026 one is published, that figures must be
  re-verified -- and none of them can go false by the calendar alone.

``test_live_cdfi_fund_check`` asserted the materials' ABSENCE. That was the
one assertion in the suite that could have told the truth on 2026-09-17,
and it would have -- but only when run, and it is opt-in. It is re-pointed
at the positive: the program's application page is reachable and links the
CY 2026 Allocation Application. It is still a tool, not a gate.

"""
from __future__ import annotations

import datetime as _dt
import os
import re
import sys

import pytest

from nmtcapp.renderers import _round_provenance as rp

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _iso(value: str) -> _dt.date:
    return _dt.date(*(int(part) for part in value.split("-")))


#: The timezone every federal publication date in this module is a date IN.
#:
#: A Federal Register document publishes on its EASTERN date, and the
#: application deadline the note carries is written "5:00 p.m. ET". These are
#: not facts about the machine running pytest, so no gate over them may consult
#: the machine's clock-in-its-own-zone.
_FEDERAL_TZ = "America/New_York"


def _eastern_date(instant=None) -> _dt.date:
    """The date in ``America/New_York`` at ``instant`` (default: now).

    WHY ET AND NOT LOCAL, AND NOT UTC EITHER (1.6.2 R2)

    ``test_no_federal_event_is_stated_as_having_happened_before_it_has`` used
    ``_dt.date.today()`` -- the RUNNER's local date -- and that made the gate's
    verdict a property of the machine. Measured, on 2026-09-15 00:53 UTC, with
    ``NOAA_PUBLICATION_DATE = 2026-09-15``:

        maintainer's Mac (UTC-5, 19:53)   local date 2026-09-14   -> RED
        this bridge VM   (UTC,    00:53)  local date 2026-09-15   -> GREEN
        GitHub Actions   (UTC)            local date 2026-09-15   -> GREEN

    Three machines, one repository, one moment, two answers. The RED one was
    right about the world -- it was 20:53 EDT and the NOAA had not published --
    and CI would have shipped past it.

    UTC IS NOT THE FIX, IT IS THE SAME BUG WITH A NICER NAME. It agrees with ET
    for nineteen hours a day and disagrees for five, and the five are exactly
    the evening hours in which somebody finishes a release. A publication date
    is not a UTC date; it is the date the document bears, which the Federal
    Register assigns in Eastern Time. So the comparison is done in the zone the
    fact lives in, and then every machine returns the same verdict.

    ``instant`` must be TIMEZONE-AWARE when given. A naive datetime is exactly
    the ambiguity this function exists to remove, so it is refused rather than
    guessed at.

    Example::

        _eastern_date(_dt.datetime(2026, 9, 15, 0, 53, tzinfo=_dt.timezone.utc))
        # date(2026, 9, 14)  -- 20:53 the previous evening, in ET
    """
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

    if instant is None:
        instant = _dt.datetime.now(_dt.timezone.utc)
    if instant.tzinfo is None or instant.utcoffset() is None:
        raise ValueError(
            f"_eastern_date() needs a timezone-AWARE instant; got {instant!r}. "
            "A naive datetime is the ambiguity this function exists to remove."
        )
    try:
        zone = ZoneInfo(_FEDERAL_TZ)
    except ZoneInfoNotFoundError as exc:            # pragma: no cover
        raise AssertionError(
            f"the {_FEDERAL_TZ} timezone is not available on this machine "
            f"({exc}), so no gate here can compare a federal date correctly.\n\n"
            "THIS DELIBERATELY DOES NOT FALL BACK TO LOCAL TIME. A silent "
            "fallback is the defect this helper replaced: it would make the "
            "verdict machine-dependent again and nothing would say so. "
            "Install the `tzdata` package."
        ) from exc
    return instant.astimezone(zone).date()


#: Phrases in the rendered note that assert a federal event HAS HAPPENED.
#: Read off the note rather than off ``UPCOMING_NOAA_PUBLISHED``, because no
#: branch in ``round_provenance_paragraphs`` consults that constant -- a gate
#: on the boolean alone would watch a variable the sentence never reads.
_PRESENT_PERFECT_FEDERAL_CLAIMS = ("ROUND HAS OPENED", "NOAA IS PUBLISHED")


def _federal_events_stated_as_done(note: str) -> list:
    """Which "already happened" claims the rendered note actually makes.

    Factored out of the gate below so the gate's VERDICT can be evaluated at
    frozen instants without a clock. ``test_the_future_event_gate_is_the_same_
    on_every_machine`` needs exactly that: the defect it pins is about WHICH
    DATE gets compared, and a property you can only observe through
    ``datetime.now()`` cannot be tested on both sides of a boundary.
    """
    return sorted(
        phrase for phrase in _PRESENT_PERFECT_FEDERAL_CLAIMS if phrase in note
    )


def _claims_an_unhappened_event(note: str, published: _dt.date,
                                today: _dt.date,
                                claims=_PRESENT_PERFECT_FEDERAL_CLAIMS) -> list:
    """The gate's property, as a pure function of the three things it reads.

    Returns the offending phrases, or ``[]`` when the note is honest.
    ``claims`` is the set of present-perfect phrases whose date ``published``
    is; the NOAA's by default, the Application's for the 1.6.5 gate.
    """
    stated = sorted(phrase for phrase in claims if phrase in note)
    return stated if (stated and published > today) else []


#: The same property for the Application's own date (1.6.5). Paragraph 0 now
#: states the CY 2026 Allocation Application IS PUBLISHED; that is a present
#: perfect with a date, and the gate that watches the NOAA's must watch this
#: one too or the next round will reproduce 1.6.2's defect on the second
#: instrument instead of the first.
_APPLICATION_PRESENT_PERFECT_CLAIMS = (
    "ALLOCATION APPLICATION AND ITS APPLICATION MATERIALS ARE PUBLISHED",
)


#: Every format the application renders to. The gate below asserts the round
#: provenance reaches ALL of them, and the tuple is written out rather than
#: imported so that a format being dropped from the renderer cannot silently
#: shrink what this gate checks.
_ALL_FORMATS = ("markdown", "word", "excel", "pdf")

#: Phrases that must survive into every rendered artifact. Each one is a
#: DISTINCT fact a reader loses if it is missing, not a restatement:
#:   - which round this encodes, and that it is over
#:   - that the CY 2026 round has OPENED, that its Application IS PUBLISHED,
#:     and that this tool STILL encodes CY 2024-2025 (one sentence used to
#:     carry the first two as a conjunction and went half-false on
#:     2026-09-15; then the two entries pinned "NOT YET PUBLISHED" as a
#:     literal and went false on 2026-09-17. Every phrase here is now the
#:     DURABLE half of a disclosure -- nothing in this tuple can be falsified
#:     by the calendar alone)
#:   - the deadline a CDE can still miss, which was absent entirely through
#:     1.6.1 while three dates nobody could act on were present
#:   - the AMIS certification deadline, which is external, hard and closed
#:   - the third obligation, which binds prior Allocatees (F7)
#:
#: EXCEL IS THE FORMAT THAT MATTERS MOST HERE. It is the one circulated
#: internally and pasted from, so a false sentence does the most damage there
#: and survives longest.
_PROVENANCE_FACTS = (
    ("closed and awarded", "which round this encodes, and that it is closed"),
    ("ROUND HAS OPENED", "that the CY 2026 round is open"),
    ("NOAA IS PUBLISHED", "that the CY 2026 NOAA exists and governs the round"),
    ("ALLOCATION APPLICATION AND ITS APPLICATION MATERIALS ARE PUBLISHED",
     "that the Application a CDE will file exists and can be read"),
    (f"STILL ENCODES THE {rp.CITED_ROUND} INSTRUMENT",
     "that what this tool encodes is the proxy, not the CY 2026 instrument"),
    (rp.UPCOMING_APPLICATION_PAGE_URL,
     "where the CY 2026 Application Materials are -- the program page, not "
     "the upload path"),
    # THE TWO DATES ARE DERIVED, NOT TYPED (1.6.4). This tuple carried
    # "August 31, 2026" as a literal, and the literal was the defect: it was
    # the pre-announcement's date, the NOAA's Table 1 says 22 Sep, and a gate
    # that types the date it checks for can only confirm the typo it shares
    # with the source. tests/test_noaa_table_1 checks the constants against
    # the Federal Register's own text; this gate checks that they RENDER.
    (rp.APPLICATION_DEADLINE_TEXT,
     "the application deadline, in full, on every surface"),
    (rp.AMIS_CDE_CERTIFICATION_DEADLINE_TEXT,
     "the AMIS CDE certification deadline, in full, on every surface -- "
     "whether it is still ahead or has passed"),
    ("Subsidiary CDE", "the prior-Allocatee Subsidiary CDE obligation"),
)


def _render_all_formats(tmp_path) -> dict:
    """Render the sample application to every format; return {fmt: text}."""
    from nmtcapp.core.application import Application
    from nmtcapp.core.cde import CDEProfile
    from nmtcapp.core.pipeline import Pipeline

    app = Application(cde=CDEProfile.sample(), requested_allocation=65_000_000)
    app.add_pipeline(Pipeline.sample(n=20))
    paths = app.generate(str(tmp_path), formats=list(_ALL_FORMATS))

    # FAILS CLOSED. A format that does not render is a format this gate would
    # otherwise pass by not looking at.
    assert set(paths) == set(_ALL_FORMATS), (
        f"rendered {sorted(paths)}, expected {sorted(_ALL_FORMATS)} — a format "
        "that silently does not render is a format this gate is not checking"
    )

    out = {}
    for fmt, path in paths.items():
        if fmt == "markdown":
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        elif fmt == "word":
            from docx import Document
            doc = Document(path)
            parts = [para.text for para in doc.paragraphs]
            for table in doc.tables:
                for row in table.rows:
                    parts.extend(cell.text for cell in row.cells)
            text = "\n".join(parts)
        elif fmt == "excel":
            import openpyxl
            wb = openpyxl.load_workbook(path, data_only=True)
            parts = []
            for ws in wb.worksheets:
                for row in ws.iter_rows(values_only=True):
                    parts.extend(str(v) for v in row if v is not None)
            text = "\n".join(parts)
        else:
            from pypdf import PdfReader
            text = "\n".join((page.extract_text() or "") for page in PdfReader(path).pages)

        assert text.strip(), f"{fmt} extracted as empty text"
        # PDF and Word wrap; compare on collapsed whitespace so a line break
        # inside a phrase is not read as the phrase being absent.
        out[fmt] = re.sub(r"\s+", " ", text)
    return out


def test_the_round_provenance_reaches_all_four_formats(tmp_path):
    """The disclosure must render in EVERY format, not three of four.

    THIS GATE IS THE DELIVERABLE, NOT THE EXCEL BLOCK IT CHECKS (1.5.0 B1).

    Through 1.5.0 the note reached markdown, Word and PDF. The workbook
    carried none of it -- and carried the citation anyway, in the present
    tense and in the Fund's voice, at row 4 of the 'Q25 Basis Note' sheet:
    "Question 25 of the CY 2024-2025 NMTC Allocation Application (printed
    pp. 38-41) sets both commitments." A CDE who opened only the workbook got
    a federal citation with no notice that the round had closed on
    29 Jan 2025, that CY 2026 was unpublished, or that a hard external
    certification deadline fell on 31 Aug 2026.

    Excel is the format most likely to be circulated internally and pasted
    from, so it was the worst of the four to leave silent. It was silent
    because the gates counted formats that HAD the note rather than formats
    that MUST. Adding the block without adding this test would fix the site
    and leave the class -- which is the shape this project has recorded
    repeatedly, and the reason the assertion below is parameterised over
    _ALL_FORMATS rather than naming the workbook.
    """
    rendered = _render_all_formats(tmp_path)

    # WHITESPACE-INSENSITIVE (1.6.5). _render_all_formats already collapses
    # runs of whitespace to one space; the PDF additionally hard-splits a
    # token longer than the remaining line -- the 82-character program URL in
    # paragraph 1 comes out as "...cdfifund.gov/pro grams-training/..." after
    # that collapse. The reader still has the URL, one line down; the
    # renderer is not this release's to change.
    def _squash(text):
        return re.sub(r"\s+", "", text)

    missing = [
        (fmt, phrase, why)
        for fmt, text in rendered.items()
        for phrase, why in _PROVENANCE_FACTS
        if phrase not in text and _squash(phrase) not in _squash(text)
    ]
    assert not missing, (
        "round provenance is missing from rendered output:\n\n"
        + "\n".join(
            f"  {fmt:<9} lacks {phrase!r} — the reader loses {why}"
            for fmt, phrase, why in missing
        )
        + "\n\nEvery format that cites a round must say which round it is and "
        "that it is closed. Render the note from "
        "_round_provenance.round_provenance_paragraphs(); do not retype it."
    )


def test_the_paragraph_view_is_exactly_the_note():
    """The two shapes of the note cannot drift, because one builds the other.

    Excel needs the note one paragraph per row (a merged cell has a 409-pt
    ceiling and the note is longer). The wrong way to get that is a second
    copy in excel_builder -- the exact shape that produced the 1.2.0 defect
    where a sentence was corrected in one file and left live in another. So
    the paragraphs are the definition and the note is their join, and this
    asserts it stays that way.
    """
    joined = " ".join(rp.round_provenance_paragraphs())
    assert joined == rp.round_provenance_note(), (
        "round_provenance_note() is no longer the join of "
        "round_provenance_paragraphs(). Excel renders the paragraphs and the "
        "other three formats render the note, so they have just diverged: one "
        "artifact now says something the others do not."
    )


# ---------------------------------------------------------------------------
# The offline half
# ---------------------------------------------------------------------------

def test_the_round_claim_has_not_expired():
    """FAILS ON TIME. The only offline failure available here, and it is real.

    This does not check whether CY 2026 published. It checks whether anybody
    has looked recently, which is a different and weaker claim -- and it is the
    one that failed. See this module's header.

    READS THE EASTERN DATE (1.6.4 fix round, F8). Every sibling gate in this
    module reads ``_eastern_date()``; this one read the runner's local
    ``date.today()``, so on a UTC runner it fired at 20:00 ET the evening
    before ``RECHECK_AFTER``. One clock for every date comparison.
    """
    today = _eastern_date()
    recheck = _iso(rp.RECHECK_AFTER)
    assert today <= recheck, (
        f"the {rp.UPCOMING_ROUND} round claim expired on {rp.RECHECK_AFTER} "
        f"(today is {today.isoformat()}). Nobody has verified it since "
        f"{rp.LAST_VERIFIED}.\n\n"
        "THIS IS NOT A FAILING BUILD, IT IS A SCHEDULED RE-CHECK. Do it now. "
        "After the Table 1 application deadline (1.7.4) the questions are: "
        f"has NOAA {rp.NOAA_FR_DOCUMENT_NUMBER} been corrected or amended, in "
        "particular Table 1 rows 9-10? Has the Fund announced anything about "
        f"the {rp.UPCOMING_ROUND} round since "
        f"{rp.UPCOMING_APPLICATION_ANNOUNCEMENT_URL} -- an extension, awards, "
        "a Review Process? Has any later round been announced? Page by "
        "page:\n\n"
        f"  1. {rp.UPCOMING_APPLICATION_PAGE_URL}\n"
        "     -- the Step 2: Apply page, whose CY 2026 Application Materials "
        f"published on {rp.UPCOMING_APPLICATION_PUBLICATION_DATE}. Has the "
        "Fund posted anything NEWER there -- an amended Application, revised "
        "FAQs, an extension or AMIS-outage notice?\n"
        f"  2. {rp.PROGRAM_PAGE_URL}\n"
        "     -- the program page and its news items: is there a release "
        f"newer than {rp.UPCOMING_APPLICATION_ANNOUNCEMENT_URL} (awards, a "
        "Review Process, a later round)? Record it; do not encode it.\n"
        f"  3. {rp.NOAA_URL}\n"
        "     -- the NOAA itself: has a correction or amendment moved any "
        "Table 1 date, rows 9-10 especially?\n\n"
        "Then bump LAST_VERIFIED to the day you looked with lv_bump.py and "
        "check the bump with lv_bump_check.py (scripts/; RECHECK_AFTER follows "
        f"it by RECHECK_CADENCE_DAYS = {rp.RECHECK_CADENCE_DAYS}). If "
        "anything moved, the note is content, not a date: fix the constant "
        "it came from and regenerate the baselines in the same commit. The "
        "reconciliation of this package's figures against the CY 2026 "
        "Application (_round_provenance.RECHECK_ITEMS) is a separate, open "
        "methodology cycle; a re-check does not close it.\n\n"
        "Bumping the date WITHOUT opening those two pages turns this into a "
        "gate that cannot fail, which is the exact thing it was built to "
        "replace. `pytest -m network tests/test_round_provenance.py` does the "
        "check for you."
    )


def test_the_recheck_horizon_is_after_the_verification():
    """A horizon before its own verification date is already expired."""
    assert _iso(rp.RECHECK_AFTER) > _iso(rp.LAST_VERIFIED), (
        f"RECHECK_AFTER ({rp.RECHECK_AFTER}) is not after LAST_VERIFIED "
        f"({rp.LAST_VERIFIED})."
    )


def test_the_horizon_is_not_pushed_out_of_reach():
    """A far-enough horizon is an abstention wearing a gate's clothes.

    MAX_HORIZON_DAYS is the difference between "re-check quarterly" and "this
    will fire after I have stopped working on it". Without a ceiling, the
    cheapest response to a red expiry is +5 years, and the gate is gone with
    nobody having decided to remove it.
    """
    span = (_iso(rp.RECHECK_AFTER) - _iso(rp.LAST_VERIFIED)).days
    assert span <= 180, (
        f"the re-check horizon is {span} days. An NMTC round opens, runs and "
        "closes inside that window, so a horizon this long cannot catch the "
        "transition it exists for. Keep it to a quarter or so; if the round "
        "genuinely has not moved, re-verifying costs two page loads."
    )



def test_the_horizon_is_the_verification_plus_the_cadence():
    """``RECHECK_AFTER`` is ``LAST_VERIFIED`` plus a FIXED cadence, and the
    cadence is not read off the deadline table.

    WHAT THIS REPLACES (1.6.4 fix round, R2). ``test_the_horizon_lands_
    before_the_deadline_it_watches`` required ``RECHECK_AFTER`` to precede
    ``next_hard_deadline()``. Together with ``today <= RECHECK_AFTER`` that
    made the suite UNSATISFIABLE on every deadline day: on 22 Sep 2026 the
    horizon had to be >= today and < today at once. Enumerated on the 1.6.4
    tip: 22 Sep, 6 Oct, 3 Nov, 6 Nov and 10 Nov were impossible, and each
    green window between them ended with a bump that moved ``LAST_VERIFIED``
    across a boundary and regenerated four baselines, the invariant allowlist
    and the status-claims registry. A gate that ratchets its own trigger off a
    calendar fires until somebody learns to ignore it.

    The two questions were one gate. "Has a human re-checked recently?" is a
    cadence and lives here. "Has a deadline passed?" is content: paragraph 4
    computes and renders it on every generation, and ``tests/test_noaa_table_1``
    binds the rendering to the table. The horizon no longer knows the table
    exists.

    THE CADENCE IS A JUDGEMENT, NOT A DERIVATION. 30 days is the order of
    magnitude at which "nobody has looked" becomes the defect this module's
    header describes; the repo records no other basis. The 180-day ceiling
    (``test_the_horizon_is_not_pushed_out_of_reach``) still bounds it.

    Mutations that redden this: ``RECHECK_AFTER`` typed back to a literal
    that is not ``LAST_VERIFIED + RECHECK_CADENCE_DAYS``; the cadence set to
    0 or negative.
    """
    expected = _iso(rp.LAST_VERIFIED) + _dt.timedelta(days=rp.RECHECK_CADENCE_DAYS)
    assert _iso(rp.RECHECK_AFTER) == expected, (
        f"RECHECK_AFTER is {rp.RECHECK_AFTER}; LAST_VERIFIED "
        f"{rp.LAST_VERIFIED} + RECHECK_CADENCE_DAYS {rp.RECHECK_CADENCE_DAYS} "
        f"is {expected.isoformat()}. The horizon is DERIVED from the "
        "verification date; do not type it."
    )
    assert 0 < rp.RECHECK_CADENCE_DAYS <= 180, rp.RECHECK_CADENCE_DAYS


def _phase_problems(today):
    """Paragraph 0 on ``today`` against the phase, both computed HERE."""
    p0 = rp.round_provenance_paragraphs(today=today)[0]
    # TYPED, NOT IMPORTED: computing "closed" with rp.application_deadline_
    # passed made this gate agree with an inverted predicate (methodology v2,
    # mutation MC2: "1 passed" against the first draft).
    closed = today > _dt.date(2026, 11, 10)
    dated = (f"THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, "
             f"5:00 p.m. ET on November 10, 2026, HAS PASSED as of "
             f"{rp._us_date(today.isoformat())} (Eastern)")
    open_ = "with applications due 5:00 p.m. ET on November 10, 2026"
    out = []
    if closed and (dated not in p0 or open_ in p0):
        out.append(f"{today}: closed date, paragraph 0 does not state the dated passed clause alone")
    if not closed and (open_ not in p0 or "HAS PASSED as of" in p0):
        out.append(f"{today}: open date, paragraph 0 does not state the open clause alone")
    return out


def test_the_note_states_the_round_phase_it_is_in():
    """REDEFINED, NOT DELETED (1.7.4): this was ``test_the_round_is_not_over``.

    Through 1.7.3 it failed closed on ``next_hard_deadline() is None``,
    because a note whose every filing deadline was behind it had no rendering
    and had to be rewritten. That name stated a fact that goes false on
    2026-11-11 (the 1.6.2 lesson about test names). The closed round now has
    a defined rendering, so the gate asks whether paragraph 0 states the phase
    the Eastern date is in: today, and at the two frozen dates either side of
    the application deadline, so the branch that is dormant today is proven
    on every run.
    """
    problems = []
    for day in (_eastern_date(), _dt.date(2026, 11, 10), _dt.date(2026, 11, 11)):
        problems += _phase_problems(day)
    assert not problems, problems


def test_the_branch_predicate_is_the_filing_window_filter():
    """G4 (1.7.4): ``application_deadline_passed(d)`` and
    ``next_hard_deadline(d) is None`` agree on every day from 2026-09-01 to
    2027-02-28. They are equal only because ``HARD_EXTERNAL_DEADLINES`` is
    filtered at the application deadline; this partly duplicates
    ``tests/test_noaa_table_1.test_hard_external_deadlines_is_the_filing_
    window_of_table_1`` ON PURPOSE, so whoever widens that filter faces both."""
    day = _dt.date(2026, 9, 1)
    bad = []
    while day <= _dt.date(2027, 2, 28):
        if rp.application_deadline_passed(day) != (rp.next_hard_deadline(day) is None):
            bad.append(day)
        day += _dt.timedelta(days=1)
    assert not bad, bad


def test_every_hard_deadline_the_constants_carry_reaches_the_note():
    """A deadline in the constants and not in the note is a deadline nobody sees.

    This is the anti-dodge half of the gate above. ``next_hard_deadline()``
    schedules against ``HARD_EXTERNAL_DEADLINES``, so the cheapest way to make
    a red horizon go green is to quietly drop an entry from that tuple. This
    binds the tuple to the rendered text: anything the gate schedules against
    must be something a CDE can actually read.
    """
    assert rp.HARD_EXTERNAL_DEADLINES, (
        "HARD_EXTERNAL_DEADLINES is EMPTY. Everything below this line passes "
        "on nothing: `missing` is [] over an empty tuple and the assertion "
        "holds vacuously.\n\n"
        "This is the anti-dodge gate, so emptying the tuple is precisely the "
        "dodge it exists to catch, and without this line it is the ONE dodge "
        "it could not see. A note that carries no hard external deadline at "
        "all is not a passing state; it is a note with nothing to schedule "
        "the re-check against."
    )
    note = rp.round_provenance_note()
    missing = [
        f"{what}: {text!r}"
        for _iso_date, text, what in rp.HARD_EXTERNAL_DEADLINES
        if text not in note
    ]
    assert not missing, (
        "HARD_EXTERNAL_DEADLINES carries deadlines the note never states:\n  "
        + "\n  ".join(missing)
        + "\n\nThe re-check horizon is scheduled against this tuple. A "
        "deadline that is in the tuple and not in the note is one the gate "
        "watches and the reader never sees."
    )


def test_no_federal_event_is_stated_as_having_happened_before_it_has():
    """B3 (1.6.2). The note stated a FUTURE federal event in the past tense.

    WHAT SHIPPED ON THE BRANCH. Paragraph 0 read "THE CY 2026 ROUND HAS
    OPENED" and "the CY 2026 NOAA IS PUBLISHED" -- both in the present perfect
    -- while naming a publication date of 15 Sep 2026 and stamping the
    document ``LAST_VERIFIED = 2026-09-14``. On 14 Sep 2026 the package
    asserted, in all four formats, that a thing scheduled for tomorrow had
    already happened.

    THE CALENDAR CLEARED IT AND THE CALENDAR IS NOT A GATE. By 15 Sep 2026 the
    three sentences are true and can never be false again for THIS round. That
    is exactly why this test is here: the defect was not the sentences, it was
    that nothing in the suite compared a stated federal event against its own
    date, so the next round will reproduce it the first time somebody writes
    the note between the Federal Register FILING and its PUBLICATION -- which
    is the natural moment to write it, because that is when the document
    becomes readable.

    THE DATE IS NOT WRITTEN IN THIS FILE. It is read from
    ``NOAA_PUBLICATION_DATE`` and compared against the clock, so the gate
    learns the next round's date instead of memorising this one's.

    READ OFF THE RENDERED NOTE, NOT OFF THE BOOLEAN. ``round_provenance_
    paragraphs`` states the round has opened in plain prose; no branch in it
    reads ``UPCOMING_NOAA_PUBLISHED``, so a gate on the constant alone would
    watch a variable the sentence does not consult.

    THE OTHER DIRECTION IS DELIBERATELY NOT ASSERTED HERE. "The date has
    passed and the package still says the NOAA has not published" is
    understatement, not a false federal claim, and
    ``test_the_round_state_is_pinned`` already fails when either constant
    moves. One property per gate.

    AND ``LAST_VERIFIED`` IS NOT COMPARED TO IT EITHER, ON PURPOSE. It is
    2026-09-14, a day BEFORE the publication date -- and that is legitimate: a
    Federal Register document is on public inspection from its FILING, which
    the note itself states as 14 Sep 2026. Gating verification against
    publication would red-flag the correct practice of reading the filed
    document.

    "TODAY" IS THE EASTERN DATE, NOT THE RUNNER'S (1.6.2 R2)

    This gate shipped comparing against ``_dt.date.today()``, and that made
    its verdict a property of the machine rather than of the world. On
    2026-09-15 00:53 UTC it was RED on the maintainer's Mac (local 2026-09-14)
    and GREEN in CI and on the bridge VM (local/UTC 2026-09-15). The RED one
    was correct -- 20:53 EDT, the NOAA not yet published -- and the gate that
    was going to decide the release was the green one.

    A Federal Register publication date is an EASTERN TIME fact: the document
    bears the ET date the Register assigns it. So the comparison is made in
    ``America/New_York`` via ``_eastern_date`` and every machine now returns
    the same answer. Switching to UTC would have hidden the disagreement
    without removing it -- UTC and ET differ for five hours of every day, and
    those five hours are the evening in which releases get cut.

    ``_claims_an_unhappened_event`` holds the property as a pure function so
    that ``test_the_future_event_gate_is_the_same_on_every_machine`` can
    exercise it at frozen instants either side of ET midnight, including the
    instant at which UTC and ET disagree. A rule about which clock to read
    cannot be checked by reading the clock.
    """
    today = _eastern_date()
    published = _iso(rp.NOAA_PUBLICATION_DATE)
    note = rp.round_provenance_note()

    stated_as_done = _federal_events_stated_as_done(note)
    assert not (stated_as_done and published > today), (
        f"the note states {stated_as_done} -- the present perfect, a thing "
        f"that has ALREADY happened -- while NOAA_PUBLICATION_DATE is "
        f"{rp.NOAA_PUBLICATION_DATE} and today in {_FEDERAL_TZ} is "
        f"{today.isoformat()}. The event is {(published - today).days} day(s) "
        f"in the FUTURE.\n\n"
        "A CDE reading this document today is told a federal round has opened "
        "when it has not. Either the date is wrong, or the sentence is early "
        "and must be written in the future tense until the date arrives. A "
        "document filed for public inspection is not yet published; the note "
        "already carries both dates and can say which one it means.\n\n"
        f"THE DATE COMPARED IS THE EASTERN ONE, NOT THIS MACHINE'S. If your "
        f"local clock already reads {_dt.date.today().isoformat()}, that is "
        "not a reason to dismiss this: the Federal Register publishes on its "
        "ET date and this gate answers the same on every machine on purpose. "
        "It goes green by itself when the ET date arrives."
    )


#: Frozen instants either side of ET midnight on the NOAA publication date,
#: with the ET date each one falls on. 2026-09-15 is EDT (UTC-4), so ET
#: midnight is 04:00 UTC and the two rows around it are the whole point:
#: 03:59 UTC is ALREADY 15 Sep in UTC and STILL 14 Sep in Eastern Time. That
#: is the disagreement that produced the defect -- the maintainer's machine
#: said the 14th and CI said the 15th at the same instant.
_ET_BOUNDARY_CASES = (
    ("2026-09-15T03:59:00+00:00", _dt.date(2026, 9, 14), "UTC and ET DISAGREE"),
    ("2026-09-15T04:00:00+00:00", _dt.date(2026, 9, 15), "ET midnight exactly"),
    ("2026-09-15T04:01:00+00:00", _dt.date(2026, 9, 15), "one minute after"),
    ("2026-09-14T23:59:00+00:00", _dt.date(2026, 9, 14), "same date both zones"),
    ("2026-09-16T12:00:00+00:00", _dt.date(2026, 9, 16), "well past, both zones"),
)

#: Runner timezones to prove the verdict against. Chosen to straddle: one east
#: of ET, one far east enough to be a whole calendar day ahead, one west, and
#: UTC itself, which is what CI runs and what made this invisible.
_RUNNER_TIMEZONES = ("UTC", "America/Los_Angeles", "Asia/Tokyo",
                     "Pacific/Kiritimati", "America/New_York")


def test_the_future_event_gate_is_the_same_on_every_machine():
    """THE DEFECT WAS WHICH CLOCK, SO THE TEST CANNOT BE ALLOWED TO READ ONE.

    ``test_no_federal_event_is_stated_as_having_happened_before_it_has``
    compared ``NOAA_PUBLICATION_DATE`` against ``_dt.date.today()``. At
    2026-09-15 00:53 UTC that was 2026-09-14 on the maintainer's machine and
    2026-09-15 in CI: the gate went red where it should and green where the
    release was going to be cut from. Not a flake -- a gate whose answer
    depended on the runner.

    This asserts the fix as a PROPERTY rather than as an outcome: at a fixed
    instant, ``_eastern_date`` and therefore the gate's verdict must not move
    when the runner's ``TZ`` moves. ``time.tzset()`` makes the runner's zone
    an input instead of an assumption, so the claim is demonstrated rather
    than reasoned about.

    THE LAST BLOCK IS THE CONTROL, AND IT IS THE LOAD-BEARING ONE. It shows
    the OLD approach really does give different answers at these same
    instants. Without it, this test would pass just as happily against an
    implementation that had never been broken, and would be evidence of
    nothing.

    POSIX ONLY. ``time.tzset()`` does not exist on Windows. CI is
    ubuntu-latest and the maintainer is on macOS, so this runs everywhere it
    is run; on Windows it skips rather than pretending to have checked.
    """
    import time

    if not hasattr(time, "tzset"):                  # pragma: no cover
        pytest.skip("time.tzset() is POSIX-only; cannot vary TZ in-process")

    published = _iso(rp.NOAA_PUBLICATION_DATE)
    honest_note = "nothing has happened yet"
    claiming_note = "THE CY 2026 ROUND HAS OPENED and the NOAA IS PUBLISHED"

    original_tz = os.environ.get("TZ")
    observed = {}
    try:
        for zone_name in _RUNNER_TIMEZONES:
            os.environ["TZ"] = zone_name
            time.tzset()
            for iso_instant, expected_et, why in _ET_BOUNDARY_CASES:
                instant = _dt.datetime.fromisoformat(iso_instant)
                actual_et = _eastern_date(instant)
                assert actual_et == expected_et, (
                    f"with TZ={zone_name}, _eastern_date({iso_instant}) "
                    f"returned {actual_et}, not {expected_et} ({why}). The "
                    "Eastern date at an instant is a fact about that instant; "
                    "if the runner's zone can change it, the gate built on it "
                    "is machine-dependent again."
                )
                verdict = tuple(_claims_an_unhappened_event(
                    claiming_note, published, actual_et))
                observed.setdefault(iso_instant, {})[zone_name] = verdict

                assert not _claims_an_unhappened_event(
                    honest_note, published, actual_et), (
                    "a note claiming nothing cannot be claiming something "
                    "unhappened, whatever the date or the runner's zone"
                )
    finally:
        if original_tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = original_tz
        time.tzset()

    disagreed = {
        instant: verdicts for instant, verdicts in observed.items()
        if len(set(verdicts.values())) != 1
    }
    assert not disagreed, (
        "the gate returned different verdicts for the same instant under "
        f"different runner timezones: {disagreed}. That is the 1.6.2 defect "
        "exactly."
    )

    # The verdicts themselves, so this is not merely "consistent" — a gate
    # that answered "no problem" everywhere would also be consistent.
    expected_verdicts = {
        "2026-09-15T03:59:00+00:00": ("NOAA IS PUBLISHED", "ROUND HAS OPENED"),
        "2026-09-15T04:00:00+00:00": (),
        "2026-09-15T04:01:00+00:00": (),
        "2026-09-14T23:59:00+00:00": ("NOAA IS PUBLISHED", "ROUND HAS OPENED"),
        "2026-09-16T12:00:00+00:00": (),
    }
    actual_verdicts = {
        instant: next(iter(set(verdicts.values())))
        for instant, verdicts in observed.items()
    }
    assert actual_verdicts == expected_verdicts, (
        f"the gate fires at the wrong instants.\n  expected "
        f"{expected_verdicts}\n  actual   {actual_verdicts}\n\n"
        "It must be RED while the ET date is before "
        f"{rp.NOAA_PUBLICATION_DATE} and GREEN from ET midnight on that date "
        "onwards — including at 03:59 UTC, which is still the previous "
        "evening in Eastern Time and is the case the whole fix is for."
    )

    # THE CONTROL. The rejected implementation, run over the same table: the
    # runner's own date at these instants DOES depend on TZ. This is what the
    # gate used to read.
    local_dates = {}
    try:
        for zone_name in _RUNNER_TIMEZONES:
            os.environ["TZ"] = zone_name
            time.tzset()
            for iso_instant, _expected_et, _why in _ET_BOUNDARY_CASES:
                instant = _dt.datetime.fromisoformat(iso_instant)
                local_dates.setdefault(iso_instant, set()).add(
                    instant.astimezone().date()
                )
    finally:
        if original_tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = original_tz
        time.tzset()

    assert any(len(dates) > 1 for dates in local_dates.values()), (
        "the runner's LOCAL date came out the same under every timezone in "
        f"{list(_RUNNER_TIMEZONES)}, which means TZ is not actually taking "
        "effect in this process and the comparison above proved nothing. "
        "Establish that before trusting this file: an inert control is worse "
        "than no control."
    )


def test_the_gate_reads_the_eastern_date_and_not_the_local_one():
    """THE HOLE IN THE TEST ABOVE, FOUND BY MUTATION AND CLOSED HERE.

    ``test_the_future_event_gate_is_the_same_on_every_machine`` exercises
    ``_eastern_date`` and ``_claims_an_unhappened_event``. It does NOT exercise
    the gate's CALL SITE -- so reverting one line,
    ``today = _eastern_date()`` back to ``today = _dt.date.today()``, leaves it
    green. Measured: with that revert in place the TZ test still passed. A
    helper nobody is required to call is not a fix.

    So this drives the gate itself, with the two clocks forced APART and in
    OPPOSITE directions, and reads which one it obeyed:

        eastern date  = the day AFTER publication  -> the note is honest
        local date    = the day BEFORE publication -> the note is premature

    A gate reading ET passes. A gate reading ``date.today()`` fails. Then the
    two are swapped and the expected outcomes swap with them, so neither
    result can be got by a gate that is simply always-green or always-red.

    NO REAL CLOCK IS CONSULTED, which is the point: a test of which clock is
    read cannot itself depend on what time it is.
    """
    import types

    module = sys.modules[__name__]
    published = _iso(rp.NOAA_PUBLICATION_DATE)
    day_before = published - _dt.timedelta(days=1)
    day_after = published + _dt.timedelta(days=1)

    def _local_clock_frozen_at(frozen):
        """A stand-in for this module's ``_dt`` whose ``date.today()`` lies.

        ``datetime.date`` is a C type and will not take a monkeypatched
        ``today``, so the module's handle on the datetime module is swapped
        instead. Everything except ``date.today`` is the real thing, and the
        subclass keeps ``_iso``'s ``_dt.date(y, m, d)`` and every comparison
        working unchanged.
        """
        class _FrozenDate(_dt.date):
            @classmethod
            def today(cls):
                return frozen

        shim = types.SimpleNamespace(
            date=_FrozenDate,
            datetime=_dt.datetime,
            timezone=_dt.timezone,
            timedelta=_dt.timedelta,
        )
        return shim

    gate = test_no_federal_event_is_stated_as_having_happened_before_it_has

    # Sanity: the note under test really does make the claims, otherwise both
    # halves below pass vacuously and this test checks nothing.
    assert _federal_events_stated_as_done(rp.round_provenance_note()), (
        "the rendered note makes NO 'has happened' claim, so this test "
        "cannot distinguish the two clocks: every outcome below would be "
        "green for the same uninteresting reason. The note is expected to "
        f"contain one of {list(_PRESENT_PERFECT_FEDERAL_CLAIMS)}."
    )

    real_eastern, real_dt = module._eastern_date, module._dt
    try:
        # ET says the event has happened; the local clock says it has not.
        module._eastern_date = lambda instant=None: day_after
        module._dt = _local_clock_frozen_at(day_before)
        gate()   # must NOT raise: a gate reading ET is satisfied

        # Now the other way round.
        module._eastern_date = lambda instant=None: day_before
        module._dt = _local_clock_frozen_at(day_after)
        with pytest.raises(AssertionError):
            gate()
    finally:
        module._eastern_date, module._dt = real_eastern, real_dt

    # The failure the first half would have produced, spelled out, because a
    # bare "must NOT raise" says nothing about WHY it did if it does.
    assert module._eastern_date is real_eastern
    assert module._dt is real_dt


def test_the_expiry_gate_reads_the_eastern_date_and_not_the_local_one():
    """F8 (1.6.4 fix round): ``test_the_round_claim_has_not_expired`` read the
    runner's ``date.today()`` while every sibling read Eastern, so on a UTC
    runner it fired at 20:00 ET the evening before ``RECHECK_AFTER``.

    Same technique as the future-event test above: the two clocks are forced
    apart in opposite directions and the gate is asked which one it obeyed.
    Eastern says it is still the horizon day (green); local says the day
    after (red). A gate reading ET passes, a gate reading ``date.today()``
    fails; then the clocks swap and the outcomes swap with them.

    Mutation that reddens this: ``today = _eastern_date()`` reverted to
    ``today = _dt.date.today()`` in the expiry gate.
    """
    import types

    module = sys.modules[__name__]
    horizon = _iso(rp.RECHECK_AFTER)
    day_after = horizon + _dt.timedelta(days=1)

    def _local_clock_frozen_at(frozen):
        class _FrozenDate(_dt.date):
            @classmethod
            def today(cls):
                return frozen

        return types.SimpleNamespace(
            date=_FrozenDate, datetime=_dt.datetime,
            timezone=_dt.timezone, timedelta=_dt.timedelta)

    gate = test_the_round_claim_has_not_expired
    real_eastern, real_dt = module._eastern_date, module._dt
    try:
        module._eastern_date = lambda instant=None: horizon
        module._dt = _local_clock_frozen_at(day_after)
        gate()   # ET says the claim is still good; a gate reading ET passes

        module._eastern_date = lambda instant=None: day_after
        module._dt = _local_clock_frozen_at(horizon)
        with pytest.raises(AssertionError):
            gate()
    finally:
        module._eastern_date, module._dt = real_eastern, real_dt
    assert module._eastern_date is real_eastern
    assert module._dt is real_dt


def test_the_deadline_lookup_is_eastern_time_too():
    """``next_hard_deadline()`` answers a FEDERAL question; same rule (1.6.2 R2).

    Found by sweeping the module for the shape the gate above was fixed for.
    ``next_hard_deadline`` decided whether a deadline had passed with
    ``date.today()`` -- the caller's local date -- and the deadline it decides
    about is written into the note as **5:00 p.m. ET on November 10, 2026**.

    THE FAILURE IS A DAY EARLY, WHICH IS THE EXPENSIVE DIRECTION. At
    2026-11-11 04:59 UTC it is 23:59 EST on the 10th: the ET deadline has
    passed, but for the preceding five hours of that UTC day a CDE could still
    file and a caller east of ET was already being told the round was closed.
    ``test_the_round_is_not_over`` (through 1.7.3) failed closed on ``None``,
    so it would have reported a CLOSED CY 2026 round up to a day early, on
    the one day anybody is looking. Since 1.7.4 the same day-level Eastern
    rule selects the note's closed branch, ``application_deadline_passed``.

    Two properties, neither of which depends on what day it is when this runs:
    the boundary is placed in ET, and the answer does not move with ``TZ``.
    """
    import time

    tokyo_side = _dt.datetime(2026, 11, 11, 4, 59, tzinfo=_dt.timezone.utc)
    assert _eastern_date(tokyo_side) == _dt.date(2026, 11, 10), (
        "2026-11-11 04:59 UTC is 23:59 EST on 10 Nov 2026 (November is EST, "
        "UTC-5). If this is not the 10th, the boundary arithmetic below is "
        "not testing what it claims to."
    )

    still_open = rp.next_hard_deadline(_eastern_date(tokyo_side))
    assert still_open is not None and still_open[0] == "2026-11-10", (
        f"at 23:59 ET on the deadline date next_hard_deadline() returned "
        f"{still_open!r}. The deadline is 5:00 p.m. ET on that date; the day "
        "itself must not be treated as already gone."
    )

    # THE REJECTED IMPLEMENTATION, at the same instant. This is the control:
    # without it the assertion above would pass against code that had never
    # been wrong.
    utc_local_date = tokyo_side.date()
    assert utc_local_date == _dt.date(2026, 11, 11)
    assert rp.next_hard_deadline(utc_local_date) is None, (
        "the local-date reading of this instant is expected to report every "
        "deadline passed — that is the defect being fixed. If it no longer "
        "does, this control has gone inert and proves nothing."
    )

    if not hasattr(time, "tzset"):                  # pragma: no cover
        pytest.skip("time.tzset() is POSIX-only; cannot vary TZ in-process")

    original_tz = os.environ.get("TZ")
    answers = {}
    try:
        for zone_name in _RUNNER_TIMEZONES:
            os.environ["TZ"] = zone_name
            time.tzset()
            answers[zone_name] = rp._eastern_today()
    finally:
        if original_tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = original_tz
        time.tzset()

    assert len(set(answers.values())) == 1, (
        f"_eastern_today() moved with the runner's timezone: {answers}. It is "
        "supposed to be a fact about Eastern Time and about nothing else."
    )

    # AND THE DEFAULT PATH ACTUALLY CALLS IT. Everything above exercises
    # _eastern_today directly or passes `today=` explicitly, so reverting the
    # one line `today = _eastern_today()` back to `date.today()` left all of it
    # green -- measured, as mutation E of this round. A helper nobody is
    # required to call is not a fix, which is the same hole found in
    # test_the_future_event_gate_is_the_same_on_every_machine.
    #
    # So _eastern_today is replaced with a stub and the NO-ARGUMENT call is
    # required to have obeyed it. The two stub dates straddle the application
    # deadline, so a default still reading the real clock (2026, months before
    # it) cannot produce the second answer by accident.
    real_eastern_today = rp._eastern_today
    try:
        rp._eastern_today = lambda: _dt.date(2026, 11, 10)
        on_the_day = rp.next_hard_deadline()
        rp._eastern_today = lambda: _dt.date(2026, 11, 11)
        day_after = rp.next_hard_deadline()
    finally:
        rp._eastern_today = real_eastern_today

    assert on_the_day is not None and on_the_day[0] == "2026-11-10", (
        f"with the Eastern date stubbed to the deadline date itself, "
        f"next_hard_deadline() returned {on_the_day!r}."
    )
    assert day_after is None, (
        f"next_hard_deadline() returned {day_after!r} with the Eastern date "
        "stubbed to the day AFTER the last deadline, so it did not consult "
        "_eastern_today() at all -- it is reading some other clock. That is "
        "the defect this test exists for, and it is invisible to every "
        "assertion above."
    )


def test_the_application_hash_is_pinned_in_exactly_one_place():
    """ONE COPY of 64 hex characters.

    The hash was typed into two module docstrings, split across two source
    lines each. Nobody proofreads 64 hex characters, so a divergence would
    read as provenance while pointing at nothing -- and this package has
    already shipped three hand-typed copies of one sentence that agreed only
    by luck (``Q25_QEI_BASIS_CLAUSE``).
    """
    sha = rp.APPLICATION_SHA256
    assert len(sha) == 64 and re.fullmatch(r"[0-9a-f]{64}", sha), (
        f"APPLICATION_SHA256 is not 64 lowercase hex characters: {sha!r}"
    )

    # Search the package for the hash with any whitespace/newlines removed,
    # which is how the two docstring copies were written.
    offenders = []
    for dirpath, _dirs, names in os.walk(os.path.join(_REPO_ROOT, "nmtcapp")):
        for name in sorted(names):
            if not name.endswith(".py") or name == "_round_provenance.py":
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as handle:
                squashed = re.sub(r"\s+", "", handle.read())
            if sha in squashed:
                offenders.append(os.path.relpath(path, _REPO_ROOT))

    assert not offenders, (
        f"the CY 2024-2025 Application hash is typed again in {offenders}. It "
        "lives in nmtcapp/renderers/_round_provenance.APPLICATION_SHA256 and "
        "must be READ from there, not retyped -- import it, or reference the "
        "constant by name in prose."
    )


def test_the_disclosure_states_both_directions():
    """The note must not read as a warning label.

    A disclosure scoped only around understatement produces a correct fact
    leading somewhere wrong: a CDE told the guidance is stale, and not told it
    is nonetheless the right thing to prepare against, prepares against
    nothing. That outcome is WORSE than the stale citation this replaces, so
    both halves are asserted rather than only the cautionary one.

    ONE RATIONALE IN HERE WENT FALSE, AND THE TEST KEPT ASSERTING IT (1.6.2).
    Through 1.6.1 the "August 31, 2026" entry below was justified as "the only
    CY 2026 date a CDE can miss TODAY". That stopped being true when the AMIS
    window closed on 31 Aug 2026. The date a CDE can miss today is the
    APPLICATION DEADLINE, 10 Nov 2026 -- and it was in no part of the note.

    AND THEN THE DATE ITSELF WENT FALSE (1.6.4). The AMIS window did not close
    on 31 Aug 2026. That was the pre-announcement's date; Table 1 of the NOAA
    says 22 Sep 2026, and this test asserted the literal "August 31, 2026"
    against a note that rendered the same literal from the same wrong
    constant. The dates below are now read from the constants -- this gate
    checks that they RENDER, and tests/test_noaa_table_1 checks that the
    constants match the Federal Register's own text.

    A test whose stated reasoning argues for something untrue is worse than a
    missing test: it is the next person's premise. Both the assertion and the
    reasoning are corrected here, together, because correcting only the
    assertion leaves the false sentence sitting in the file for the next
    reader to build on.
    """
    note = rp.round_provenance_note()

    for phrase, why in (
        ("ALLOCATION APPLICATION AND ITS APPLICATION MATERIALS ARE PUBLISHED",
         "must say the CY 2026 Application exists and can be read -- the "
         "durable half of the disclosure. Through 1.6.4 this entry pinned "
         "'Materials are NOT YET PUBLISHED', a perishable federal fact as a "
         "string literal, and REQUIRED the note to be false from 2026-09-17"),
        (f"STILL ENCODES THE {rp.CITED_ROUND} INSTRUMENT",
         "must say that what this document is built on is the proxy, now "
         "that the real instrument exists to be confused with it"),
        ("NOAA IS PUBLISHED",
         "must say the CY 2026 round has opened; a note that still reads as "
         "'nothing has happened yet' sends a CDE to the wrong conclusion in "
         "the other direction"),
        ("real federal instrument",
         "must say what the cited round IS, not only what it is not. Through "
         "1.6.4 this entry was 'most recent PUBLISHED Application', a "
         "superlative that went false the day the CY 2026 one published"),
        ("re-verified", "must tell the CDE what to do, not just what is wrong"),
        ("nothing here is unreliable",
         "must say the cited instrument is still the right basis -- this is "
         "the overstating-uncertainty half, and it is the one a "
         "caution-shaped rewrite drops first"),
        (rp.APPLICATION_DEADLINE_TEXT,
         "must carry the application deadline"),
        (rp.AMIS_CDE_CERTIFICATION_DEADLINE_TEXT,
         "must carry the AMIS certification deadline on BOTH sides of it: "
         "while it is ahead, because it is the route into this round; after, "
         "because a CDE that missed it needs to know it is out of this round "
         "rather than discovering it in November"),
        ("CANNOT APPLY",
         "must say plainly what missing both certification routes means. "
         "'May not be eligible' is a softening that costs a reader the "
         "decision"),
    ):
        assert phrase in note, (
            f"round_provenance_note() no longer contains {phrase!r}: it {why}."
        )

    assert "CY 2026" in note and rp.CITED_ROUND in note


def test_the_note_names_every_recheck_item():
    """The re-check list is what makes this actionable rather than ominous."""
    note = rp.round_provenance_note()
    missing = [item for item in rp.RECHECK_ITEMS if item not in note]
    assert not missing, (
        f"round_provenance_note() drops {missing} from the re-check list. A "
        "CDE cannot act on an item the note does not name."
    )


def test_the_round_state_is_pinned():
    """Pins the premise the rest of the package is written against.

    THE REWRITE OF ``test_upcoming_materials_are_still_unpublished`` (1.6.2).
    Not a deletion and not a rename for tidiness: the old name asserted
    something that is now FALSE. The CY 2026 materials are not "still
    unpublished" -- the NOAA published on 2026-09-15. Only the Application has
    not. A test whose name states a false fact is a claim in the suite, and it
    is read more often than its body.

    DELIBERATELY WEAK, AND LABELLED AS SUCH. This asserts the module agrees
    with itself. It is NOT evidence about the world; see the module header on
    why no offline test can be.

    ITS VALUE IS THAT IT BREAKS ON EITHER MOVE. One boolean over two facts is
    what let the false conjunction ship: there was no state the code could be
    in that said "one of these changed". There is now, and flipping either
    constant is a deliberate act that lands the author here with the specific
    work attached.
    """
    assert rp.UPCOMING_NOAA_PUBLISHED is True, (
        "UPCOMING_NOAA_PUBLISHED is False, so the CY 2026 NOAA has been "
        "un-published -- which does not happen -- or this constant was "
        "reverted.\n\n"
        f"The NOAA is Federal Register document {rp.NOAA_FR_DOCUMENT_NUMBER}, "
        f"publication date {rp.NOAA_PUBLICATION_DATE}. The allocation "
        f"authority ({rp.NOAA_ALLOCATION_AUTHORITY}), the application "
        f"deadline ({rp.APPLICATION_DEADLINE}) and the CDE certification rule "
        "all come from it, and the note states them."
    )
    assert rp.UPCOMING_APPLICATION_PUBLISHED is True, (
        "UPCOMING_APPLICATION_PUBLISHED is False, so the CY 2026 ALLOCATION "
        "APPLICATION has been un-published -- which does not happen -- or "
        "this constant was reverted.\n\n"
        "It published on "
        f"{rp.UPCOMING_APPLICATION_PUBLICATION_DATE} "
        f"({rp.UPCOMING_APPLICATION_ANNOUNCEMENT_URL}); the PDF retrieved "
        f"that day is {rp.UPCOMING_APPLICATION_PAGES} pages, "
        f"{rp.UPCOMING_APPLICATION_BYTES:,} bytes, OMB "
        f"{rp.UPCOMING_APPLICATION_OMB_NUMBER}, SHA-256 "
        f"{rp.UPCOMING_APPLICATION_SHA256[:12]}.... Setting this back to "
        "False makes the note say, in a dated sentence, that this tool had "
        "not confirmed it -- a claim about the tool that is simply untrue.\n\n"
        "THE FLIP HAPPENED IN 1.6.5 AND THE WORK IT OBLIGES IS STILL OPEN: "
        "_round_provenance.RECHECK_ITEMS against the CY 2026 Application -- "
        "Question 25's ladder and area-type lists, Question 22's "
        "Non-Metropolitan bounds, Question 15's product-flexibility ladder, "
        "the Review Process thresholds -- then CITED_ROUND, "
        "APPLICATION_SHA256, APPLICATION_URL and this test together. That is "
        "a methodology cycle, not a patch."
    )


def test_the_application_publication_is_not_stated_before_its_date():
    """The Application's present perfect is checked against ITS date (1.6.5).

    Same property as ``test_no_federal_event_is_stated_as_having_happened_
    before_it_has``, second instrument. ``UPCOMING_APPLICATION_PUBLICATION_
    DATE`` is 2026-09-17 and today is at or after it, so this is green by the
    calendar; it is here so that the NEXT round's note, written the day the
    Fund announces and the day before the page goes live, goes red.
    """
    today = _eastern_date()
    published = _iso(rp.UPCOMING_APPLICATION_PUBLICATION_DATE)
    note = rp.round_provenance_note()
    stated = _claims_an_unhappened_event(
        note, published, today, claims=_APPLICATION_PRESENT_PERFECT_CLAIMS
    )
    assert not stated, (
        f"the note states {stated} while "
        f"UPCOMING_APPLICATION_PUBLICATION_DATE is "
        f"{rp.UPCOMING_APPLICATION_PUBLICATION_DATE} and today in "
        f"{_FEDERAL_TZ} is {today.isoformat()}: the event is "
        f"{(published - today).days} day(s) in the future."
    )
    # And the gate is not vacuous: the phrase it watches for is in the note.
    assert any(phrase in note for phrase in _APPLICATION_PRESENT_PERFECT_CLAIMS), (
        "the note no longer states the Application is published in the words "
        "this gate watches for; re-point _APPLICATION_PRESENT_PERFECT_CLAIMS "
        "at the sentence that now carries the claim, or the gate is dead."
    )


#: Words the note may NEVER render, in either branch of the derivation. Each
#: is a perishable negative this package has shipped and had to retract.
_PERISHABLE_NEGATIVES = (
    "NOT YET PUBLISHED",
    "APPLICATION HAS NOT",
    "NOT published",
    "unpublished",
    "on the day the Fund releases them",
    "most recent PUBLISHED",
)


def test_flipping_the_application_constant_flips_the_note(monkeypatch):
    """R3(a), TWO-SIDED: the constant governs the sentence, in both directions.

    THE DEFECT THIS PINS. Through 1.6.4 ``UPCOMING_APPLICATION_PUBLISHED``
    was declared in ``_round_provenance`` and read by nothing in it. Flipping
    it to True on 2026-09-17 would have changed no rendered word: a
    declaration shaped like a gate, governing nothing, beside a sentence that
    said the opposite of the constant's new value. The 1.6.4 gate on the
    constant (``test_the_round_state_is_pinned``) asserted the module agreed
    with itself and could not see that the note did not read the module.

    So this is not a presence check. It renders the note under BOTH values
    of the constant and asserts that paragraphs 0, 1 and 4 each say something
    different, that each value renders the sentence that value means, and
    that NEITHER branch renders a perishable negative -- the False branch
    speaks about this tool's own looking, dated, never about the world.

    ``monkeypatch.setattr`` on the module attribute is the right instrument:
    ``round_provenance_paragraphs`` reads the module global at call time, so
    the patched value is the one the sentence is derived from. If somebody
    re-plumbs the derivation through a default argument or an import-time
    copy, the False branch stops rendering and this fails -- which is the
    point.
    """
    frozen = _dt.date(2026, 9, 17)

    def render(value):
        monkeypatch.setattr(rp, "UPCOMING_APPLICATION_PUBLISHED", value)
        return rp.round_provenance_paragraphs(today=frozen)

    published = render(True)
    unconfirmed = render(False)

    # Both directions: every paragraph the derivation feeds moved.
    for index in (0, 1, rp.DEADLINES_PARAGRAPH_INDEX):
        assert published[index] != unconfirmed[index], (
            f"paragraph {index} renders the same text whether "
            "UPCOMING_APPLICATION_PUBLISHED is True or False. The constant "
            "governs nothing there, which is the 1.6.4 shape exactly."
        )
    # The paragraphs the derivation does NOT feed are untouched by the flip.
    for index in (rp.CERTIFICATION_PARAGRAPH_INDEX,
                  rp.PRIOR_ALLOCATEE_PARAGRAPH_INDEX):
        assert published[index] == unconfirmed[index], (
            f"paragraph {index} changed with UPCOMING_APPLICATION_PUBLISHED, "
            "and it is not about the Application at all"
        )

    # True renders the published fact, and where the materials are.
    assert "ALLOCATION APPLICATION AND ITS APPLICATION MATERIALS ARE PUBLISHED" \
        in published[0]
    assert rp.UPCOMING_APPLICATION_ANNOUNCEMENT_URL in published[0]
    assert "AVAILABLE NOW" in published[1]
    assert rp.UPCOMING_APPLICATION_PAGE_URL in published[1]
    assert "were confirmed published on" in published[rp.DEADLINES_PARAGRAPH_INDEX]
    assert "had not confirmed" not in " ".join(published)

    # False renders a DATED statement about this tool's own looking -- and
    # still points at where the materials will be -- never a negative about
    # the world.
    assert "had not confirmed publication" in unconfirmed[0]
    assert rp._us_date(rp.LAST_VERIFIED) in unconfirmed[0]
    assert rp.UPCOMING_APPLICATION_PAGE_URL in unconfirmed[1]
    assert "had not been confirmed by this tool" \
        in unconfirmed[rp.DEADLINES_PARAGRAPH_INDEX]
    assert "ARE PUBLISHED" not in " ".join(unconfirmed)
    assert "AVAILABLE NOW" not in " ".join(unconfirmed)

    # Neither branch may say the thing this package keeps having to retract.
    for branch_name, branch in (("True", published), ("False", unconfirmed)):
        joined = " ".join(branch)
        for phrase in _PERISHABLE_NEGATIVES:
            assert phrase not in joined, (
                f"with UPCOMING_APPLICATION_PUBLISHED = {branch_name} the note "
                f"renders {phrase!r}. This package may assert that something "
                "HAS happened; it may not assert that something has NOT."
            )

    # And the shipped value is the one whose sentence is true.
    monkeypatch.undo()
    assert rp.UPCOMING_APPLICATION_PUBLISHED is True
    assert rp.round_provenance_paragraphs(today=frozen) == published


def test_the_note_renders_no_perishable_negative():
    """Acceptance 2, as a gate rather than a grep: no rendered surface of the
    note asserts a perishable negative. Read off the live note so the check
    is on what ships, and off the constant's False branch in the test above
    so the derivation cannot smuggle one back in."""
    note = rp.round_provenance_note()
    for phrase in _PERISHABLE_NEGATIVES:
        assert phrase not in note, (
            f"round_provenance_note() renders {phrase!r}, a claim that can "
            "only go stale."
        )


# ---------------------------------------------------------------------------
# The network half -- a TOOL, not a gate
# ---------------------------------------------------------------------------

@pytest.mark.network
def test_live_cdfi_fund_check():
    """Ask cdfifund.gov the question no offline test can answer.

    Run it when the expiry fires::

        pytest -m network tests/test_round_provenance.py

    SKIPPED BY DEFAULT, and that is a real limitation rather than a
    configuration detail: a skipped test cannot fail in CI, so this is not a
    gate. Making CI depend on a federal website being reachable would produce
    red builds that say nothing about this repository, and a flaky gate is one
    people learn to ignore -- which is a worse outcome than an opt-in tool
    people run deliberately.

    RE-POINTED TWICE, AND BOTH TIMES IT HAD BEEN RIGHT TO GO RED. On
    2026-09-14 it asserted CY 2026 was not named on the program page; the
    NOAA published. Through 1.6.4 it asserted the Allocation Application
    Materials were ABSENT; they published on 2026-09-17, one day after the
    last check. Each time the assertion was a perishable negative, and each
    time it was the only sentence in the suite that could have told the
    truth -- when run.

    WHAT IT ASSERTS NOW IS POSITIVE AND MONOTONE: the program's "Step 2:
    Apply" page is reachable and links a CY 2026 Allocation Application. That
    is the fact paragraph 0 states and paragraph 1 points at, and it cannot
    go false by the calendar. It reads the PROGRAM PAGE, not the
    ``system/files`` upload path: nothing here depends on that path resolving
    (see ``UPCOMING_APPLICATION_PAGE_URL``). The "what has changed" question
    -- an amended Application, a moved deadline -- is a human's, and the
    expiry's failure message asks it.
    """
    import urllib.request

    request = urllib.request.Request(
        rp.UPCOMING_APPLICATION_PAGE_URL, headers={"User-Agent": "Mozilla/5.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            body = response.read().decode("utf-8", "replace")
    except Exception as exc:                      # pragma: no cover - network
        pytest.skip(f"cdfifund.gov unreachable ({exc}); no conclusion drawn")

    assert len(body) > 5_000, "application page returned too little to read"

    names_new_round = bool(re.search(r"CY\s*2026", body))
    links_application = bool(
        re.search(r"CY[\s_%-]*2026[^<]{0,160}Allocation[\s_%-]*Application",
                  body, re.I)
    )

    assert names_new_round, (
        f"the CDFI Fund's NMTC application page does not name "
        f"{rp.UPCOMING_ROUND} at all. Either the page moved -- check "
        f"{rp.PROGRAM_PAGE_URL} for where 'Step 2: Apply' went and update "
        "UPCOMING_APPLICATION_PAGE_URL -- or the site is serving something "
        "other than the program page."
    )
    assert links_application, (
        f"the application page names {rp.UPCOMING_ROUND} but does not link a "
        f"{rp.UPCOMING_ROUND} Allocation Application. The note states that "
        f"it published on {rp.UPCOMING_APPLICATION_PUBLICATION_DATE} "
        f"({rp.UPCOMING_APPLICATION_ANNOUNCEMENT_URL}), and a published "
        "federal document does not become unpublished -- so the page has "
        "been restructured or the link text changed. Read the page, find "
        "the Application, and update the constants and this pattern; do NOT "
        "flip UPCOMING_APPLICATION_PUBLISHED."
    )


def test_the_cadence_is_the_ruled_value():
    """1.7.4 (methodology v1 audit N3): the cadence is a ruled judgement, 30
    days, re-ruled for the post-close phase. ``= 45`` -- the alternative the
    methodology rejected -- passed every other gate (measured), so the ruling
    needs its own pin. A change is a methodology decision and lands here with
    its reason, not as a silent edit of the constant."""
    assert rp.RECHECK_CADENCE_DAYS == 30, rp.RECHECK_CADENCE_DAYS

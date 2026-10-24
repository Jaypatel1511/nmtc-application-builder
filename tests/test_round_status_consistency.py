"""ROUND-STATUS CLAIMS MUST AGREE WITH ``_round_provenance``'S CONSTANTS.

THE DEFECT THIS EXISTS FOR (1.6.2 -> 1.6.3)

1.6.2 was the release that corrected this package's round provenance. It
rewrote ``renderers/_round_provenance`` to say, in prose and in two new
constants, that the CY 2026 NOAA **is published** (Federal Register document
2026-18883, publication date 15 Sep 2026) while the CY 2026 Allocation
Application **is not**.

It left the opposite sentence live in a DIFFERENT module. The last sentence of
``renderers/_question_25.Q25_BASIS_TEXT`` still read::

    (The CY 2026 NOAA is not yet published.)

and that sentence reaches the reader FIRST in every one of the four formats,
measured against the published 1.6.2 wheel:

    format    the stale sentence          its own correction
    PDF       page 8 of 27                page 26 of 27
    Excel     'Q25 Basis Note'!A9         'Round Provenance'!A4
    Word      table 7 of 17, row 8        paragraph 149 of 149
    Markdown  line 130 of 445             line 443 of 445

Every gate in the suite was green. ``tests/test_round_provenance.py`` reads the
note ``_round_provenance`` renders and nothing else, so a round-status sentence
in another module was outside every scanner in the package.

AND THE FIRST VERSION OF THIS MODULE REPRODUCED THE DEFECT IT WAS WRITTEN FOR

1.6.3's build round shipped this selector::

    _STATUS_TOKEN = re.compile(r"\\b(?:published|publishes|publication)\\b")

and required a segment to match it BEFORE it could be required to be
classified. ``\\bpublished\\b`` cannot match inside ``unpublished`` -- ``n`` and
``p`` are both word characters, so there is no boundary between them. Measured:

    False | The CY 2026 NOAA remains unpublished.
    True  | (The CY 2026 NOAA is not yet published.)

Same claim, same falsity, same surface; one word of spelling decided whether
the gate existed. And the blind spot was OCCUPIED on the day it was written:
four round-status sentences in shipped source said "unpublished" and the gate
reported nothing about any of them while reporting "32 selected".

Widening the word list buys one round. ``released``, ``issued``, ``out``,
``available``, ``dropped``, ``live`` are all next, and every version of the
list fails SILENTLY -- which is the one property this gate exists to remove.

AND WIDENING IT NOW COSTS SOMETHING IT DID NOT COST BEFORE (1.6.3 fix round 3).
``_ASSERTION_SHAPE`` splices ``_STATUS_VOCABULARY.pattern`` in rather than
retyping it, so a word added to that list widens the HARD BAR on the ``()``
classification as well as the net. Widening the net only ever ADDS failures,
which is the design; widening the bar REMOVES legitimate ``()``
classifications. Measured on this tree: adding
``\\bout\\w*|\\bdropped\\b|\\blive\\w*`` -- three of the six words named just
above -- newly forbids "The CY 2026 Allocation Application is outlined in
Section B", "... is outside the scope of this tool", "... is out of scope for
Question 25" and "The CY 2026 NOAA is a live document", none of which assert
anything about publication. Nothing in this tree is affected today: 0 ``()``
registry entries are newly forbidden and none of the four
``_SHAPE_MUST_NOT_MATCH`` sentences newly match, which is why this is a carry
and not a defect. THE NEXT SPELLING ADDED MUST BE CHECKED AGAINST
``_SHAPE_MUST_NOT_MATCH`` AND THE ``QUOTED_HISTORY`` BUDGET, not only against
the corpus -- a shape false-positive has nowhere to go but ``QUOTED_HISTORY``,
which is capped at 6 with 3 used.

WHAT CHANGED, AND IT IS THE WHOLE POINT OF THIS MODULE

**Selection is on the SUBJECT, not on how the claim is spelled.** The subject
of these two constants is the UPCOMING ROUND, and the round has one name,
derived here from ``rp.UPCOMING_ROUND`` rather than typed. A segment that names
the round must be classified in ``ROUND_STATUS_CLAIMS`` no matter what it says
about it -- so a spelling nobody thought of cannot make a sentence invisible,
because nothing about the claim's wording is consulted to decide whether the
sentence is looked at.

Most registry entries are therefore ``()``: they name the round and assert
nothing about publication. That is correct, and it is the price of
completeness. Every key is a sentence about the live round that a human read
once.

    THE STATUS VOCABULARY IS STILL ON THE CRITICAL PATH FOR 20 OF THE 104
    SEGMENTS THIS GATE SELECTS, AND THE SENTENCE THAT USED TO STAND HERE SAID
    OTHERWISE. ``_STATUS_VOCABULARY`` appears in exactly two places: as net 3,
    an ADDITIONAL way into the corpus (an instrument word plus a status word
    is selected even where the round is not named), and as a COST on the
    ``()`` classification (a ``()`` segment carrying status vocabulary must
    carry a written reason, and may not match ``_ASSERTION_SHAPE`` at all).

    WHAT IS TRUE: a spelling missing from that list cannot hide a segment THAT
    NAMES THE ROUND. Nothing about the claim's wording is consulted for those,
    they are selected by net 1 and still have to be registered, and deleting a
    word cannot turn a red into a green for any of them. That is mutation M9,
    and it is the property this module was rewritten for.

    WHAT IS FALSE, AND WAS CLAIMED HERE THROUGH 1.6.3's FIRST FIX ROUND: that
    a missing spelling "can no longer hide anything". A segment that names an
    INSTRUMENT but not the round, inside a corpus item that does not name the
    round either, is selected BY SPELLING ALONE. Measured on this tree on
    2026-09-15 by partitioning ``selected()`` by the net that admitted each
    segment::

        104  distinct selected segments
         63  reachable through net 1 -- the segment names the round
         21  reachable ONLY through net 2 -- instrument, and the CONTAINING
             corpus item names the round
         20  reachable ONLY through net 3 -- INSTRUMENT + SPELLING, nothing
             else

    AND THE 20 INCLUDE THIS PACKAGE'S OWN AUTHORITY MODULE. 13 of them are in
    ``renderers/_round_provenance``, and 9 of those are f-string templates.
    That module DERIVES the round name from ``UPCOMING_ROUND`` instead of
    typing it -- this package's own mandated pattern -- so ``_python_literals``
    renders the interpolation as ``{}`` and the round token is GONE from the
    source segment::

        This tool encodes the {} NMTC Allocation Application, which is the
        most recent PUBLISHED Application and is {}...

    Nets 1 and 2 are structurally blind to the module that defines the
    constants. Those sentences are in this corpus only because they happen to
    contain ``publish`` / ``releas`` / ``open``.

    THE MITIGATING PROPERTY, WHICH IS REAL AND IS THE ONE TO RELY ON: the
    vocabulary cannot be NARROWED silently. Deleting a word that carries a
    net-3-only segment kills that segment's registry key, and
    ``test_every_registry_key_is_found_in_the_corpus`` goes red on a dead key.
    Measured by removing one alternative at a time and re-running
    ``selected()``: ``publish\\w*`` kills 9 keys, ``\\bopen\\w*`` 4,
    ``publicat\\w*`` 2, ``releas\\w*`` 1, ``issu\\w*`` 1 -- and
    ``\\bavailab\\w*`` kills NONE, so that one alternative can still be
    deleted
    today without anything going red. THE EXPOSURE IS THEREFORE TO NEW TEXT: a
    NEW sentence that names an instrument, sits in an item that does not name
    the round, and spells its status in a word nobody listed is not selected at
    all. Two such sentences were run against this tree by the 1.6.3 re-audit
    and the module reported 56 passed with both live -- see WHAT THIS GATE
    CANNOT SEE.

THE THREE WAYS IN

  1. The segment names ``rp.UPCOMING_ROUND``. This is the primary selector and
     it consults nothing about the claim.
  2. The segment names an instrument (NOAA / Allocation Application /
     Application Materials) and the corpus item CONTAINING it names the round.
     A docstring that says "CY 2026" in its first paragraph and "the NOAA" in
     its fourth is talking about the same round in both; this resolves that.
  3. The segment names an instrument and carries status vocabulary, wherever it
     is. The context-free net, and the only one the spelling list feeds.

THE TWO STAGES

STAGE 1, COMPLETENESS, is the stage that catches the NEXT one. A selected
segment that is not a key of ``ROUND_STATUS_CLAIMS`` FAILS, quoting itself and
asking to be classified.

STAGE 2, CORRECTNESS, asserts each classified claim's polarity against the
constant it is about. ``("NOAA", False)`` fails while
``UPCOMING_NOAA_PUBLISHED`` is ``True``.

WHAT THIS GATE CANNOT SEE -- read this before trusting it

  * IT READS SENTENCES. A round-status claim expressed as a table cell with no
    verb, as a bare date, as a number, or as a heading is invisible to it.

  * IT READS SOURCE, NOT BEHAVIOUR. String literals, docstrings and ``#``
    comments are all in the corpus -- a false comment is a false claim in
    shipped source, and ``renderers/_word_helpers``'s deliberate historical
    quotation of a superseded rendered value is registered ``()`` with its
    reason rather than excluded by dropping a whole syntactic class. But a
    sentence ASSEMBLED at run time from pieces that individually name nothing
    is not in this corpus. An f-string's interpolations become ``{}``.

  * A SEGMENT THAT NAMES NEITHER THE ROUND NOR AN INSTRUMENT IS NOT SELECTED.
    "It has not been released yet", standing alone in a docstring that never
    names CY 2026 and never names the NOAA, is outside all three nets. That
    part of the residual hole is a SUBJECT hole.

  * AND THE REST OF THE RESIDUAL HOLE IS A SPELLING HOLE. A segment that names
    an INSTRUMENT but not the round, in a corpus item that does not name the
    round either, is selected BY SPELLING ALONE -- net 3 is the only net that
    admits it, and 20 of the 104 segments selected on this tree are in that
    class (see the count above). A NEW sentence of that shape whose status
    word is not in ``_STATUS_VOCABULARY`` is invisible here, exactly the way
    ``unpublished`` was invisible to the build round's ``\\bpublished\\b``.
    PROVEN, not reasoned about: the 1.6.3 re-audit added two false sentences
    to this tree as a comment run in ``renderers/_methodology`` --

        # The NOAA has not dropped.
        # The Allocation Application went out last week.

    -- neither naming the round, neither carrying vocabulary, and this module
    reported 56 passed and the full suite 1844 passed with both live. RE-RUN
    ON THIS TIP, after fix round 2 widened ``_ASSERTION_SHAPE``: 58 and 1,846,
    still green with both sentences live. ``out`` and ``dropped`` are two of
    the six words the paragraph at the top of this docstring names as the next
    spellings.

  * THIS GATE'S SELECTOR AND THIS PACKAGE'S "DERIVE THE ROUND NAME, NEVER TYPE
    IT" RULE ARE MUTUALLY HOSTILE. That is a doctrinal tension, not a bug in
    either, and it is recorded here because it decides where this gate goes
    next. Net 1 is STRONGEST over source that hard-types "CY 2026" -- which is
    exactly the source the rest of this suite exists to eliminate. Every time
    somebody does the right thing and consolidates a typed round name into
    ``UPCOMING_ROUND``, that sentence's interpolation becomes ``{}``, it drops
    out of net 1, and it falls back on net 2 or net 3 -- or out of the corpus
    altogether. NOTHING GOES RED WHEN THAT HAPPENS: the gate's reach shrinks
    silently as the package gets cleaner. If that becomes load-bearing the fix
    is to RESOLVE the constants at scan time and read the sentence the reader
    gets, not to widen the word list again.

  * THE BASELINES ARE A FRESH RENDER, NOT A SNAPSHOT -- but of ONE FIXTURE.
    ``tests/test_rendered_output_baseline.py`` renders all four formats from
    its own fixed fixture on every run and fails on any changed line, so the
    four ``.txt`` files this module reads cannot silently drift from what the
    renderers produce. They are still one fixture: a sentence that renders only
    on a branch that fixture does not take is not in this corpus.

  * NOTHING IS EXCLUDED FROM THE SOURCE SCAN ANY MORE. 1.6.3's build round
    excluded ``_round_provenance.py`` as "the authority", on the stated grounds
    that "its text still reaches this gate through all four rendered
    baselines". That justification was false for the module's DOCSTRING, which
    renders nowhere, and the docstring carried round-status prose. The module
    is scanned. Its CONSTANTS are Python literals, not sentences, so scanning
    it costs a handful of registry entries and closes the hole.

  * IT PROVES INTERNAL AGREEMENT, NOT TRUTH. The constants are assertions
    somebody typed with a date on them, not measurements. This gate proves the
    package AGREES WITH ITSELF. Truth is a different gate and it already
    exists: ``tests/test_round_provenance.test_the_round_claim_has_not_expired``
    makes the claim EXPIRE (``RECHECK_AFTER``, which is ``LAST_VERIFIED``
    plus ``RECHECK_CADENCE_DAYS``).

MUTATIONS THIS GATE HAS BEEN SEEN TO FAIL UNDER -- a gate never seen to fail is
not evidence, so each is recorded with the command and the red count it
produced. They are in the 1.6.3 commit message.
"""
from __future__ import annotations

import ast
import io
import os
import re
import tokenize

import pytest

import nmtcapp
from nmtcapp.renderers import _round_provenance as rp

# ---------------------------------------------------------------------------
# THE CORPUS
# ---------------------------------------------------------------------------

#: The four rendered projections, beside this file. Fails closed if absent.
BASELINE_DIR = os.path.join(os.path.dirname(__file__), "rendered_baseline")
BASELINE_FORMATS = ("markdown", "word", "excel", "pdf")

#: The package source, located through the IMPORTED package rather than as
#: ``../nmtcapp`` -- so this reads the code actually under test whether the
#: suite runs from the repo, from an unpacked sdist, or against an install.
SOURCE_ROOT = os.path.dirname(os.path.abspath(nmtcapp.__file__))

#: ``streamlit_app/`` ships in the sdist and release.yml's sdist job copies it
#: out of the tarball, so a repo-relative path resolves in both places -- the
#: same resolution ``tests/test_cde_scoring_inputs`` uses, and for the same
#: reason it does NOT resolve ``nmtcapp/`` that way. It carried a false
#: round-status comment ("not yet open") on the day the round opened, and it
#: was in no scanner in this suite.
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STREAMLIT_ROOT = os.path.join(REPO_ROOT, "streamlit_app")

# ---------------------------------------------------------------------------
# SELECTION -- ON THE SUBJECT
#
# ``_ROUND_TOKEN`` is derived from ``UPCOMING_ROUND``, not typed, so the
# selector learns the next round's name instead of memorising this one's.
# ---------------------------------------------------------------------------

#: THE PRIMARY SELECTOR. Names the round => must be classified. Nothing about
#: the claim's wording is consulted.
_ROUND_TOKEN = re.compile(re.escape(rp.UPCOMING_ROUND))

#: The instruments whose publication the two constants are about.
_INSTRUMENT_TOKEN = re.compile(
    r"NOAA|Allocation Application|Application Materials"
)

#: PUBLICATION-STATUS VOCABULARY. Read this beside the docstring paragraph
#: above: it is NOT a condition of selection for anything that names the round.
#: It widens the net (instrument + status word, context-free) and it makes the
#: ``()`` classification cost a written argument. Both directions ADD failures.
#: ``publish`` is matched as a STEM WITHOUT A LEADING WORD BOUNDARY, which is
#: the specific thing the 1.6.3 build round got wrong: ``\bpublished\b`` cannot
#: match inside ``unpublished``.
_STATUS_VOCABULARY = re.compile(
    r"publish\w*|publicat\w*|releas\w*|issu\w*|\bopen\w*|\bavailab\w*",
    re.IGNORECASE,
)

#: The subjects a claim can be about, and the constant each is bound to.
SUBJECT_CONSTANTS = {
    "NOAA": "UPCOMING_NOAA_PUBLISHED",
    "APPLICATION": "UPCOMING_APPLICATION_PUBLISHED",
}

# ---------------------------------------------------------------------------
# SEGMENTATION
#
# THE CORPUS IS HARD-WRAPPED. markdown and pdf break sentences across lines, so
# a scan of raw lines misses every sentence that does not fit on one -- which is
# most of the round-provenance note. Whitespace is therefore collapsed.
#
# BUT COLLAPSING EVERYTHING WELDS UNRELATED RECORDS TOGETHER. Measured on this
# corpus: a flat collapse merged an Excel cell, a Word paragraph and a PDF page
# header into single pseudo-sentences, and selected 42 segments of which 14
# were welding artifacts -- a registry whose keys break whenever an unrelated
# cell moves, which is the recorded reason gates here get bypassed.
#
# So each projection's OWN record separators are honoured as block boundaries
# first, whitespace is collapsed WITHIN a block, and blocks are then split into
# sentences.
# ---------------------------------------------------------------------------

#: Page furniture and projection markers. Kept as blocks of their own rather
#: than dropped -- nothing in the corpus is invisible to this scan.
_STANDALONE = re.compile(
    r"^\s*(?:@@(?:PAGE|SHEET)\b.*|Page \d+|.*\|\s+CONFIDENTIAL)\s*$"
)
#: ``Sheet Name!A9|str|fmt=General|<the cell's text>``
_EXCEL_RECORD = re.compile(r"^[^|\n]+![A-Z]{1,3}\d+\|[^|]*\|fmt=[^|]*\|")
#: ``P|Style|<text>``, ``T6|R7|<cell>|<cell>``, ``HDR|<text>``, ``FTR|<text>``
_WORD_RECORD = re.compile(r"^(?:P\|[^|]*\||HDR\||FTR\||T\d+\|R\d+\|)")
#: markdown structure: blank line, heading, list item, table row
_MARKDOWN_BREAK = re.compile(r"^(?:\s*$|#{1,6} |\s*[-*] |\s*\d+\. |\|)")

#: Split after terminal punctuation, KEEPING any closing bracket or quote with
#: the sentence it belongs to. Longest lookbehind first; Python lookbehinds are
#: fixed-width, hence three alternatives rather than a quantifier.
_SENTENCE_BREAK = re.compile(
    r'(?<=[.!?]["\')\]]["\')\]])\s+'
    r'|(?<=[.!?]["\')\]])\s+'
    r'|(?<=[.!?])\s+'
)

#: Abbreviations whose full stop does not end a sentence. Every one of these is
#: present in this corpus: "5:00 p.m. ET on November 10, 2026", "U.S. Island
#: Areas", "printed pp. 38-41".
_ABBREVIATIONS = (
    "p.m.", "a.m.", "U.S.", "pp.", "e.g.", "i.e.", "No.", "Inc.", "vs.",
    "cf.", "approx.", "Fig.", "St.", "Mr.", "Ms.", "Dr.",
)


def _blocks(text: str):
    """Yield the text's own records: cells, paragraphs, pages, md blocks."""
    current = []
    for line in text.split("\n"):
        if _STANDALONE.match(line):
            if current:
                yield " ".join(current)
            yield line
            current = []
            continue
        record = _EXCEL_RECORD.match(line) or _WORD_RECORD.match(line)
        if record:
            if current:
                yield " ".join(current)
            current = [line[record.end():]]
            continue
        if _MARKDOWN_BREAK.match(line):
            if current:
                yield " ".join(current)
            current = [line] if line.strip() else []
            continue
        current.append(line)
    if current:
        yield " ".join(current)


def segments(text: str) -> list:
    """``text`` as whitespace-normalised sentences."""
    out = []
    for block in _blocks(text):
        block = re.sub(r"\s+", " ", block).strip()
        if not block:
            continue
        merged = []
        for part in _SENTENCE_BREAK.split(block):
            if merged and any(merged[-1].endswith(a) for a in _ABBREVIATIONS):
                merged[-1] = merged[-1] + " " + part
            else:
                merged.append(part)
        out.extend(part.strip() for part in merged if part.strip())
    return out


def _python_literals(path: str) -> list:
    """Every string literal and docstring in ``path``, implicit joins joined.

    ``ast`` rather than a regex over the raw file: implicit concatenation is
    how every long piece of rendered prose in this package is written, and the
    parser joins it exactly the way the interpreter does. An f-string's
    interpolations become ``{}`` -- this gate reads the sentence's WORDS, and a
    value it cannot evaluate is not one of them.
    """
    with io.open(path, encoding="utf-8") as fh:
        source = fh.read()
    found = []

    def walk(node):
        if isinstance(node, ast.JoinedStr):
            found.append("".join(
                value.value
                if isinstance(value, ast.Constant) and isinstance(value.value, str)
                else "{}"
                for value in node.values
            ))
            return
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            found.append(node.value)
            return
        for child in ast.iter_child_nodes(node):
            walk(child)

    walk(ast.parse(source, filename=path))
    return found


def _comment_blocks(path: str) -> list:
    """Every RUN of consecutive ``#`` comment lines in ``path``, joined.

    A false comment is a false claim in shipped source, so comments are in the
    corpus. They are joined by RUN rather than taken per line because comments
    here are hard-wrapped exactly as the prose is -- ``_round_provenance``'s
    own ``#:`` block splits one sentence across four lines, and four fragments
    are four unreadable registry keys instead of one sentence a human can
    classify. The leading ``#`` and the ``#:`` doc-comment marker are stripped.
    """
    runs = []
    current = []
    previous_line = None
    with io.open(path, "rb") as fh:
        for token in tokenize.tokenize(fh.readline):
            if token.type != tokenize.COMMENT:
                continue
            body = token.string.lstrip("#").lstrip(":").strip()
            if previous_line is not None and token.start[0] == previous_line + 1:
                current.append(body)
            else:
                if current:
                    runs.append(" ".join(current))
                current = [body]
            previous_line = token.start[0]
    if current:
        runs.append(" ".join(current))
    return runs


def source_files() -> list:
    """Every module the scan reads, sorted. NOTHING is excluded.

    ``nmtcapp`` through the installed package, ``streamlit_app`` through the
    repo root -- see the note on ``STREAMLIT_ROOT``.
    """
    paths = []
    for root in (SOURCE_ROOT, STREAMLIT_ROOT):
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if d != "__pycache__")
            for name in sorted(filenames):
                if name.endswith(".py"):
                    paths.append(os.path.join(dirpath, name))
    return sorted(paths)


def _label(path: str, kind: str) -> str:
    base = REPO_ROOT if path.startswith(REPO_ROOT + os.sep) else \
        os.path.dirname(SOURCE_ROOT)
    return os.path.relpath(path, base) + kind


#: THE CLOSED-STATE CORPUS ITEMS (1.7.4, methodology v2 G5-reg). The four
#: baselines render the note as of ``LAST_VERIFIED``, which is before the
#: application deadline, so the closed-state branch would reach this gate
#: only as f-string SKELETONS from the source scan -- never as rendered text
#: with its dates filled in. So the note is rendered here at three fixed
#: closed-state Eastern dates -- the day after the close, the 2027-01-14
#: none-after/due-today shape, and the every-passed shape -- and each is a
#: corpus item of its own, labelled ``closed_state_note/<iso>``. Typed dates,
#: not derived: moving one is a deliberate act that re-keys the registry.
CLOSED_STATE_DATES = ("2026-11-11", "2027-01-14", "2027-01-15")
CLOSED_STATE_LABEL = "closed_state_note/"


def _closed_state_items() -> list:
    """``[(label, note)]`` for each of ``CLOSED_STATE_DATES``."""
    import datetime as _datetime
    return [
        (CLOSED_STATE_LABEL + iso,
         rp.round_provenance_note(today=_datetime.date.fromisoformat(iso)))
        for iso in CLOSED_STATE_DATES
    ]


def corpus() -> list:
    """``[(label, text)]`` -- the four baselines, the note rendered at the
    closed-state dates, then every source item."""
    items = []
    for fmt in BASELINE_FORMATS:
        path = os.path.join(BASELINE_DIR, fmt + ".txt")
        assert os.path.exists(path), (
            f"no rendered baseline for {fmt} at {path}. This gate reads the "
            "rendered output through those four files; without them it would "
            "pass having examined no rendered text at all."
        )
        with io.open(path, encoding="utf-8") as fh:
            items.append((f"rendered_baseline/{fmt}.txt", fh.read()))
    items.extend(_closed_state_items())
    for path in source_files():
        for text in _python_literals(path):
            items.append((_label(path, ""), text))
        for text in _comment_blocks(path):
            items.append((_label(path, " [#]"), text))
    return items


def selected() -> list:
    """``[(label, segment)]`` -- every segment about the upcoming round.

    Three nets, described in the module docstring. ``finditer``, not
    ``search``: a segment carrying the tokens more than once is the normal case
    here and the scan must not stop at the first.
    """
    hits = []
    for label, text in corpus():
        names_round = bool(list(_ROUND_TOKEN.finditer(text)))
        for segment in segments(text):
            if list(_ROUND_TOKEN.finditer(segment)):
                hits.append((label, segment))
                continue
            if not list(_INSTRUMENT_TOKEN.finditer(segment)):
                continue
            if names_round or list(_STATUS_VOCABULARY.finditer(segment)):
                hits.append((label, segment))
    return hits


@pytest.fixture(scope="module")
def scan() -> list:
    return selected()


# ---------------------------------------------------------------------------
# THE REGISTRY
#
# Keyed on the EXACT normalised segment. Each value is the tuple of claims that
# segment makes: ``(subject, asserts_published)`` pairs, where subject is
# "NOAA" or "APPLICATION". ``()`` means the segment asserts nothing about
# either constant.
#
# MOST ENTRIES ARE ``()`` AND THAT IS THE DESIGN, NOT A FAILURE OF IT. Stage 1
# selects on the SUBJECT — a segment that names the upcoming round is read,
# whatever it says — so the registry holds every sentence in the rendered
# output, the package source and the Streamlit app that mentions the round.
# The live counts are printed by ``python -m tests.test_round_status_consistency
# --counts`` and are NOT typed here: this comment said "166 segments, of which
# 27 carry claims" from R1 through 1.7.3 while the tree had 171 and 28 (the
# round-close methodology measured it), the same stale-count shape this
# repository keeps producing. Most entries assert nothing. The alternative,
# requiring a publication word
# before a sentence is looked at, is what shipped in the build round and it
# was blind to four sentences in this tree on the day it was written.
#
# A ``()`` entry that carries publication-status vocabulary costs a written
# reason in ``NON_CLAIM_REASONS``; one that carries none is free, because
# there is nothing in it to argue about.
#
# A segment can make BOTH claims -- the note's provenance sentence states the
# NOAA's publication date and the Application's absence in one breath -- so the
# value is a tuple rather than a single pair.
#
# THE COMMENTS ABOVE EACH KEY ARE THE CORPUS MEMBERS IT WAS FOUND IN, recorded
# so a reviewer can see at a glance which surfaces a sentence reaches. They are
# not read by any assertion; test_every_registry_key_is_found_in_the_corpus
# re-derives the live answer. A label ending " [#]" is a ``#`` comment run.
# ---------------------------------------------------------------------------

ROUND_STATUS_CLAIMS = {
    # nmtcapp/renderers/_round_provenance.py
    '* none after, one due today: "NO CY 2026 DEADLINE ...':
        (),

    # closed_state_note/2026-11-11, closed_state_note/2027-01-14, closed_state_note/2027-01-15, rendered_baseline/excel.txt, rendered_baseline/markdown.txt, rendered_baseline/pdf.txt, rendered_baseline/word.txt
    'AND IF YOU ARE A PRIOR ALLOCATEE APPLYING IN CY 2026, TABLE 1 SETS DATES OF ITS OWN: any prior Allocatee that requires action by the CDFI Fund in order to meet the Qualified Equity Investment (QEI) issuance thresholds published in the CY 2026 NOAA must submit a CDE Certification Application for its Subsidiary CDE(s) through AMIS by 11:59 p.m. ET on September 22, 2026, and any Allocation Agreement amendment request to add Subsidiary CDEs by 11:59 p.m. ET on November 3, 2026.':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    'AND IF YOU ARE A PRIOR ALLOCATEE APPLYING IN {}, TABLE 1 SETS DATES OF ITS OWN: any prior Allocatee that requires action by the CDFI Fund in order to meet the Qualified Equity Investment (QEI) issuance thresholds published in the {} NOAA must submit a CDE Certification Application for its Subsidiary CDE(s) through AMIS by {}, and any Allocation Agreement amendment request to add Subsidiary CDEs by {}.':
        (('NOAA', True),),

    # closed_state_note/2026-11-11
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS).':
        (),

    # closed_state_note/2027-01-14
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees].':
        (),

    # closed_state_note/2027-01-15
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically via AMIS) [prior Allocatees].':
        (),

    # closed_state_note/2027-01-14
    'As of January 14, 2027 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        (),

    # closed_state_note/2027-01-15
    'As of January 15, 2027 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        (),

    # closed_state_note/2026-11-11
    'As of November 11, 2026 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        (),

    # rendered_baseline/excel.txt, rendered_baseline/markdown.txt, rendered_baseline/pdf.txt, rendered_baseline/word.txt
    'As of October 8, 2026 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'As of {} (Eastern), this tool encodes the {} NMTC Allocation Application, which is {} (it opened {}, closed {}, and was awarded {} with $10 billion in allocation authority).':
        (),

    # closed_state_note/2026-11-11, closed_state_note/2027-01-14, closed_state_note/2027-01-15
    "But it is a PROXY for the CY 2026 instrument, not that instrument, and the CY 2026 Application Materials were published at https://www.cdfifund.gov/programs-training/programs/new-markets-tax-credit/apply-step (confirmed October 8, 2026): every round-specific figure in this document must be re-verified against the Application Materials of the round you file into — specifically: the allocation authority and the number of awards available; the CDE certification deadline for eligibility; Question 25's QLICI-denominated commitment levels, its area-type lists and its ladder; Question 22's QLICI-denominated Non-Metropolitan minimum and maximum; Question 15's product-flexibility ladder; the scoring thresholds — as of October 8, 2026 this tool had not found a published CY 2026 Review Process, and the thresholds this document applies are the CY 2024-2025 Review Process's.":
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    'Closed: where the CY 2026 materials WERE published, with the date this tool confirmed it -- a monotone claim.':
        (('APPLICATION', True),),

    # closed_state_note/2027-01-15
    'EVERY CY 2026 DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED AS OF THE EASTERN DATE THIS DOCUMENT WAS GENERATED, January 15, 2027.':
        (),

    # rendered_baseline/pdf.txt
    'Every one of these dates is set by the NOAA, none is a figure this tool computes, and':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'From the day after the Table 1 application deadline the note renders a CLOSED branch, selected by one named, day-level, Eastern predicate (``application_deadline_passed``): paragraph 0 states, dated, that the Table 1 deadline HAS PASSED and that this tool states no award date or outcome; paragraph 1 says where the CY 2026 materials WERE published; paragraph 4 counts only rows strictly after today, gives a row due today its own group, and attributes the prior-Allocatee reading of section III.A.6(a) to this tool ("as this tool reads it").':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    "It is scoped to one APPLYING IN CY 2026, and the eligibility-condition reading of section III.A.6(a) is attributed to this tool, because no file in this repository carries that section's text.":
        (),

    # closed_state_note/2027-01-14
    'NO CY 2026 DEADLINE IN TABLE 1 OF THE NOAA FALLS AFTER THE EASTERN DATE THIS DOCUMENT WAS GENERATED, January 14, 2027.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'OPEN (through the application-deadline date): unchanged from 1.7.3 -- the round has opened, the NOAA is published, applications are due at the Table 1 time.':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    'Paragraph 3: the rows Table 1 sets for a prior Allocatee applying in CY 2026, each with ITS date.':
        (),

    # closed_state_note/2027-01-14
    'THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, 5:00 p.m. ET on November 10, 2026, HAS PASSED as of January 14, 2027 (Eastern).':
        (),

    # closed_state_note/2027-01-15
    'THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, 5:00 p.m. ET on November 10, 2026, HAS PASSED as of January 15, 2027 (Eastern).':
        (),

    # closed_state_note/2026-11-11
    'THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, 5:00 p.m. ET on November 10, 2026, HAS PASSED as of November 11, 2026 (Eastern).':
        (),

    # closed_state_note/2027-01-14
    'THE CY 2026 APPLICATION DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED AS OF January 14, 2027 (Eastern).':
        (),

    # closed_state_note/2026-11-11
    'THE CY 2026 APPLICATION DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED AS OF November 11, 2026 (Eastern).':
        (),

    # closed_state_note/2026-11-11
    'THE CY 2026 DEADLINES STILL AHEAD, COMPUTED FROM TABLE 1 OF THE NOAA AGAINST THE EASTERN DATE THIS DOCUMENT WAS GENERATED, November 11, 2026: 2 of the 10 deadlines in Table 1 are still ahead after today — QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically via AMIS) [prior Allocatees].':
        (('NOAA', True),),

    # rendered_baseline/excel.txt, rendered_baseline/markdown.txt, rendered_baseline/pdf.txt, rendered_baseline/word.txt
    'THE CY 2026 DEADLINES STILL AHEAD, COMPUTED FROM TABLE 1 OF THE NOAA AGAINST THE EASTERN DATE THIS DOCUMENT WAS GENERATED, October 8, 2026: 6 of the 10 deadlines in Table 1 are still ahead after today — Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically via AMIS) [prior Allocatees].':
        (),

    # closed_state_note/2026-11-11, closed_state_note/2027-01-14, closed_state_note/2027-01-15
    'THE CY 2026 ROUND HAS OPENED: the CY 2026 NOAA IS PUBLISHED — Federal Register document 2026-18883, publication date September 15, 2026 — and it makes $5 billion available.':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    'THE {} ROUND HAS OPENED: the {} NOAA IS PUBLISHED — Federal Register document {}, publication date {} — and it makes {} available':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The NMTC Review Process is an AWARD document, published with the award announcement: the one date this package carries itself is ``CITED_ROUND_TIMELINE["awarded"]`` (CY 2024-2025, 23 Dec 2025); the R1 build prompt reports the same same-day pattern for CY 2022 (22 Sep 2023) and CY 2023 (19 Sep 2024) from the CDFI Fund\'s Step 3 | Award Announcement page, and reports a stated CY 2026 award timing -- not re-verified by this tool, not in the NOAA\'s Federal Register text nor news/741 (both searched 2026-09-18), and contradicted between two Fund pages at the 1.7.3 re-check (the CHANGELOG records both phrasings; this package renders neither).':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The Table 1 rows this tool reads section III.A.6(a) of the NOAA as making ELIGIBILITY conditions on a CY 2026 applicant that is a prior Allocatee (see ``AUDIENCE_PRIOR_ALLOCATEE`` above and CHANGELOG 1.6.4).':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "The retrieval evidence is older and lives in its own constants: the NOAA's Table 1 was read row by row from the Federal Register's raw-text endpoint on 2026-09-16 (the excerpt beside ``tests/test_noaa_table_1``), and the CY 2026 Application PDF was retrieved and read on ``UPCOMING_APPLICATION_RETRIEVED_DATE``.":
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "The round the note's CY 2026 facts describe.":
        (),

    # closed_state_note/2027-01-14
    'The row dated January 14, 2027 is tagged for prior Allocatees because section III.A.6(a) of the NOAA, as this tool reads it, makes it an eligibility condition on a CY 2026 applicant that is a prior Allocatee.':
        (),

    # closed_state_note/2026-11-11
    'The rows dated January 7, 2027 and January 14, 2027 are tagged for prior Allocatees because section III.A.6(a) of the NOAA, as this tool reads it, makes them eligibility conditions on a CY 2026 applicant that is a prior Allocatee.':
        (),

    # closed_state_note/2026-11-11, closed_state_note/2027-01-14, closed_state_note/2027-01-15, rendered_baseline/excel.txt, rendered_baseline/markdown.txt, rendered_baseline/pdf.txt, rendered_baseline/word.txt
    'The thresholds are conditions which section III.A.6(a) of the NOAA, as this tool reads it, makes eligibility conditions on a CY 2026 applicant that is a prior Allocatee, with their own deadlines, both after the application deadline: the Table 2 share of prior-round QEIs must be finalized, and the required share of them used to make QLICIs, by 11:59 p.m. ET on January 7, 2027, and those QEIs reported and QLICIs certified in AMIS by 11:59 p.m. ET on January 14, 2027.':
        (),

    # closed_state_note/2026-11-11, closed_state_note/2027-01-14, closed_state_note/2027-01-15
    'This tool states no award date and no award outcome for the CY 2026 round.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'What a CDE must re-verify against the CY 2026 Application Materials, which were published at ``UPCOMING_APPLICATION_PAGE_URL``.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    "What it reads is recorded in the CHANGELOG entry that moves this value (1.7.3's is the model): the Step 2: Apply page and the dates of the materials it links, the CDFI Fund news feed for anything newer than ``UPCOMING_APPLICATION_ANNOUNCEMENT_URL``, a Federal Register search for corrections to the NOAA, and the Step 3: Award Announcement page (RECHECK_ITEMS item 6).":
        (),

    # nmtcapp/renderers/_round_provenance.py
    'and the {} Application Materials were published at {} (confirmed {}): every round-specific figure in this document must be re-verified against the Application Materials of the round you file into':
        (('APPLICATION', True),),


    # nmtcapp/renderers/_round_provenance.py
    '* The CY 2026 **NOAA** is **PUBLISHED** -- Federal Register document 2026-18883, filed 14 Sep 2026 08:45 ET, publication date 15 Sep 2026.':
        (("NOAA", True),),

    # nmtcapp/renderers/_round_provenance.py
    '**The CY 2024-2025 Application is not unreliable.** It is a real federal instrument, retrieved and hash-verified, and it is the best available basis for preparing a CY 2026 application.':
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    '*Both instruments re-opened and text-extracted locally with pypdf on 2026-08-22 for the two citations added above — Review Process, 7pp, 187,497 bytes, SHA-256 `ad0dc777eab0dc8cf437d970418bcdbea8403eb99b79dd1662f4ce94eab98749`; Allocation Application, 142pp, 1,525,626 bytes, SHA-256 `0280c6bc7b35f6015e2c2b1be4b1c07b3864f2dcbaeadfbbbf8bded8de12834f`.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'Aggregate allocation authority the CY 2026 NOAA makes available.':
        (),

    # nmtcapp/renderers/_word_helpers.py [#]
    'An 80-char cut with an ellipsis silently removed the tail of any long cell — including Section B\'s severe-distress row, whose value ended "…Review Process; the CY 2026 NOAA is not yet published)".':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'An annual-rate comparison would be a NEW inference, and this package does not make those; the NOAA states an amount and does not compare it to anything.':
        (),

    # rendered_baseline/markdown.txt
    "Application Round: CY 2026 Requested Allocation: **$70,000,000** Prepared: <RUNDATE> Readiness Grade: **B** (84.9/100 — this tool's own unsourced house heuristic, not a CDFI Fund evaluation)":
        (),

    # rendered_baseline/word.txt
    'Application Round:|CY 2026':
        (),

    # rendered_baseline/excel.txt
    # 1.7.1 R6: the footer gained the package stamp the other three formats carry.
    'CONFIDENTIAL — Great Lakes Regional Capital CDE, LLC — NMTC CY 2026 — Generated <RUNDATE> by nmtc-application-builder v<VERSION>':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'CY 2026':
        (),

    # streamlit_app/utils.py
    'CY 2026 will make 5 billion available".':
        (),

    # rendered_baseline/excel.txt
    "CY 2026 | Prepared: <RUNDATE> | Readiness Grade: B (84.9/100) — this tool's own unsourced house heuristic, not a CDFI Fund evaluation":
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'Carried as the rendered string because the note states it as prose, and it is the one CY 2026 figure the NOAA settles; every OTHER round-specific figure in this package is still CY 2024-2025 and ``RECHECK_ITEMS`` still says so.':
        (),

    # rendered_baseline/pdf.txt
    'Dominant Sector Affordable Housing Total Jobs to Be Created 532 Sector Diversity Score 93.8/100 QEI Deployment Strategy and Timeline Great Lakes Regional Capital CDE, LLC targets a CY 2026 award.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Every round-specific citation in this package names the **CY 2024-2025** NMTC Allocation Application, and names it the way you name a live instrument.':
        (),

    # rendered_baseline/pdf.txt
    'Executive Summary Great Lakes Regional Capital CDE, LLC respectfully requests $70.0 million in New Markets Tax Credit allocation for CY 2026.':
        (),

    # rendered_baseline/word.txt
    'FTR| | Great Lakes Regional Capital CDE, LLC — NMTC CY 2026 Application | CONFIDENTIAL':
        (),

    # rendered_baseline/word.txt
    'Great Lakes Regional Capital CDE, LLC requests $70.0 million in New Markets Tax Credit allocation for CY 2026.':
        (),

    # rendered_baseline/markdown.txt
    'Great Lakes Regional Capital CDE, LLC respectfully requests $70.0MM in New Markets Tax Credit allocation for application round CY 2026.':
        (),

    # rendered_baseline/markdown.txt
    # rendered_baseline/word.txt
    'Great Lakes Regional Capital CDE, LLC targets a CY 2026 award.':
        (),

    # rendered_baseline/excel.txt
    'Great Lakes Regional Capital CDE, LLC | CY 2026 | Generated <RUNDATE>':
        (),

    # rendered_baseline/pdf.txt
    'Great Lakes Regional Capital CDE, LLC — NMTC CY 2026 Application | CONFIDENTIAL':
        (),

    # rendered_baseline/pdf.txt
    'Great Lakes Regional Capital CDE, LLC — NMTC CY 2026 | CONFIDENTIAL':
        (),

    # nmtcapp/renderers/_methodology.py
    'It said only that the CY 2026 NOAA was unpublished.':
        (),

    # rendered_baseline/pdf.txt
    "NEW MARKETS TAX CREDIT ALLOCATION APPLICATION Great Lakes Regional Capital CDE, LLC Application Round: CY 2026 Requested NMTC Allocation: $70,000,000 Preparation Date: <RUNDATE> Readiness Assessment: Grade B — 84.9/100 (this tool's own unsourced house heuristic, not a CDFI Fund evaluation) Contact: Dana Okonkwo | dokonkwo@greatlakesregional.example.org | 216-555-0142 CONFIDENTIAL — Prepared for CDFI Fund Review Only | Do Not Distribute Without CDE Authorization":
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Non-Metropolitan county designations under the CY 2026 NOAA follow OMB Bulletin 20-01, applied using 2020 census tracts.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Recorded here because it is a CY 2026 fact this module is the right place to hold; it changes no figure in this package and is not rendered into the note.':
        (),

    # nmtcapp/core/application_round.py
    'Replacing "CY2025" with "CY 2026" would swap a false claim for an unverified one — a guess about the reader\'s own submission, rendered as fact, with nothing on the page to say it was guessed.':
        (),

    # nmtcapp/core/application_round.py
    'Running header/footer phrase — "NMTC CY 2026" or just "NMTC".':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'THE CY 2026 FACTS, AND WHERE THEY CAME FROM':
        (),

    # nmtcapp/data/historical_awards.py
    'THIS IS A RECORD, NOT A FORECAST: neither the CDFI Fund nor this tool publishes an expected acceptance rate for any future round, and CY 2026 is a $5 billion single round.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    "That the qualifying set is closed is this package's inference, not the NOAA's statement.":
        (),

    # nmtcapp/intelligence/recommendations.py
    "The CDFI Fund publishes no 'Special Targeting' criterion and no bonus points for it: the CY 2024-2025 NOAA sets out exactly two statutory priorities under IRC §45D(f)(2), worth ten additional points in total, and this tool scores both of them elsewhere.":
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    'The CDFI Fund publishes no percentage here, and its test is not a percentage at all.** Question 23 of the CY 2024-2025 Allocation Application (p.34) is a dropdown: *"Does the Applicant intend to use substantially all of the proceeds of its QEIs to make QLICIs in one or more businesses in which persons Unrelated to the Applicant hold the majority equity interest?':
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    'The CDFI Fund publishes no such criterion and no bonus points for it.** The CY 2024-2025 NOAA (89 FR 92283, 21 Nov 2024), section V.B(b), sets out the complete set of additional points under IRC §45D(f)(2): *"the CDFI Fund will ascribe additional points to entities that meet one or both of the statutory priorities"* — a DBC track record (up to five points) and Investments in Unrelated Entities (five points) — *"Thus, Applicants that meet the requirements of both priority categories can receive up to a total of ten additional points."* Two priorities, ten points, and both are scored separately under Priority Points below.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The CY 2026 NOAA, pinned to its Federal Register identity rather than to a page that can be re-edited underneath a citation.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    "The CY 2026 deadlines are Eastern Time deadlines, so answering with this machine's local date would be wrong by up to a day on the day it matters most.":
        (),

    # nmtcapp/data/schema.py [#]
    "The Fund's published threshold on distress targeting is SEVERE_DISTRESS_MIN_PCT (0.85) in nmtcapp/data/benchmark_thresholds.py, sourced to the CY 2024-2025 NMTC Allocation Application Review Process — use that one for anything a CDE submits, and cite the round it belongs to.":
        (),

    # nmtcapp/renderers/_round_provenance.py
    "The NOAA carries the allocation authority, the application deadline and the certification rule; it does NOT carry Question 25's ladder, Question 22's Non-Metropolitan bounds, Question 15's product-flexibility ladder or the Review Process thresholds.":
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The NOAA states TWO eligibility routes.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The NOAA\'s cure language carries "except, if necessary and at the request of the CDFI Fund", and it governs missing materials inside a SUBMITTED application -- a different object from the certification eligibility this paragraph is about.':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'The Review Process is a SUMMARY of how the Fund scores; the Allocation Application is the INSTRUMENT the Applicant fills in, and the sweep never opened it for this question.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The earliest CY 2026 deadline that has NOT yet passed, or ``None``.':
        (),

    # streamlit_app/pages/1_Pipeline_Analyzer.py
    'The published CY 2024-2025 bar for full Community Outcomes credit is 85% of QLICIs in areas of higher distress (Allocation Application, Question 25(a)) — **a share of QLICIs, while the bars above are shares of QEI**.':
        (),

    # streamlit_app/utils.py [#]
    'This line applied SAMPLE_APPLICATION_ROUND unconditionally, so a real upload got "CY 2026" asserted onto every generated document.':
        (),

    # streamlit_app/pages/2_Win_Alignment_Scorer.py [#]
    "This page names CY 2024-2025 four times -- in its title docstring, in the sentence under the heading, in the sidebar's Highly Qualified citation and in the sub-score disclosure -- and said nothing about that round being closed and awarded on 23 Dec 2025, or about CY 2026 at all.":
        (),

    # nmtcapp/intelligence/recommendations.py
    'This surface cited the CY 2024-2025 Review Process thirteen times on a single run and said nothing about that round being closed and awarded, or about CY 2026 at all.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Two statements went past the NOAA and are gone:':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "WHETHER THE UPCOMING ROUND'S NOAA HAS PUBLISHED -- and, SEPARATELY, whether the Allocation Application has.":
        (),

    # nmtcapp/renderers/_round_provenance.py
    'What is left is arithmetic on two dates the NOAA does state: the AMIS window closed, and the as-of date has arrived.':
        (),

    # streamlit_app/utils.py [#]
    'What it names today is CY 2026 — its NOAA published 15 Sep 2026, applications due 10 Nov 2026, and the round a CDE using this tool would in fact enter.':
        (("NOAA", True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    '``NOAA_PUBLICATION_DATE`` is an AS-OF date: it fixes whose certification counts, and no reader can act on it on the day.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    '``UPCOMING_MATERIALS_PUBLISHED = False`` rendered the sentence "The CY 2026 Allocation Application and NOAA are NOT YET PUBLISHED".':
        (),

    # streamlit_app/utils.py [#]
    '``data/historical_awards`` records that "CY 2026 is a $5 billion single round" -- $5B is the national allocation authority competed in one round, across every applicant.':
        (),

    # nmtcapp/core/application_round.py
    '``noun`` preserves each renderer\'s own phrasing -- the Markdown builder says "for application round CY 2026" where Word and PDF say "for CY 2026".':
        (),

    # nmtcapp/core/application_round.py
    'allocation_round_clause("CY 2026") # \' for CY 2026\' allocation_round_clause("CY 2026", "application round ") # \' for application round CY 2026\' allocation_round_clause(None, "application round ") # \'\'':
        (),

    # nmtcapp/core/application_round.py
    'is_round_specified("CY 2026") # True':
        (),

    # ---- 1.6.4: Table 1 carried, the note computed against it ----

    # nmtcapp/renderers/_round_provenance.py
    '"THE ONLY CY 2026 DEADLINE YOU CAN STILL MISS IS THE APPLICATION DEADLINE" was a typed sentence through 1.6.3, and it was true on no day: on the day it shipped, eight of Table 1\'s ten rows were still ahead.':
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'An organization that did neither CANNOT APPLY IN CY 2026.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    "And it stopped there: the QEI issuance thresholds those actions exist to meet are ELIGIBILITY conditions on a prior Allocatee's CY 2026 application with two more Table 1 dates of their own, both in January 2027, both after the application deadline.":
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'Every one of these dates is set by the NOAA, none is a figure this tool computes, and nothing in this document moves them.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'Every row is addressed to an applicant -- the table is headed "Critical Deadlines for Applicants" -- but five of the ten bind only an applicant that is a PRIOR ALLOCATEE: the Subsidiary CDE and Allocation Agreement rows, and the two January 2027 rows, which section III.A.6(a) of the NOAA makes ELIGIBILITY conditions on such an applicant (finalize the Table 2 share of prior-round QEIs and make the QLICIs by 7 Jan 2027, report and certify them in AMIS by 14 Jan 2027, or the CY 2026 application is ineligible).':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'Everything below that names a CY 2026 deadline is derived from here.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Section III.A.6(a) of the NOAA.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "TABLE 1 OF THE CY 2026 NOAA, EVERY ROW, IN THE INSTRUMENT'S ORDER (1.6.4).":
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'THE CY 2026 CDE CERTIFICATION RULE HAS TWO ROUTES, AND THE SECOND HAS A DATE IN TABLE 1 OF THE NOAA.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The NOAA had been opened three times in the 1.6.2 and 1.6.3 cycles, and each time only the field being looked for was read.':
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'The QEI issuance thresholds themselves are in Table 2 of the NOAA, Federal Register document 2026-18883; this tool neither computes them nor reproduces them.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The QEI issuance thresholds themselves are in Table 2 of the NOAA, Federal Register document {}; this tool neither computes them nor reproduces them.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "The note then said, in capitals and in all four formats, that an organization not certified by 31 Aug CANNOT APPLY IN CY 2026, for the six days between 16 Sep and the window's actual close.":
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "They are NOT post-award obligations of the CY 2026 round, and the note must not present them as nobody's.":
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "Through 1.6.3 this module carried TWO of these ten dates, and the CDE certification one was 2026-08-31 -- the date in the CDFI Fund's 12 Aug 2026 PRE-ANNOUNCEMENT (cdfifund.gov/news/738), which the NOAA superseded with 2026-09-22 on the day it published.":
        (('NOAA', True),),

    # rendered_baseline/pdf.txt — 1.7.1 R4 re-flowed the methodology paragraph
    # from the URL line onward and this sentence now straddles a page break, so
    # the segmenter cuts it at the block boundary. Same sentence, same claim.
    "To be eligible to apply in CY 2026 an organization must EITHER already be a certified CDE as of the NOAA's Federal Register publication date, September 15, 2026, OR submit its CDE Certification Application through AMIS by 11:59 p.m. ET on September 22,":
        (('NOAA', True),),

    # nmtcapp/renderers/pdf_builder.py [#] — 1.7.1 R4, a comment about a URL's
    # width; names the round's instrument, asserts nothing about its status.
    'ReportLab\'s default splitLongWords=1 cuts a word wider than the line at whatever character fits: the CY 2026 Application Materials URL — the one link the round-provenance note tells the reader to re-verify against — rendered as ".../pro" / "grams-training/..."':
        (),

    # nmtcapp/renderers/pdf_builder.py — 1.7.1 R4, _fit_urls's docstring.
    'The CY 2026 Application Materials URL is 426.7 pt at the 11 pt body size and the portrait column inside the frame padding is 420 pt: whole, it hangs 0.7 pt past the frame edge, and ``tests/test_render_frame_geometry`` says so.':
        (),

    # nmtcapp/renderers/_document_properties.py — 1.7.1 R7, an example title.
    '``"<CDE name> — NMTC CY 2026 Allocation Application"``, round permitting.':
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    "To be eligible to apply in CY 2026 an organization must EITHER already be a certified CDE as of the NOAA's Federal Register publication date, September 15, 2026, OR submit its CDE Certification Application through AMIS by 11:59 p.m. ET on September 22, 2026.":
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    "To be eligible to apply in {} an organization must EITHER already be a certified CDE as of the NOAA's Federal Register publication date, {}, OR submit its CDE Certification Application through AMIS by {}.":
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    "**The NOAA says 22 September.** August 31 was the date in the CDFI Fund's 12 Aug 2026 pre-announcement (``news/738``); the NOAA superseded it on publication, and for the six days from 16 Sep the package told eligible applicants they were excluded from a window that was still open.":
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    'It makes $5 billion in aggregate allocation authority available and sets, in its Table 1, ten deadlines from 22 Sep 2026 (CDE certification) through 10 Nov 2026 (the application) to 14 Jan 2027 -- carried whole in ``NOAA_TABLE_1`` below.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'So Table 1 is CARRIED, every row, as ``NOAA_TABLE_1``; the two deadlines the note names by role are lookups into it; ``HARD_EXTERNAL_DEADLINES`` is derived from it; paragraphs 2-4 of the note are COMPUTED against the Eastern date so "still ahead" and "has passed" are true on both sides of every row; and ``tests/test_noaa_table_1`` compares the constant to the Federal Register\'s own typesetting of the table, carried verbatim in ``tests/noaa_2026_18883_table_1.txt``, rather than to prose derived from the constant.':
        (),

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'The NOAA adds that the CDFI Fund will not provide allocation authority to an Applicant that is not certified as a CDE.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'The NOAA was opened three times in the 1.6.2 and 1.6.3 cycles and each time only the field being looked for was read -- that it exists, that it is $5 billion, that applications close 10 Nov.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Through 1.6.3 the CDE certification deadline was ``2026-08-31``, and the note said, in capitals and in all four formats, that an organization not certified by then CANNOT APPLY IN CY 2026.':
        (),


    # ---- 1.6.5: the Application published; monotone claims only ----

    # nmtcapp/renderers/_round_provenance.py
    '* The CY 2026 **Allocation Application** and its Application Materials are **PUBLISHED** -- released by the CDFI Fund on 17 Sep 2026 (cdfifund.gov/news/741) together with the Application FAQs, the Application Roadmap Presentation and the AMIS Navigation Guide, all linked from the program\'s "Step 2: Apply" page.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    '**That was the correct engineering choice.** There was no other defensible one, and a tool that declined to encode any instrument until the CY 2026 one appeared would have been useless during exactly the window a CDE needed it.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'As of {} this tool had not confirmed publication of the {} Allocation Application or its Application Materials, so the instrument encoded here is still the {} one.':
        (),

    # nmtcapp/renderers/_question_25.py
    'CY 2024-2025 is CLOSED — it was awarded 23 Dec 2025 — and the CY 2026 Application published on 17 Sep 2026 (1.6.5).':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    "Paragraph 0 states that the CY 2026 Application IS published and that this tool STILL encodes CY 2024-2025; paragraph 1 points at where the CY 2026 materials are; paragraph 4's provenance says when the publication was confirmed.":
        (('APPLICATION', True),),

    # rendered_baseline/excel.txt / markdown.txt / pdf.txt / word.txt
    'Provenance: the CY 2026 NOAA is Federal Register document 2026-18883, filed September 14, 2026 and published September 15, 2026; the CY 2026 Application Materials were confirmed published on October 8, 2026.':
        (('NOAA', True), ('APPLICATION', True)),

    # nmtcapp/renderers/_round_provenance.py
    'Provenance: the {} NOAA is Federal Register document {}, filed {} and published {}; {}.':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py
    'Since 1.6.5: the CY 2026 Application EXISTS (published 17 Sep 2026) and this package STILL encodes CY 2024-2025, now as a disclosed proxy for a document a CDE can go and read.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    'So the text below tells a CDE **what to re-check against the CY 2026 Application**, and where it is, not that it cannot rely on anything.':
        (),

    # rendered_baseline/excel.txt / markdown.txt / pdf.txt / word.txt
    'THE CY 2026 ALLOCATION APPLICATION AND ITS APPLICATION MATERIALS ARE PUBLISHED: the CDFI Fund released them on September 17, 2026 (https://www.cdfifund.gov/news/741), and this tool confirmed the Application itself on September 17, 2026.':
        (('APPLICATION', True),),

    # rendered_baseline/excel.txt / markdown.txt / pdf.txt / word.txt
    'THE CY 2026 ROUND HAS OPENED: the CY 2026 NOAA IS PUBLISHED — Federal Register document 2026-18883, publication date September 15, 2026 — and it makes $5 billion available, with applications due 5:00 p.m. ET on November 10, 2026.':
        (('NOAA', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The CDFI Fund opened the CY 2026 round and released the Allocation Application on 2026-09-17 (``UPCOMING_APPLICATION_ANNOUNCEMENT_URL``); the PDF was retrieved the same day and its title page ("NEW MARKETS TAX CREDIT PROGRAM 2026 APPLICATION", "CY 2026 NMTC Allocation Application") and OMB control number read -- see the ``UPCOMING_APPLICATION_*`` pins below.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The CY 2026 Allocation Application, pinned to the day the CDFI Fund announced it and to the PROGRAM PAGE that links it -- not to the upload path.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The instrument THIS PACKAGE ENCODES, in its CY 2026 edition: PUBLISHED.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py [#]
    'The day THIS TOOL retrieved the CY 2026 Application PDF and read its title page and OMB control number -- the date paragraph 0\'s "confirmed the Application itself on" clause renders (1.6.5 audit F5).':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "The obvious repair -- shrink the number and call it derived -- was considered against the one piece of evidence the repo holds, the intervals between this issuer's own CY 2026 announcements: 2026-08-12 pre-announcement (news/738) -> 34 days -> 2026-09-15 NOAA, Federal Register 2026-18883 -> 2 days -> 2026-09-17 Allocation Application (news/741) -> 19 days -> 2026-10-06 Application Registration deadline -> 35 days -> 2026-11-10 Application deadline Those intervals are 34, 2, 19 and 35 days: no cadence derivable from them is both short enough to have caught the 2-day gap and long enough not to fire as ritual across the 35-day ones.":
        (),

    # nmtcapp/renderers/_round_provenance.py
    "The three places the note speaks to the CY 2026 Application's status, DERIVED from ``UPCOMING_APPLICATION_PUBLISHED`` so they cannot disagree with it or with each other (1.6.5 R3a).":
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'This package still encodes CY 2024-2025; reconciling its figures against the CY 2026 Application is ``RECHECK_ITEMS``, and that is a methodology cycle with its own audit, not a patch.':
        (),

    # nmtcapp/sections/base.py [#]
    'This tool does not encode the real limits — it has never read them from the CY 2026 Application Materials — so it must not state one.':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'Those live in the Application Materials, which as of 1.6.5 exist and have NOT been reconciled against this package.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    'Through 1.6.1 this was one boolean named ``UPCOMING_MATERIALS_PUBLISHED`` covering both, and the pair came apart on 2026-09-15: the NOAA published two days before the Application.':
        (('NOAA', True), ('APPLICATION', True)),

    # nmtcapp/renderers/_round_provenance.py
    'Verified on 2026-09-17 by retrieving the Application PDF itself: title page "NEW MARKETS TAX CREDIT PROGRAM 2026 APPLICATION", running footer "CY 2026 NMTC Allocation Application", OMB Approval No. 1559-0016, 137 pages -- pinned in the ``UPCOMING_APPLICATION_*`` constants below.':
        (('APPLICATION', True),),

    # nmtcapp/renderers/_round_provenance.py
    'and that instrument is AVAILABLE NOW: every round-specific figure in this document must be re-verified against the {} Application Materials, which the CDFI Fund publishes at {}':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'publication of the {} Application Materials had not been confirmed by this tool as of {}':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'so every round-specific figure in this document must be re-verified against the {} Application Materials, which the CDFI Fund will publish at {}':
        (),

    # nmtcapp/renderers/_round_provenance.py
    'the {} Application Materials were confirmed published on {}':
        (),

    # rendered_baseline/excel.txt / rendered_baseline/markdown.txt / rendered_baseline/pdf.txt / rendered_baseline/word.txt
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS).':
        (),

    # --- R1 (2026-09-18): CY 2026 Question 25(b) fifth area type; CY 2026 page citations; RECHECK_ITEMS item 6 ---

    # streamlit_app/pages/4_About_and_Methodology.py
    "(Re-read against the CY 2026 Application on 2026-09-18; the 85%, the ladder and the twelve items of 25(a) are character-identical to the CY 2024-2025 Application's.)":
        (),

    # nmtcapp/renderers/_question_25.py / rendered_baseline/excel.txt / rendered_baseline/markdown.txt / rendered_baseline/pdf.txt / rendered_baseline/word.txt
    "(The area lists above are the CY 2026 Allocation Application's, read from that document; see the round-provenance note for where it is and for which figures in this document are still the CY 2024-2025 Application's.)":
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    '**Basis note — the Fund\'s two distress commitments are measured on QLICIs, these sub-scores are measured on QEI.** Question 25 of the CY 2026 **Allocation Application** (printed pp. 36-40) sets both, denominated in QLICIs *"in terms of aggregate dollar amounts"* and tested **for each QLICI**.':
        (),

    # rendered_baseline/markdown.txt
    '**QEI in Deep Distress Tracts (a share of QEI, not of QLICIs — see the basis note below):** 52.2% **QEI in Severely Distressed Tracts, Deep Distress included (a share of QEI, not of QLICIs — see the basis note below):** 85.3% **— of which severely distressed but not also deep:** 33.1% **QEI in LIC (Standard Eligible) Tracts:** 14.7% **QEI in NMTC Native Areas (CDE-declared, not verified by this tool):** 5.9% **QEI in High Migration Rural (HMR) Tracts:** 12.7% **BASIS NOTE — the CDFI Fund\'s two distress commitments are measured on QLICIs, not on QEI:** Question 25 of the CY 2026 NMTC Allocation Application (printed pp. 36-40) sets both commitments, and both are measured on QLICIs — specifically on QLICIs "in terms of aggregate dollar amounts", tested for each QLICI.':
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    '**Question 25(b)(i) is not a {} bar.** It is a selectable commitment level — **0 / 5 / 10 / 15 / 20**, where selecting 20 opens a field for any figure from 20% to 100% — over **five** area types in CY 2026: Deep Distress, NMTC Native Areas, High Migration Rural Counties, U.S. Island Areas and — new in CY 2026 — Homeownership Cost Burden (four through CY 2024-2025).':
        (),

    # nmtcapp/sections/section_b_outcomes.py [#]
    '1.3.0 S1: THE TEXT MOVED OUT OF THIS FILE, and its authority moved from the Review Process to the Allocation Application.':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    '225, 92283-92292) The NOAA settles it affirmatively rather than by absence.':
        (),

    # nmtcapp/renderers/_question_22.py
    '30, verbatim: "Question 22 will not be evaluated and scored in Phase I of Allocation Application reviews.':
        (),

    # rendered_baseline/word.txt
    'BASIS NOTE — the CDFI Fund\'s two distress commitments are measured on QLICIs, not on QEI|Question 25 of the CY 2026 NMTC Allocation Application (printed pp. 36-40) sets both commitments, and both are measured on QLICIs — specifically on QLICIs "in terms of aggregate dollar amounts", tested for each QLICI.':
        (),

    # 1.7.1 R4: the PDF's own spelling of this sentence — with the URL cut at
    # 'gov/pro' / 'grams-training' — is gone; the PDF now renders the sentence
    # the other three surfaces render, which is the key below.

    # rendered_baseline/excel.txt / rendered_baseline/markdown.txt / rendered_baseline/word.txt
    "But it is a PROXY for the CY 2026 instrument, not that instrument, and that instrument is AVAILABLE NOW: every round-specific figure in this document must be re-verified against the CY 2026 Application Materials, which the CDFI Fund publishes at https://www.cdfifund.gov/programs-training/programs/new-markets-tax-credit/apply-step — specifically: the allocation authority and the number of awards available; the CDE certification deadline for eligibility; Question 25's QLICI-denominated commitment levels, its area-type lists and its ladder; Question 22's QLICI-denominated Non-Metropolitan minimum and maximum; Question 15's product-flexibility ladder; the scoring thresholds — as of October 8, 2026 this tool had not found a published CY 2026 Review Process, and the thresholds this document applies are the CY 2024-2025 Review Process's.":
        (('APPLICATION', True),),

    # nmtcapp/renderers/_question_25.py [#]
    'CY 2026 Application, printed p.':
        (),

    # nmtcapp/renderers/_question_25.py
    'CY 2026 NMTC Program Allocation Application, re-downloaded, SHA-256-verified against the ``UPCOMING_APPLICATION_*`` pins in ``renderers/_round_provenance`` (137 pages, 1,576,691 bytes) and text-extracted LOCALLY with pypdf on 2026-09-18 — not fetched through a summarising model, which is the provenance failure this whole cycle exists to correct.':
        (),

    # nmtcapp/renderers/_question_22.py
    'CY 2026 NMTC Program Allocation Application, re-downloaded, SHA-256-verified against the ``UPCOMING_APPLICATION_*`` pins in ``renderers/_round_provenance`` and text-extracted LOCALLY with pypdf on 2026-09-18 (R1).':
        (),

    # nmtcapp/renderers/_question_25.py [#]
    'CY 2026 printed p.':
        (),

    # nmtcapp/renderers/_question_25.py [#]
    'CY 2026 printed pp. 37-38 (PDF 64-65).':
        (),

    # nmtcapp/renderers/_question_25.py [#]
    'CY 2026 printed pp. 39-40 (PDF 66-67).':
        (),

    # rendered_baseline/pdf.txt
    'Distress Level Commitments Item Value QEI in Deep Distress Tracts (a share of QEI, not of QLICIs — see the basis note below) 52.2% QEI in Severely Distressed Tracts, Deep Distress included (a share of QEI, not of QLICIs — see the basis note below) 85.3% — of which severely distressed but not also deep 33.1% QEI in LIC (Standard Eligible) Tracts 14.7% QEI in NMTC Native Areas (CDE-declared, not verified by this tool) 5.9% QEI in High Migration Rural (HMR) Tracts 12.7% BASIS NOTE — the CDFI Fund\'s two distress commitments are measured on QLICIs, not on QEI Question 25 of the CY 2026 NMTC Allocation Application (printed pp. 36-40) sets both commitments, and both are measured on QLICIs — specifically on QLICIs "in terms of aggregate dollar amounts", tested for each QLICI.':
        (),

    # nmtcapp/renderers/_question_25.py
    'Four in the CY 2024-2025 Application — Deep Distress, NMTC Native Areas, High Migration Rural Counties and U.S. Island Areas — and FIVE in the CY 2026 Application, which adds Homeownership Cost Burden (R1, 2026-09-18; see ``Q25B_AREA_TYPES``).':
        (),

    # nmtcapp/renderers/_question_25.py [#]
    "Four through CY 2024-2025; the fifth is CY 2026's addition.":
        (),

    # nmtcapp/renderers/_question_22.py
    "In the CY 2026 Application, Question 22's NOTE block is printed p.":
        (),

    # nmtcapp/renderers/_question_25.py
    "In the CY 2026 Application, Question 25 spans printed pp. 36-40 (PDF pages 63-67); Question 25(b)'s five area types are at printed pp. 39-40 (PDF pages 66-67).":
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'It cited the CY 2024-2025 Review Process p.5 — "the larger of their \'minimum\' commitment, or 90% of their \'maximum\' commitment" — and the CY 2026 NOAA (91 FR 58526, Federal Register document 2026-18883) states a different rule with no factor and no "larger of": section V.D says the Fund "will consider requiring any or all of the Allocatees to direct up to the \'maximum\' percentage of QLICIs that the Allocatees indicated would be targeted to Non-Metropolitan counties".':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'It covers FIVE area types in CY 2026 (Deep Distress, NMTC Native Areas, High Migration Rural Counties, U.S. Island Areas, and — new in CY 2026, and conditional on the QLICI financing affordable homeownership units in the tract — Homeownership Cost Burden; four through CY 2024-2025), and a QLICI meeting it "will also automatically meet the commitment made in Question 25(a)".':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'NOAA: 50% of direct financing dollars, and 50% committed':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'NOAA: >=20% of QLICIs, aggregate across the Allocatee pool NON_METRO_MAX_COMMITMENT_FACTOR = 0.90 WAS DELETED HERE (R1, 2026-09-18).':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    "Q25(b)(i)'s TOP RUNG, not a bar: the ladder is 0/5/10/15/20 over _question_25.Q25B_AREA_TYPES (five in CY 2026), and 20 opens a 20-100% field.":
        (),

    # nmtcapp/renderers/_question_22.py
    'Question 22 also "will not be evaluated and scored in Phase I of Allocation Application reviews" (printed p.':
        (),

    # nmtcapp/renderers/_question_22.py
    'Question 22(c) and 22(d) of the CY 2026 NMTC Allocation Application (printed p.':
        (),

    # nmtcapp/renderers/_question_25.py / rendered_baseline/excel.txt
    'Question 25 of the CY 2026 NMTC Allocation Application (printed pp. 36-40) sets both commitments, and both are measured on QLICIs — specifically on QLICIs "in terms of aggregate dollar amounts", tested for each QLICI.':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'Re-ruled here against Question 25, printed pp. 36-40 of the CY 2026 Allocation Application (137 pp., text-extracted locally 2026-09-18; printed pp. 38-41 of the CY 2024-2025 one, whose 85% and ladder are character-identical).':
        (),

    # nmtcapp/renderers/_question_22.py
    'Read from the instrument (provenance below), CY 2026 printed p.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "Reading the CY 2026 Application to confirm it exists is what 1.6.5 did; R1 (2026-09-18) read it for Question 25's area-type lists and page citations and Question 22's citations -- see ``renderers/_question_25`` and ``renderers/_question_22`` -- and the items stay on this list because a re-check instruction does not go false when the tool has done its own.":
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'Round 2 retrieved the CY 2024-2025 NOAA (Federal Register vol.':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'Round 2 retrieved the other two documents and the answer is now DISPROVED, not merely unlocated: "special targeting" 0 hits / 0 / 0 Application (142pp), Review Process "bonus point" 0 hits / 0 / 0 (7pp), CY 2024-2025 NOAA (10pp, FR vol.':
        (),

    # nmtcapp/renderers/_question_22.py
    'THE CY 2026 APPLICATION FIXED THAT SENTENCE: its printed p.':
        (),

    # nmtcapp/renderers/_question_25.py
    "THIS MODULE'S LISTS AND PAGE CITATIONS WERE RECONCILED AGAINST THE CY 2026 APPLICATION ON 2026-09-18 (R1): the twelve items of 25(a) and the 85% and 0/5/10/15/20 figures are character-identical to CY 2024-2025's, and 25(b) gained a fifth area type, Homeownership Cost Burden.":
        (),

    # nmtcapp/sections/section_b_outcomes.py [#]
    "The 1.2.1 note quoted the Review Process correctly and inherited the summary's two omissions — that the 20% is the top rung of a SELECTABLE LADDER rather than a bar, and that Question 25(b) covers several area types rather than one (four in CY 2024-2025, five in CY 2026 — renderers/_question_25.Q25B_AREA_TYPES is the list; R1).":
        (),

    # nmtcapp/intelligence/distress_analysis.py [#]
    'The Application shows 20 is the TOP RUNG of a selectable 0/5/10/15/20 ladder over several area types (four in CY 2024-2025, five in CY 2026 — the list is Q25B_AREA_TYPES; R1) — see renderers/_question_25.':
        (),

    # nmtcapp/intelligence/distress_analysis.py [#]
    'The Fund\'s 85% and 20% are shares of QLICIs "in terms of aggregate dollar amounts" (CY 2026 NMTC Allocation Application, Question 25, printed pp. 36-40 — character-identical to the CY 2024-2025 edition\'s printed pp. 38-41; R1); ``qlici_amount`` reaches no percentage in this package.':
        (),

    # nmtcapp/data/benchmark_thresholds.py [#]
    'The constant was referenced by exactly one line in the repository — its own definition — so it is deleted rather than re-pointed at a rule the NOAA does not state.':
        (),

    # nmtcapp/renderers/_question_25.py [#]
    'The fifth area type of Question 25(b), NEW IN CY 2026 (R1).':
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    'The phrases "Special Targeting" and "bonus points" appear **nowhere** in the CY 2024-2025 Allocation Application (142 pp.), the Review Process (7 pp.), or the NOAA (10 pp.).':
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    "The summary reads as a 20% bar and compresses Question 25(b)'s area types (four in CY 2024-2025, five in CY 2026) into one, which told a CDE to understate its own qualifying share.":
        (),

    # nmtcapp/renderers/_question_25.py
    'They are also a summary, and the summary loses two things the **instrument** — the Allocation Application itself, Question 25 at printed pp. 36-40 of the CY 2026 edition (pp. 38-41 of the CY 2024-2025 edition 1.3.0 read) — states plainly:':
        (),

    # nmtcapp/renderers/_question_22.py
    'Through 1.6.5 this module read the CY 2024-2025 Application as a proxy; every sentence quoted above was re-read in the CY 2026 document and is character-identical apart from the 22(c)/22(d) correction recorded above.':
        (),

    # nmtcapp/renderers/_round_provenance.py [#]
    "What IS verified: the NOAA's Table 1 runs to 14 Jan 2027 and schedules no award announcement, and applications are due 10 Nov 2026.":
        (),

    # streamlit_app/pages/4_About_and_Methodology.py
    "It carries nothing for Targeted Populations, nothing for Homeownership Cost Burden (Question 25(b)'s fifth area type, new in CY 2026 and conditional on the QLICI financing affordable homeownership units in the tract), and nothing for any of items 6-12.":
        (),

    # nmtcapp/renderers/_question_25.py
    'nmtcapp.renderers._question_25: the set-union of Q25A_ITEMS_1_TO_5, Q25A_ITEMS_6_TO_12 and Q25B_AREA_TYPES has {} distinct area types; the CY 2026 Application has 15 (12 in 25(a) + 5 in 25(b) - 2 shared).':
        (),
}

#: Why a selected segment that DOES carry publication-status vocabulary still
#: asserts nothing about either constant. Required for every such ``()`` entry
#: above, and read by
#: ``test_a_non_claim_that_carries_status_vocabulary_is_argued_in_writing``.
NON_CLAIM_REASONS = {
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS).':
        "The rendered Table 1 'Already passed' list, computed against a closed-state generation date (1.7.4 corpus item). Its status-vocabulary words are inside the instrument's own row titles ('... (QEI) issuance thresholds', 'QEI Issuance and ... requirements deadline') and 'Application' occurs only in row titles; it asserts nothing about whether the NOAA or the Application has published.",
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees].':
        "The rendered Table 1 'Already passed' list, computed against a closed-state generation date (1.7.4 corpus item). Its status-vocabulary words are inside the instrument's own row titles ('... (QEI) issuance thresholds', 'QEI Issuance and ... requirements deadline') and 'Application' occurs only in row titles; it asserts nothing about whether the NOAA or the Application has published.",
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically via AMIS) [prior Allocatees].':
        "The rendered Table 1 'Already passed' list, computed against a closed-state generation date (1.7.4 corpus item). Its status-vocabulary words are inside the instrument's own row titles ('... (QEI) issuance thresholds', 'QEI Issuance and ... requirements deadline') and 'Application' occurs only in row titles; it asserts nothing about whether the NOAA or the Application has published.",
    'As of January 14, 2027 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        "Paragraph 0's cited-round sentence, dated 'As of <ET date> (Eastern)' since 1.7.4. About the CITED round: the instrument this package encodes is closed and awarded, and 'opened' is CY 2024-2025's own opening date (CITED_ROUND_TIMELINE). Neither CY 2026 constant is addressed.",
    'As of January 15, 2027 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        "Paragraph 0's cited-round sentence, dated 'As of <ET date> (Eastern)' since 1.7.4. About the CITED round: the instrument this package encodes is closed and awarded, and 'opened' is CY 2024-2025's own opening date (CITED_ROUND_TIMELINE). Neither CY 2026 constant is addressed.",
    'As of November 11, 2026 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        "Paragraph 0's cited-round sentence, dated 'As of <ET date> (Eastern)' since 1.7.4. About the CITED round: the instrument this package encodes is closed and awarded, and 'opened' is CY 2024-2025's own opening date (CITED_ROUND_TIMELINE). Neither CY 2026 constant is addressed.",
    'As of October 8, 2026 (Eastern), this tool encodes the CY 2024-2025 NMTC Allocation Application, which is closed and awarded (it opened 19 Nov 2024, closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in allocation authority).':
        "Paragraph 0's cited-round sentence, dated 'As of <ET date> (Eastern)' since 1.7.4. About the CITED round: the instrument this package encodes is closed and awarded, and 'opened' is CY 2024-2025's own opening date (CITED_ROUND_TIMELINE). Neither CY 2026 constant is addressed.",
    'As of {} (Eastern), this tool encodes the {} NMTC Allocation Application, which is {} (it opened {}, closed {}, and was awarded {} with $10 billion in allocation authority).':
        "Paragraph 0's cited-round sentence, dated 'As of <ET date> (Eastern)' since 1.7.4. About the CITED round: the instrument this package encodes is closed and awarded, and 'opened' is CY 2024-2025's own opening date (CITED_ROUND_TIMELINE). Neither CY 2026 constant is addressed.",
    'THE CY 2026 DEADLINES STILL AHEAD, COMPUTED FROM TABLE 1 OF THE NOAA AGAINST THE EASTERN DATE THIS DOCUMENT WAS GENERATED, October 8, 2026: 6 of the 10 deadlines in Table 1 are still ahead after today — Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Amendment request to remove a Controlling Entity from Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00 p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation Application deadline (including required Attachments) — 5:00 p.m. ET on November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically via AMIS) [prior Allocatees].':
        "Paragraph 4's computed 'still ahead after today' list (1.7.4 wording). 'Issuance' is the QEI-issuance row's NAME from Table 1 and 'Application' occurs only in row titles; the sentence says which deadlines fall after the generation date and nothing about whether the NOAA or the Application has published.",
    'The NMTC Review Process is an AWARD document, published with the award announcement: the one date this package carries itself is ``CITED_ROUND_TIMELINE["awarded"]`` (CY 2024-2025, 23 Dec 2025); the R1 build prompt reports the same same-day pattern for CY 2022 (22 Sep 2023) and CY 2023 (19 Sep 2024) from the CDFI Fund\'s Step 3 | Award Announcement page, and reports a stated CY 2026 award timing -- not re-verified by this tool, not in the NOAA\'s Federal Register text nor news/741 (both searched 2026-09-18), and contradicted between two Fund pages at the 1.7.3 re-check (the CHANGELOG records both phrasings; this package renders neither).':
        "The comment above RECHECK_ITEMS explaining item 6's R1 rewrite, 1.7.4 wording with the award-timing phrase removed. 'published' is the historical fact that a round's Review Process appears with its award announcement (CY 2024-2025's on 23 Dec 2025, CITED_ROUND_TIMELINE). It asserts nothing about a CY 2026 NOAA or Application.",
    # nmtcapp/renderers/_round_provenance.py [#]
    'The day THIS TOOL retrieved the CY 2026 Application PDF and read its title page and OMB control number -- the date paragraph 0\'s "confirmed the Application itself on" clause renders (1.6.5 audit F5).':
        "The comment on UPCOMING_APPLICATION_RETRIEVED_DATE (1.6.5 audit F5). It "
        "dates this tool's own retrieval of the document and says which clause "
        "renders that date; it asserts nothing about whether the Fund has published "
        "anything -- the publication claim is paragraph 0's, registered above.",

    # nmtcapp/renderers/_round_provenance.py
    '**The CY 2024-2025 Application is not unreliable.** It is a real federal instrument, retrieved and hash-verified, and it is the best available basis for preparing a CY 2026 application.':
        "About the CITED round's reliability, not about publication. "
        "'available' here qualifies 'basis' — the best available BASIS "
        'for preparing a CY 2026 application — and no CY 2026 instrument '
        'is said to have published or not.',

    # streamlit_app/pages/4_About_and_Methodology.py
    '*Both instruments re-opened and text-extracted locally with pypdf on 2026-08-22 for the two citations added above — Review Process, 7pp, 187,497 bytes, SHA-256 `ad0dc777eab0dc8cf437d970418bcdbea8403eb99b79dd1662f4ce94eab98749`; Allocation Application, 142pp, 1,525,626 bytes, SHA-256 `0280c6bc7b35f6015e2c2b1be4b1c07b3864f2dcbaeadfbbbf8bded8de12834f`.':
        'A retrieval record for the two CY 2024-2025 PDFs, with their '
        "byte counts and SHA-256s. 're-opened' is a file being opened on "
        'this machine on 2026-08-22, not a round or an instrument '
        'becoming available.',

    # nmtcapp/renderers/_round_provenance.py [#]
    'Aggregate allocation authority the CY 2026 NOAA makes available.':
        'States WHAT FIGURE the NOAA carries — the aggregate allocation '
        "authority — not whether the NOAA has published. 'available' is "
        'the money the NOAA makes available to applicants, not the '
        "instrument's availability.",

    # nmtcapp/renderers/_word_helpers.py [#]
    'An 80-char cut with an ellipsis silently removed the tail of any long cell — including Section B\'s severe-distress row, whose value ended "…Review Process; the CY 2026 NOAA is not yet published)".':
        'A deliberate historical record of the 1.5.x Word truncation '
        'defect, which QUOTES the superseded rendered value verbatim in '
        "order to show what was being cut. The quoted text is 1.6.1's, "
        "not this release's claim; see QUOTED_HISTORY.",

    # streamlit_app/utils.py
    'CY 2026 will make 5 billion available".':
        "A quoted fragment of a sentence about the round's SIZE — $5 "
        'billion of allocation authority — reproduced to show the wording '
        "this module must not retype. 'available' is the money, and no "
        "instrument's publication is addressed.",

    # nmtcapp/renderers/_methodology.py
    'It said only that the CY 2026 NOAA was unpublished.':
        "TRUE AS HISTORY AND ONLY AS HISTORY: it reports what 1.5.0's "
        'one-sentence disclosure said, in the past tense, as the defect '
        "that release's successor fixed. Rewriting it would falsify the "
        'record; see QUOTED_HISTORY.',

    # nmtcapp/data/historical_awards.py
    'THIS IS A RECORD, NOT A FORECAST: neither the CDFI Fund nor this tool publishes an expected acceptance rate for any future round, and CY 2026 is a $5 billion single round.':
        "Not about publication of a CY 2026 instrument. 'publishes' takes "
        "'an expected acceptance rate' as its object and the sentence's "
        "point is that nobody publishes one; 'CY 2026' names the round "
        'whose SIZE it states.',

    # nmtcapp/intelligence/recommendations.py
    "The CDFI Fund publishes no 'Special Targeting' criterion and no bonus points for it: the CY 2024-2025 NOAA sets out exactly two statutory priorities under IRC §45D(f)(2), worth ten additional points in total, and this tool scores both of them elsewhere.":
        'Not about publication of a CY 2026 instrument. The object of '
        "'publishes' is a SCORING CRITERION, and the NOAA it names is the "
        'CY 2024-2025 one. Neither constant is addressed.',

    # streamlit_app/pages/4_About_and_Methodology.py
    'The CDFI Fund publishes no percentage here, and its test is not a percentage at all.** Question 23 of the CY 2024-2025 Allocation Application (p.34) is a dropdown: *"Does the Applicant intend to use substantially all of the proceeds of its QEIs to make QLICIs in one or more businesses in which persons Unrelated to the Applicant hold the majority equity interest?':
        'Not about publication of a CY 2026 instrument. The object of '
        "'publishes' is a PERCENTAGE THRESHOLD, and the Allocation "
        'Application it names is the CY 2024-2025 one, quoted for its '
        'Question 23 wording.',

    # streamlit_app/pages/4_About_and_Methodology.py
    'The CDFI Fund publishes no such criterion and no bonus points for it.** The CY 2024-2025 NOAA (89 FR 92283, 21 Nov 2024), section V.B(b), sets out the complete set of additional points under IRC §45D(f)(2): *"the CDFI Fund will ascribe additional points to entities that meet one or both of the statutory priorities"* — a DBC track record (up to five points) and Investments in Unrelated Entities (five points) — *"Thus, Applicants that meet the requirements of both priority categories can receive up to a total of ten additional points."* Two priorities, ten points, and both are scored separately under Priority Points below.':
        'Not about publication of a CY 2026 instrument. The object of '
        "'publishes' is a SCORING CRITERION ('Special Targeting'), and "
        'the NOAA it cites is the CY 2024-2025 one at 89 FR 92283.',

    # nmtcapp/data/schema.py [#]
    "The Fund's published threshold on distress targeting is SEVERE_DISTRESS_MIN_PCT (0.85) in nmtcapp/data/benchmark_thresholds.py, sourced to the CY 2024-2025 NMTC Allocation Application Review Process — use that one for anything a CDE submits, and cite the round it belongs to.":
        "Not about publication of a CY 2026 instrument. 'published' "
        'modifies a THRESHOLD the Fund has already set, sourced to the CY '
        "2024-2025 Review Process; the sentence's subject is which "
        'constant a CDE should cite.',

    # nmtcapp/data/benchmark_thresholds.py [#]
    'The Review Process is a SUMMARY of how the Fund scores; the Allocation Application is the INSTRUMENT the Applicant fills in, and the sweep never opened it for this question.':
        'About which of two CY 2024-2025 documents a threshold should '
        'have been read from, and about a retrieval sweep that never '
        "opened the Allocation Application PDF. 'opened' is a file, not a "
        'round.',

    # streamlit_app/pages/1_Pipeline_Analyzer.py
    'The published CY 2024-2025 bar for full Community Outcomes credit is 85% of QLICIs in areas of higher distress (Allocation Application, Question 25(a)) — **a share of QLICIs, while the bars above are shares of QEI**.':
        "Not about publication of a CY 2026 instrument. 'published' "
        'modifies the CY 2024-2025 BAR (85% of QLICIs) that Question '
        "25(a) sets; the sentence's point is the QLICI/QEI denominator "
        'difference.',

    # nmtcapp/renderers/_round_provenance.py [#]
    "WHETHER THE UPCOMING ROUND'S NOAA HAS PUBLISHED -- and, SEPARATELY, whether the Allocation Application has.":
        'Names what the two constants below RECORD — one for the NOAA, '
        'one separately for the Allocation Application — without stating '
        "either polarity. It is the field description, not the field's "
        'value.',

    # nmtcapp/renderers/_round_provenance.py [#]
    '``NOAA_PUBLICATION_DATE`` is an AS-OF date: it fixes whose certification counts, and no reader can act on it on the day.':
        'About what the date is FOR — fixing whose CDE certification '
        "counts — not about whether the NOAA published. 'publication' "
        "appears only inside the constant's own name.",

    # nmtcapp/renderers/_round_provenance.py
    '``UPCOMING_MATERIALS_PUBLISHED = False`` rendered the sentence "The CY 2026 Allocation Application and NOAA are NOT YET PUBLISHED".':
        'A historical record of the single boolean this module carried '
        'through 1.6.1, QUOTING the sentence that boolean rendered. The '
        'quoted text is superseded, and quoting it is the point; see '
        'QUOTED_HISTORY.',

    # ---- 1.6.4 ----

    # nmtcapp/renderers/_round_provenance.py
    "And it stopped there: the QEI issuance thresholds those actions exist to meet are ELIGIBILITY conditions on a prior Allocatee's CY 2026 application with two more Table 1 dates of their own, both in January 2027, both after the application deadline.":
        "A docstring on the 1.6.3 defect. 'issuance' belongs to 'QEI issuance thresholds', the Table 2 requirement the sentence is about; no CY 2026 instrument is said to have published or not.",

    # nmtcapp/renderers/_round_provenance.py [#]
    'The NOAA had been opened three times in the 1.6.2 and 1.6.3 cycles, and each time only the field being looked for was read.':
        "'opened' here is a person opening the document to read it -- the 1.6.2 and 1.6.3 cycles read the NOAA three times and re-read Table 1 never. Not the NOAA becoming available; it was already published.",

    # rendered_baseline/excel.txt
    # rendered_baseline/markdown.txt
    # rendered_baseline/pdf.txt
    # rendered_baseline/word.txt
    'The QEI issuance thresholds themselves are in Table 2 of the NOAA, Federal Register document 2026-18883; this tool neither computes them nor reproduces them.':
        "Locates a figure and disclaims computing it. 'issuance' belongs to 'Qualified Equity Investment issuance thresholds'; naming the NOAA's Federal Register document number is a citation, not an assertion about its publication state.",

    # nmtcapp/renderers/_round_provenance.py
    'The QEI issuance thresholds themselves are in Table 2 of the NOAA, Federal Register document {}; this tool neither computes them nor reproduces them.':
        'The source template of the rendered sentence above, asserting the same thing: where the QEI issuance thresholds live, and that this tool does not reproduce them. No publication state is asserted.',

    # nmtcapp/renderers/_round_provenance.py
    'It makes $5 billion in aggregate allocation authority available and sets, in its Table 1, ten deadlines from 22 Sep 2026 (CDE certification) through 10 Nov 2026 (the application) to 14 Jan 2027 -- carried whole in ``NOAA_TABLE_1`` below.':
        "The module docstring's statement of what the NOAA carries. 'available' is the $5 billion the NOAA makes available to applicants, not the instrument's availability; the sentence before it states the NOAA IS PUBLISHED and is registered as that claim.",

    # nmtcapp/renderers/_round_provenance.py
    'The NOAA was opened three times in the 1.6.2 and 1.6.3 cycles and each time only the field being looked for was read -- that it exists, that it is $5 billion, that applications close 10 Nov.':
        "'opened' here is a person opening the document to read it -- three reads of the NOAA, none of them of Table 1. Not the NOAA becoming available; the docstring states its publication separately.",


    # ---- 1.6.5 ----

    # nmtcapp/renderers/_round_provenance.py
    'As of {} this tool had not confirmed publication of the {} Allocation Application or its Application Materials, so the instrument encoded here is still the {} one.':
        "The FALSE branch of _round_provenance._application_publication_clauses, rendered only while UPCOMING_APPLICATION_PUBLISHED is False and never on the shipped tree (the constant is True). Its polarity is bound by the conditional it sits in, not by the sentence; tests/test_round_provenance.test_flipping_the_application_constant_flips_the_note proves it renders under False and not under True. It states a dated fact about this tool's own looking, not a negative about the world.",

    # nmtcapp/renderers/_round_provenance.py [#]
    "The obvious repair -- shrink the number and call it derived -- was considered against the one piece of evidence the repo holds, the intervals between this issuer's own CY 2026 announcements: 2026-08-12 pre-announcement (news/738) -> 34 days -> 2026-09-15 NOAA, Federal Register 2026-18883 -> 2 days -> 2026-09-17 Allocation Application (news/741) -> 19 days -> 2026-10-06 Application Registration deadline -> 35 days -> 2026-11-10 Application deadline Those intervals are 34, 2, 19 and 35 days: no cadence derivable from them is both short enough to have caught the 2-day gap and long enough not to fire as ritual across the 35-day ones.":
        "The cadence ruling (1.6.5 R5). 'issuer' is the CDFI Fund as the source of its own announcements, and the sentence lists dated events to measure the intervals between them; it asserts nothing about whether either instrument has published -- the NOAA and the Application appear as dated rows of a table, and the one ruled on is the cadence constant.",

    # nmtcapp/renderers/_round_provenance.py
    "The three places the note speaks to the CY 2026 Application's status, DERIVED from ``UPCOMING_APPLICATION_PUBLISHED`` so they cannot disagree with it or with each other (1.6.5 R3a).":
        "'PUBLISHED' appears only inside the constant's own name. The docstring says WHERE the derivation lives and that the three clauses cannot disagree; it states no polarity for either instrument.",

    # nmtcapp/renderers/_round_provenance.py
    'and that instrument is AVAILABLE NOW: every round-specific figure in this document must be re-verified against the {} Application Materials, which the CDFI Fund publishes at {}':
        "The TRUE branch of _application_publication_clauses, paragraph 1's framing. The rendered sentence it produces is registered above as an APPLICATION-published claim and adjudicated against the constant; the template's own polarity is bound by the conditional it sits in, which the two-sided mutation test in tests/test_round_provenance proves.",

    # nmtcapp/renderers/_round_provenance.py
    'publication of the {} Application Materials had not been confirmed by this tool as of {}':
        "The FALSE branch of _application_publication_clauses, paragraph 4's provenance clause: rendered only while UPCOMING_APPLICATION_PUBLISHED is False, never on the shipped tree, and a dated fact about this tool's own looking rather than a claim about the world. Polarity bound by the conditional; proven by the mutation test.",

    # nmtcapp/renderers/_round_provenance.py
    'so every round-specific figure in this document must be re-verified against the {} Application Materials, which the CDFI Fund will publish at {}':
        "The FALSE branch of _application_publication_clauses, paragraph 1's framing: rendered only while UPCOMING_APPLICATION_PUBLISHED is False, never on the shipped tree. It points at where the materials will be and asserts nothing about the world's state; polarity bound by the conditional and proven by the mutation test.",

    # nmtcapp/renderers/_round_provenance.py
    'the {} Application Materials were confirmed published on {}':
        "The TRUE branch of _application_publication_clauses, paragraph 4's provenance clause. Its rendered form is registered above as an APPLICATION-published claim; the template's polarity is bound by the conditional, proven by the mutation test.",

    # rendered_baseline/excel.txt / rendered_baseline/markdown.txt / rendered_baseline/pdf.txt / rendered_baseline/word.txt
    'Already passed: Community Development Entity (CDE) Certification Application deadline — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Request to modify CDE certification service area — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration — 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS).':
        "The rendered Table 1 'Already passed' list, computed against the generation date. Its one status-vocabulary word, 'issuance', is inside the instrument's own row title 'Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds', and 'Application' occurs only in row titles ('Community Development Entity (CDE) Certification Application deadline', 'CY 2026 Allocation Application Registration'); the sentence states which Table 1 deadlines are behind the generation date and asserts nothing about whether the NOAA or the Application has published.",

    # --- R1 (2026-09-18) ---

    # streamlit_app/pages/4_About_and_Methodology.py
    '**Question 25(b)(i) is not a {} bar.** It is a selectable commitment level — **0 / 5 / 10 / 15 / 20**, where selecting 20 opens a field for any figure from 20% to 100% — over **five** area types in CY 2026: Deep Distress, NMTC Native Areas, High Migration Rural Counties, U.S. Island Areas and — new in CY 2026 — Homeownership Cost Burden (four through CY 2024-2025).':
        "The Streamlit About page's ladder sentence (R1: now five area types, the fifth with its 'to the extent that' limb). 'opens' is the Application's 20 rung opening a 20-100% field; no CY 2026 instrument is said to have published or not.",

    # nmtcapp/data/benchmark_thresholds.py [#]
    "Q25(b)(i)'s TOP RUNG, not a bar: the ladder is 0/5/10/15/20 over _question_25.Q25B_AREA_TYPES (five in CY 2026), and 20 opens a 20-100% field.":
        "The trailing comment on DEEP_DISTRESS_MIN_PCT (R1: the count now points at _question_25.Q25B_AREA_TYPES). 'opens' is the 20 rung opening a 20-100% field; it asserts nothing about whether a CY 2026 instrument has published.",


}

#: See ``_MAX_QUOTED_HISTORY`` below. Segments that match the hard
#: assertion-shape backstop and are still ``()``, because each QUOTES a
#: superseded release rather than asserting anything about this one.
QUOTED_HISTORY = (
    'An 80-char cut with an ellipsis silently removed the tail of any long cell — including Section B\'s severe-distress row, whose value ended "…Review Process; the CY 2026 NOAA is not yet published)".',
    'It said only that the CY 2026 NOAA was unpublished.',
    '``UPCOMING_MATERIALS_PUBLISHED = False`` rendered the sentence "The CY 2026 Allocation Application and NOAA are NOT YET PUBLISHED".',
)


# ---------------------------------------------------------------------------
# THE FLOORS, MEASURED -- NOT GUESSED
#
# The measurements are printed by ``python -m tests.test_round_status_
# consistency --counts`` rather than typed into this comment, which carried
# 240 / 167 / 79 / 13,454 (2026-09-18) through 1.7.3 against a tree that had
# 247 / 171 / 80 / 13,748 (measured by the round-close methodology at
# eecf16b). RE-MEASURED AT THE 1.7.4 BUILD HEAD, which adds the closed-state
# corpus items: 314 selected occurrences, 199 distinct segments, 80 modules,
# 13,890 corpus segments. The floors below did not need to move.
#
# Each floor sits BELOW its measurement so that deleting a sentence or two is
# not automatically red, and FAR above zero so that an empty corpus, a broken
# segmenter or a selector that stopped matching is. Rule j4: a scan that
# selects nothing must FAIL, because "no violations found" and "nothing was
# looked at" are the same green.
# ---------------------------------------------------------------------------

_MIN_SELECTED_OCCURRENCES = 130        # re-measured 314 at the 1.7.4 build head
_MIN_SELECTED_SEGMENTS = 75     # re-measured 199 at the 1.7.4 build head
_MIN_SOURCE_FILES = 55             # re-measured 80 at the 1.7.4 build head
_MIN_CORPUS_SEGMENTS = 9500           # re-measured 13,890 at the 1.7.4 build head

#: THE HARD BACKSTOP ON THE ``()`` CLASSIFICATION. ``()`` means "this segment
#: asserts nothing about either constant", and it is the one way a human could
#: wave the 1.6.2 defect through. So the sentence SHAPE of that defect is
#: written down, and no ``()`` entry may match it.
#:
#: THE ROUND WORD IS DECOUPLED FROM THE INSTRUMENT WORD (1.6.3 fix round). The
#: build round's version required ``CY 2026`` IMMEDIATELY BEFORE the instrument
#: word, so all three of these were selected by stage 1 and then escaped the
#: backstop -- they could have been waved through as ``()``:
#:
#:     The NOAA for CY 2026 is not yet published.
#:     The CY 2026 round's NOAA is not yet published.
#:     The CY 2026 Application is not yet published.
#:
#: and the third is a spelling THIS REPOSITORY ALREADY USES, at
#: ``renderers/_question_25``. The round token is now a lookahead over the
#: clause, the instrument is an alternation that includes a bare "Application",
#: and the status word is the same STEM-MATCHED vocabulary the rest of this
#: module uses, so "remains unpublished" and "has not been released" match
#: where ``\bpublished\b`` could not.
#:
#: THE STATUS ALTERNATION IS ``_STATUS_VOCABULARY`` ITSELF, NOT A COPY OF IT
#: (1.6.3 fix round 2). It was retyped here, and the two copies had ALREADY
#: DIVERGED: this one was missing ``\bopen\w*``. Measured:
#: "The CY 2026 Allocation Application is not yet open." carried status
#: vocabulary (so it cost a written reason) and did NOT match this shape (so
#: it could be waved through as ``()`` with nothing behind it) -- and "not yet
#: open" is one of the five false sentences THIS release removed from SHIPPED
#: SOURCE. (The five are in five different modules, one each. This note used to
#: attribute all five to ``streamlit_app/utils.py``, which holds exactly one of
#: them.) Two hand-typed copies of one word list, in a repository whose
#: doctrine is one copy derived, is the finding; the missing word is the
#: symptom. ``_STATUS_VOCABULARY.pattern`` is a top-level alternation, so
#: splicing it inside ``(?: )`` keeps its meaning exactly, and
#: ``test_the_assertion_shape_does_not_retype_the_status_vocabulary`` goes red
#: if the assignment below stops naming ``_STATUS_VOCABULARY.pattern`` -- it
#: reads THIS FILE'S SOURCE, because a check on the compiled patterns cannot
#: tell a splice from a byte-identical retype. Read that test's docstring for
#: what the source check still cannot see: it is narrow on purpose.
#:
#: THE COST IS REAL AND IS ACCEPTED. ``\bopen\w*`` also matches the
#: non-publication sense of "open", so a future sentence like "The CY 2026
#: Allocation Application is open to interpretation" would match this backstop
#: and could no longer be classified ``()``. Measured on this tree the widened
#: shape newly matches ZERO registry segments, every ``()`` entry outside
#: ``QUOTED_HISTORY`` still fails to match it, and all four
#: ``_SHAPE_MUST_NOT_MATCH`` sentences still do not match.
_ASSERTION_SHAPE = re.compile(
    r"(?=[^.;]{0,240}?" + re.escape(rp.UPCOMING_ROUND) + r")"
    r"[^.;]{0,240}?\b(?:NOAA|Allocation Application|Application Materials"
    r"|Application)\b"
    r"[^.;]{0,120}?\b(?:is|are|was|were|has|have|had|be|been|being"
    r"|remains?|stays?|appears?|appeared)\b"
    r"[^.;]{0,90}?(?:" + _STATUS_VOCABULARY.pattern + r")",
    re.IGNORECASE,
)

#: SEGMENTS THAT MATCH ``_ASSERTION_SHAPE`` AND ARE STILL ``()``, BECAUSE THEY
#: QUOTE A SUPERSEDED RELEASE RATHER THAN ASSERTING ANYTHING.
#:
#: This is the ONE exception to the hard backstop and it is deliberately
#: awkward: an entry costs a registry key, a written reason AND a line here,
#: and the list is capped. The alternative considered was rewriting the three
#: records so they no longer quote the sentence they are a record OF -- which
#: is what the build round's docstring proposed ("if comments are ever brought
#: into this corpus, that record has to be reworded first"). It was rejected:
#: a historical record that cannot quote what it records is not a record, and
#: ``renderers/_methodology``'s "It said only that the CY 2026 NOAA was
#: unpublished" is TRUE -- about 1.5.0, in the past tense, which is the whole
#: sentence. Deleting the quotation to satisfy a regex would make the suite
#: green by making the documentation worse.
#:
#: WHAT KEEPS THIS FROM BECOMING THE ESCAPE HATCH: every member is also a
#: ``()`` key with a >=60-character reason, the cap below is asserted, and
#: ``test_quoted_history_is_small_and_live`` fails if an entry stops matching
#: the shape -- i.e. if somebody parks a non-quotation here.
_MAX_QUOTED_HISTORY = 6

# ---------------------------------------------------------------------------

#: Every ``(segment, subject, asserts_published)`` stage 2 adjudicates.
_CLAIM_ITEMS = [
    (segment, subject, asserts_published)
    for segment, claims in ROUND_STATUS_CLAIMS.items()
    for subject, asserts_published in claims
]
_CLAIM_IDS = [
    f"{i:02d}-{subject}-{'published' if asserts else 'unpublished'}"
    for i, (_segment, subject, asserts) in enumerate(_CLAIM_ITEMS)
]


def _has_vocabulary(segment: str) -> bool:
    return bool(list(_STATUS_VOCABULARY.finditer(segment)))


# ---------------------------------------------------------------------------
# STAGE 1 -- COMPLETENESS
#
# The stage that catches the NEXT one. Everything here is about whether a
# sentence was SEEN, not about whether it is right.
# ---------------------------------------------------------------------------

def test_every_round_status_segment_is_classified(scan):
    """An unclassified segment about the upcoming round FAILS, quoting itself.

    THIS IS THE GATE 1.6.2 DID NOT HAVE, and the selector behind it is the
    thing 1.6.3's build round got wrong. Selection is on the SUBJECT: a segment
    that names ``rp.UPCOMING_ROUND`` is required to be classified whatever it
    says, so no spelling of the claim can keep a sentence out of this list.
    """
    unclassified = sorted(
        {(segment, label) for label, segment in scan
         if segment not in ROUND_STATUS_CLAIMS}
    )
    assert not unclassified, (
        f"{len(unclassified)} segment(s) about {rp.UPCOMING_ROUND} are not in "
        "ROUND_STATUS_CLAIMS.\n\n"
        "Each one names the upcoming round, or names one of its instruments in "
        "a context about it, and nothing in this suite has checked it against "
        f"{sorted(SUBJECT_CONSTANTS.values())}. CLASSIFY IT — add it as a key "
        "with the claims it makes, or with `()` if it asserts nothing about "
        "whether a CY 2026 instrument has published. MOST ENTRIES ARE `()` AND "
        "THAT IS CORRECT: the price of selecting on the subject instead of on "
        "the wording is that every sentence about the round gets read once.\n\n"
        + "\n\n".join(f"  {label}\n    {segment!r}"
                      for segment, label in unclassified)
    )


def test_every_registry_key_is_found_in_the_corpus(scan):
    """A registry entry matching nothing is a dead allowlist.

    Without this the registry only ever grows, and a reviewer cannot tell a
    live classification from a sentence that was deleted three releases ago.
    """
    found = {segment for _label, segment in scan}
    dead = sorted(set(ROUND_STATUS_CLAIMS) - found)
    assert not dead, (
        f"{len(dead)} registry entr(ies) no longer appear anywhere in the "
        "corpus. Either the sentence was reworded — in which case classify "
        "the new spelling and delete this one — or it was removed, in which "
        "case delete this one:\n\n"
        + "\n".join(f"  {segment!r}" for segment in dead)
    )


def test_a_non_claim_that_carries_status_vocabulary_is_argued_in_writing():
    """``()`` PLUS a publication word costs a written argument.

    THE DIRECTION OF THE VOCABULARY LIST IS THE POINT. It is not consulted to
    decide whether a segment is looked at — the round token does that — so a
    spelling missing from ``_STATUS_VOCABULARY`` cannot hide a sentence. It is
    consulted only HERE, to make the ``()`` classification more expensive. A
    word added to the list can only turn a free ``()`` into one that needs an
    argument; a word missing from it leaves the segment selected, registered
    and read. The list can make this gate stricter and can never make it
    blinder, which is exactly what the build round's version could not say.

    A ``()`` segment with no status vocabulary at all needs no reason: there is
    nothing in it to argue about, and demanding sixty characters of prose for
    "Application Round:|CY 2026" would buy nothing and teach people to write
    filler.
    """
    stray = sorted(set(NON_CLAIM_REASONS) - set(ROUND_STATUS_CLAIMS))
    assert not stray, (
        f"NON_CLAIM_REASONS explains {len(stray)} segment(s) that are not in "
        f"ROUND_STATUS_CLAIMS at all: {stray}"
    )
    for segment, claims in ROUND_STATUS_CLAIMS.items():
        if claims:
            assert segment not in NON_CLAIM_REASONS, (
                "a segment with claims also carries a non-claim reason, which "
                f"says two opposite things about it: {segment!r}"
            )
            continue
        if not _has_vocabulary(segment):
            continue
        reason = NON_CLAIM_REASONS.get(segment, "")
        assert len(reason) >= 60, (
            "this segment is classified as asserting nothing about whether a "
            f"{rp.UPCOMING_ROUND} instrument has published, and it carries "
            "publication-status vocabulary. That is a reading, and it has to "
            "be argued rather than asserted. Add it to NON_CLAIM_REASONS:\n\n"
            f"    {segment!r}"
        )


def test_no_non_claim_hides_a_round_status_assertion():
    """The 1.6.2 sentence's SHAPE may never be classified as "asserts nothing".

    ``(The CY 2026 NOAA is not yet published.)`` matches ``_ASSERTION_SHAPE``,
    and so do the three restatements the build round's pattern missed — see the
    note on ``_ASSERTION_SHAPE``, where they are written out and
    ``test_the_assertion_shape_catches_the_restatements_it_missed`` runs them.
    This is what stops the escape hatch from becoming the way the defect comes
    back. No written reason buys an exemption; the only exemption is
    QUOTED_HISTORY, which is capped and separately tested.
    """
    hidden = sorted(
        segment for segment, claims in ROUND_STATUS_CLAIMS.items()
        if not claims
        and segment not in QUOTED_HISTORY
        and list(_ASSERTION_SHAPE.finditer(segment))
    )
    assert not hidden, (
        f"{len(hidden)} segment(s) classified as asserting nothing DO carry "
        f"the shape '<{rp.UPCOMING_ROUND} ... instrument> ... is/are ... "
        "publish/release...'. That is the exact shape of the sentence this "
        "gate exists for. Classify them with the claims they make:\n\n"
        + "\n".join(f"  {segment!r}" for segment in hidden)
    )


def test_the_assertion_shape_backstop_is_not_vacuous():
    """A backstop no sentence has ever matched is not a backstop."""
    matched = [segment for segment, claims in ROUND_STATUS_CLAIMS.items()
               if claims and list(_ASSERTION_SHAPE.finditer(segment))]
    assert matched, (
        "_ASSERTION_SHAPE matches none of the registered claims, so "
        "test_no_non_claim_hides_a_round_status_assertion could not fail on "
        "anything. The pattern is broken, not the registry."
    )


#: The sentence this package shipped, and the restatements of it that the
#: build round's ``_ASSERTION_SHAPE`` did not match. Written as literals on
#: purpose: they are the test's INPUT, not a claim the package makes, and they
#: are why this module's segments are read from the corpus rather than typed.
#: THE LAST ONE IS FIX ROUND 2's: it is the sentence the two hand-typed copies
#: of the status word list disagreed about, and it did not match this shape
#: until the alternation was spliced in from ``_STATUS_VOCABULARY`` instead of
#: being retyped.
_SHAPE_MUST_MATCH = (
    "(The CY 2026 NOAA is not yet published.)",
    "The NOAA for CY 2026 is not yet published.",
    "The CY 2026 round's NOAA is not yet published.",
    "The CY 2026 Application is not yet published.",
    "The CY 2026 NOAA remains unpublished.",
    "The CY 2026 NOAA has not been released.",
    "The CY 2026 Allocation Application has not been issued.",
    "The CY 2026 Allocation Application is not yet open.",
)
#: Sentences the backstop must NOT match, or legitimate `()` classifications
#: become impossible and the escape hatch stops existing.
_SHAPE_MUST_NOT_MATCH = (
    "The CY 2024-2025 NOAA is published.",
    "Aggregate allocation authority the CY 2026 NOAA makes available.",
    "Neither route is still open: the AMIS window closed on August 31, 2026.",
    "CY 2026 is a $5 billion single round.",
)

#: THE BUILD ROUND'S PATTERN, KEPT AS A TEST INPUT. The docstring below claims
#: a count ("three of the eight sentences below"), and a hand-typed count with
#: nothing asserting it is the defect shape this repository keeps being bitten
#: by -- the "seven" that stood there was stale from the moment fix round 2
#: added an eighth entry. Both numbers are now re-derived from
#: ``_SHAPE_MUST_MATCH`` and from this pattern rather than counted by hand.
#: It hard-types "CY 2026" on purpose: it is a superseded artifact being
#: replayed, not a claim this package makes.
_BUILD_ROUND_SHAPE = re.compile(
    r"CY 2026\s+(?:NOAA|Allocation Application|Application Materials)",
    re.IGNORECASE,
)


@pytest.mark.parametrize("sentence", _SHAPE_MUST_MATCH)
def test_the_assertion_shape_catches_the_restatements_it_missed(sentence):
    """F2: the round word and the instrument word are no longer adjacent.

    The build round's pattern was
    ``CY 2026\\s+(?:NOAA|Allocation Application|Application Materials)``, which
    required the two to touch. Three of the eight sentences below are the same
    claim with a word in between, and one of them is a spelling this repository
    already uses.

    BOTH NUMBERS IN THAT SENTENCE ARE MACHINE-CHECKED BELOW (1.6.3 fix round
    3). It said "seven" from the moment fix round 2 added an eighth entry, and
    nothing was watching. The two assertions re-derive the eight from
    ``_SHAPE_MUST_MATCH`` and the three from ``_BUILD_ROUND_SHAPE``, so the
    prose cannot go stale silently again. They are stated inside this
    parametrized test, and therefore re-run once per sentence, rather than as
    a new test function: this docstring is what they exist to keep honest.
    """
    assert len(_SHAPE_MUST_MATCH) == 8, (
        f"the docstring above says EIGHT sentences; _SHAPE_MUST_MATCH now has "
        f"{len(_SHAPE_MUST_MATCH)}. Update the sentence in the same commit "
        "that changes the tuple -- a count in prose with nothing asserting it "
        "is the defect this module's release exists for."
    )
    moved_apart = [s for s in _SHAPE_MUST_MATCH
                   if not _BUILD_ROUND_SHAPE.search(s)]
    assert len(moved_apart) == 3, (
        f"the docstring above says THREE of these sentences put a word "
        f"between the round and the instrument; {len(moved_apart)} do:"
        f"\n\n    " + "\n    ".join(repr(s) for s in moved_apart)
    )
    assert list(_ASSERTION_SHAPE.finditer(sentence)), (
        "_ASSERTION_SHAPE does not match a restatement of the sentence this "
        f"gate exists for, so that restatement could be waved through as `()`:"
        f"\n\n    {sentence!r}"
    )


@pytest.mark.parametrize("sentence", _SHAPE_MUST_NOT_MATCH)
def test_the_assertion_shape_does_not_swallow_everything(sentence):
    """A backstop that matches every sentence forbids the `()` classification.

    Stated as its own test because "make the regex wider" is the obvious
    response to the test above, and a pattern that matches the whole corpus
    would pass it while making the registry unmaintainable.
    """
    assert not list(_ASSERTION_SHAPE.finditer(sentence)), (
        "_ASSERTION_SHAPE matches a sentence that asserts nothing about a "
        f"{rp.UPCOMING_ROUND} instrument's publication, so no such sentence "
        f"could ever be classified `()`:\n\n    {sentence!r}"
    )


def test_the_assertion_shape_does_not_retype_the_status_vocabulary():
    r"""ONE COPY, DERIVED. Two hand-typed copies of one word list is the bug.

    They WERE two copies until 1.6.3's second fix round, and they had already
    diverged: ``_ASSERTION_SHAPE`` was missing ``\bopen\w*`` while
    ``_STATUS_VOCABULARY`` had it, so
    "The CY 2026 Allocation Application is not yet open." was selected, carried
    vocabulary and did NOT match the backstop -- waveable through as ``()`` on
    a 60-character reason with nothing behind it. "not yet open" is one of the
    five false sentences this release removed from shipped source.

    THE RUNTIME CHECK ALONE COULD NOT SEE A RETYPE, AND THIS DOCSTRING SAID IT
    COULD (corrected in 1.6.3 fix round 3). The first assertion below is a
    containment test on two COMPILED patterns, so what it detects is that two
    copies have DIVERGED -- not that two copies exist. The 1.6.3 re-audit
    replaced the splice with a BYTE-IDENTICAL hand-typed literal and this
    module reported 58 passed. The stem walk does not help either: it iterates
    ``_STATUS_VOCABULARY.pattern.split("|")``, so it probes whatever the
    vocabulary currently says, and a byte-identical copy agrees with all of it.

    SO THE DERIVATION IS ASSERTED ON THE SOURCE AS WELL. This test parses its
    own module, finds the single top-level ``_ASSERTION_SHAPE`` assignment and
    requires that assignment's own expression to contain
    ``_STATUS_VOCABULARY.pattern`` as an attribute access. Seen to fail: the
    byte-identical retype above, applied to this tree with that assertion in
    place, gives 1 failed / 57 passed.

    WHAT THE SOURCE CHECK CANNOT SEE, stated narrowly on purpose -- a
    source-level gate hunting for one spelling is the same shape as the word
    list it is guarding, and overclaiming it a second time is how this
    docstring got here:

      * IT CANNOT SEE AN ALIAS. ``_V = _STATUS_VOCABULARY`` and then
        ``_V.pattern``, or any expression that merely EVALUATES to the same
        alternation -- a ``"|".join(...)``, a helper function, a second
        ``re.compile`` whose ``.pattern`` is spliced in -- satisfies this
        assertion while being a second copy in every sense that matters.
      * IT LOOKS AT ONE ASSIGNMENT IN ONE FILE. A third copy of this word list
        anywhere else in the repository is outside both assertions.
      * It reads the AST, not the bytes, so whitespace or a line break between
        the name and the attribute does not matter. That part is deliberate:
        a byte-level search for one spelling would be the same bug again.

    Both assertions are kept. The containment one is what fires when the two
    copies DIVERGE, which is how they came apart the first time; the source
    one is what fires when a second copy is created at all.
    """
    assert _STATUS_VOCABULARY.pattern in _ASSERTION_SHAPE.pattern, (
        "_ASSERTION_SHAPE no longer consumes _STATUS_VOCABULARY.pattern "
        "itself, so this repository is maintaining one word list in two "
        "places again. That is how the two came apart the first time: this "
        "pattern was missing `\\bopen\\w*` while the vocabulary had it, and "
        "'not yet open' -- a sentence this package actually shipped -- was "
        "selected but not backstopped.\n\n"
        f"  vocabulary: {_STATUS_VOCABULARY.pattern}\n"
        f"  shape:      {_ASSERTION_SHAPE.pattern}"
    )

    with open(__file__, encoding="utf-8") as handle:
        module_source = handle.read()
    shape_assignments = [
        node
        for node in ast.parse(module_source).body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "_ASSERTION_SHAPE"
            for target in node.targets
        )
    ]
    assert len(shape_assignments) == 1, (
        f"this module has {len(shape_assignments)} top-level "
        "_ASSERTION_SHAPE assignments; the source check below reads exactly "
        "one and will not guess which of several is the live one."
    )
    spliced = [
        node
        for node in ast.walk(shape_assignments[0])
        if isinstance(node, ast.Attribute)
        and node.attr == "pattern"
        and isinstance(node.value, ast.Name)
        and node.value.id == "_STATUS_VOCABULARY"
    ]
    assert spliced, (
        "_ASSERTION_SHAPE's own SOURCE no longer names "
        "`_STATUS_VOCABULARY.pattern`, so the alternation has been RETYPED "
        "here and this repository is maintaining one word list in two places "
        "again. The containment assertion above cannot catch this by itself: "
        "a byte-identical retype passes it, which is exactly what the 1.6.3 "
        "re-audit demonstrated. Splice the vocabulary in; do not copy its "
        "text.\n\n"
        "  (What this check cannot see is written in the docstring: an alias, "
        "any expression that merely evaluates to the same alternation, and a "
        "copy in any other file all pass it.)"
    )
    for alternative in _STATUS_VOCABULARY.pattern.split("|"):
        stem = alternative.replace(r"\b", "").replace(r"\w*", "")
        probe = f"The {rp.UPCOMING_ROUND} NOAA is {stem}."
        assert _has_vocabulary(probe), (
            f"the alternative {alternative!r} does not match its own stem "
            f"{stem!r}, so this test's probe construction is wrong rather "
            "than the pattern. Fix the probe, not the vocabulary."
        )
        assert list(_ASSERTION_SHAPE.finditer(probe)), (
            f"_STATUS_VOCABULARY admits {stem!r} but _ASSERTION_SHAPE does "
            f"not complete on it:\n\n    {probe!r}\n\n"
            "A word that is good enough to SELECT a segment but not good "
            "enough to BACKSTOP it is exactly the divergence this test "
            "exists for."
        )


def test_the_status_vocabulary_is_not_vacuous():
    """The vocabulary adds failures, so it has to match something real.

    It cannot make this gate blind — nothing about selection consults it for a
    segment that names the round — but a pattern that matched nothing would
    silently switch off the written-reason requirement on every `()` entry.
    """
    matched = [segment for segment in ROUND_STATUS_CLAIMS
               if _has_vocabulary(segment)]
    assert len(matched) >= 20, (
        f"_STATUS_VOCABULARY matches {len(matched)} registry segment(s); 46 "
        "were measured on 2026-09-15. The pattern is broken, and a broken one "
        "makes every `()` entry free."
    )
    assert _has_vocabulary("The CY 2026 NOAA remains unpublished."), (
        "_STATUS_VOCABULARY does not match 'unpublished'. That is the exact "
        "defect this module was rewritten for: `\\bpublished\\b` cannot match "
        "inside `unpublished`, so the stem must be matched WITHOUT a leading "
        "word boundary."
    )


def test_quoted_history_is_small_and_live():
    """The one exemption from the hard backstop, kept small and kept honest."""
    assert QUOTED_HISTORY, (
        "QUOTED_HISTORY is empty, so test_no_non_claim_hides_a_round_status_"
        "assertion's exemption branch is never taken and this test guards "
        "nothing. Delete the exemption rather than leaving it unexercised."
    )
    assert len(QUOTED_HISTORY) <= _MAX_QUOTED_HISTORY, (
        f"{len(QUOTED_HISTORY)} segments are exempted from the assertion-shape "
        f"backstop; the cap is {_MAX_QUOTED_HISTORY}. This list is for records "
        "that QUOTE a superseded release. If it is growing, the escape hatch "
        "has become the classification."
    )
    for segment in QUOTED_HISTORY:
        assert segment in ROUND_STATUS_CLAIMS, (
            f"exempted segment is not in the registry at all: {segment!r}"
        )
        assert not ROUND_STATUS_CLAIMS[segment], (
            "an exempted segment carries claims, so the exemption does "
            f"nothing and says the opposite of the classification: {segment!r}"
        )
        assert len(NON_CLAIM_REASONS.get(segment, "")) >= 60, (
            "an exemption from the hard backstop costs a written reason as "
            f"well as a `()`: {segment!r}"
        )
        assert list(_ASSERTION_SHAPE.finditer(segment)), (
            "this segment is exempted from the assertion-shape backstop but "
            "does not match the shape, so the exemption is parking something "
            f"the backstop was never going to catch: {segment!r}"
        )


# ---------------------------------------------------------------------------
# ANTI-VACUITY. Rule j4: nothing here may pass by having looked at nothing.
# ---------------------------------------------------------------------------

def test_the_scan_reads_a_real_corpus():
    """The corpus, the segmenter and the source walk all still work.

    Stated as separate floors because they fail for different reasons, and a
    single "selected nothing" red cannot tell them apart: a missing baseline, a
    segmenter that stopped splitting, and a source walk pointed at the wrong
    tree all look identical from the selection count.
    """
    for fmt in BASELINE_FORMATS:
        path = os.path.join(BASELINE_DIR, fmt + ".txt")
        assert os.path.exists(path), f"no rendered baseline for {fmt}: {path}"

    assert os.path.isdir(STREAMLIT_ROOT), (
        f"streamlit_app/ is not at {STREAMLIT_ROOT}. It ships in the sdist and "
        "release.yml's sdist job copies it out of the tarball, so this path "
        "resolves in both places — a missing directory means the layout moved "
        "and this scan would silently stop reading a surface that carried a "
        "false round-status comment on the day the round opened."
    )

    files = source_files()
    assert len(files) >= _MIN_SOURCE_FILES, (
        f"the source walk found {len(files)} modules under {SOURCE_ROOT} and "
        f"{STREAMLIT_ROOT}, below the {_MIN_SOURCE_FILES} floor "
        "(run --counts for the measurement). It is pointed at the wrong tree, or the "
        "package moved."
    )

    total = sum(len(segments(text)) for _label, text in corpus())
    assert total >= _MIN_CORPUS_SEGMENTS, (
        f"the corpus segmented into {total} sentences, below the "
        f"{_MIN_CORPUS_SEGMENTS} floor (run --counts for the measurement). The segmenter is "
        "broken, and a broken segmenter selects nothing and passes stage 1."
    )


def test_the_scan_selects_at_least_the_measured_floor(scan):
    """A stage-1 scan that selects ZERO segments must FAIL, not pass."""
    assert len(scan) >= _MIN_SELECTED_OCCURRENCES, (
        f"the scan selected {len(scan)} occurrence(s) about "
        f"{rp.UPCOMING_ROUND}, below the {_MIN_SELECTED_OCCURRENCES} floor "
        "(run --counts for the measurement). Either the corpus shrank, or the "
        "selector stopped matching — and a selector that matches nothing makes "
        "every other test in this module pass on an empty set."
    )
    distinct = {segment for _label, segment in scan}
    assert len(distinct) >= _MIN_SELECTED_SEGMENTS, (
        f"the scan selected {len(distinct)} distinct segment(s), below the "
        f"{_MIN_SELECTED_SEGMENTS} floor (run --counts for the measurement)."
    )


def test_the_corpus_reaches_every_surface_it_claims_to(scan):
    """Baselines, package source and the Streamlit app each contribute.

    A gate satisfied by one surface is not a gate. The 1.6.2 sentence rendered
    in all four formats; the four sentences the BUILD round's selector could
    not see were in package source and in ``streamlit_app/``, which was not in
    the corpus at all.
    """
    labels = {label for label, _segment in scan}
    for fmt in BASELINE_FORMATS:
        assert f"rendered_baseline/{fmt}.txt" in labels, (
            f"nothing about {rp.UPCOMING_ROUND} was selected from "
            f"rendered_baseline/{fmt}.txt. The round-provenance note renders "
            "on all four surfaces; a format contributing none means this gate "
            "is not reading it."
        )
    assert any(label.startswith("nmtcapp/") for label in labels), (
        "no package source module contributed a segment."
    )
    assert any(label.startswith("streamlit_app/") for label in labels), (
        "no streamlit_app module contributed a segment, so the surface that "
        "said the round was 'not yet open' on the day it opened is not being "
        "read."
    )
    assert any(label.endswith(" [#]") for label in labels), (
        "no `#` comment contributed a segment. A false comment is a false "
        "claim in shipped source; four of the sentences that provoked this "
        "rewrite were comments."
    )


def test_every_baseline_format_contributes_a_claim(scan):
    """And each rendered format must contribute a CLASSIFIED CLAIM, not just
    a mention. A format that only ever yields `()` is one stage 2 never reads.
    """
    claimed = {
        label for label, segment in scan
        if ROUND_STATUS_CLAIMS.get(segment)
    }
    for fmt in BASELINE_FORMATS:
        label = f"rendered_baseline/{fmt}.txt"
        assert label in claimed, (
            f"no classified round-status CLAIM was found in {label}."
        )


def test_both_subjects_are_represented_and_no_claim_is_a_negative():
    """NOAA and APPLICATION both bound -- and every registered claim POSITIVE.

    THROUGH 1.6.4 THIS ASSERTED BOTH POLARITIES, on the premise that "the two
    constants disagree with each other right now". They agreed from
    2026-09-17, and the premise was never the point: the registry must bind
    BOTH SUBJECTS so neither constant is a declaration nothing reads.

    THE POLARITY HALF IS INVERTED (1.6.5), NOT DROPPED. This package may
    assert that something HAS happened and may not assert that something HAS
    NOT: "published" is monotone and a stale copy of it is still correct;
    "not published" decays and nothing offline can see it turn. Every
    round-provenance defect in this package's history was a registered
    negative that went false on a day nobody was looking. So a claim with
    ``asserts_published=False`` anywhere in shipped source or rendered output
    is now the finding, whatever the constant says -- and since both
    constants are True, stage 2 would fail it too. This test names the rule
    so the failure reads as the rule and not as a polarity mismatch.

    A flipped constant still fails: True -> False fails every registered
    claim about that subject, which is the only direction a monotone
    constant can be flipped in error.
    """
    subjects = {subject for _s, subject, _a in _CLAIM_ITEMS}
    assert subjects == set(SUBJECT_CONSTANTS), (
        f"the registry adjudicates {sorted(subjects)}; the constants are "
        f"{sorted(SUBJECT_CONSTANTS)}. A subject with no registered claim is "
        "a constant nothing is bound to."
    )
    negatives = sorted(
        segment for segment, _subject, asserts in _CLAIM_ITEMS if not asserts
    )
    assert not negatives, (
        f"{len(negatives)} registered claim(s) assert that a "
        f"{rp.UPCOMING_ROUND} instrument is NOT published. A negative "
        "existence claim about a federal event decays, and this package "
        "ships to disk and is read months later. State what HAS happened, "
        "dated, or say nothing:\n\n"
        + "\n".join(f"  {segment!r}" for segment in negatives)
    )


def test_the_authority_module_is_in_the_corpus():
    """``_round_provenance.py`` is SCANNED now, not excluded.

    The build round excluded it as "the authority", on the stated grounds that
    "its text still reaches this gate through all four rendered baselines".
    That was false for the module's DOCSTRING, which renders nowhere and
    carried round-status prose. This test fails if the exclusion comes back by
    the module being moved out from under the walk.
    """
    path = os.path.join(SOURCE_ROOT, "renderers", "_round_provenance.py")
    assert path in source_files(), (
        f"{path} is not in the source walk. The module that DEFINES the two "
        "constants also states them in prose, in a docstring that renders "
        "nowhere; leaving it unscanned is how its own sentences go unread."
    )


# ---------------------------------------------------------------------------
# STAGE 2 -- CORRECTNESS
# ---------------------------------------------------------------------------

def test_stage_two_has_something_to_adjudicate():
    """Stage 2 parametrises over the registry; an empty one is a silent pass."""
    assert ROUND_STATUS_CLAIMS, "the registry is empty"
    assert len(_CLAIM_ITEMS) >= 20, (
        f"stage 2 adjudicates {len(_CLAIM_ITEMS)} claim(s); 31 "
        "were measured on 2026-09-15. Below this the parametrisation is not "
        "covering the note."
    )


@pytest.mark.parametrize("segment,subject,asserts_published",
                         _CLAIM_ITEMS, ids=_CLAIM_IDS)
def test_a_registered_claim_agrees_with_its_constant(
        segment, subject, asserts_published):
    """The polarity a sentence states must be the polarity the constant holds.

    This is the assertion that would have gone red on 1.6.2's shipped tree.
    """
    constant = SUBJECT_CONSTANTS[subject]
    actual = getattr(rp, constant)
    assert asserts_published == actual, (
        f"a sentence in the shipped package says the {rp.UPCOMING_ROUND} "
        f"{subject} {'IS' if asserts_published else 'IS NOT'} published, and "
        f"_round_provenance.{constant} is {actual}.\n\n"
        f"    {segment!r}\n\n"
        "One of the two is wrong and they are in different files, which is "
        "precisely how 1.6.2 shipped a document that said the CY 2026 NOAA "
        "was unpublished on page 8 and published on page 26. Fix the sentence "
        "in its own module, regenerate tests/rendered_baseline/ if it renders, "
        "and update this registry entry in the same commit."
    )


def test_the_closed_state_items_contribute_segments_no_open_state_item_has(scan):
    """G5-reg (1.7.4, methodology v2 N4): the closed-state corpus items are
    LOAD-BEARING, not decoration.

    The registry floors could not show it -- removing a few corpus items
    cannot cross ``_MIN_SELECTED_SEGMENTS`` (the v1 audit's N4: MC11's floor
    branch could not fire) -- so this asserts it directly: the note rendered
    at ``CLOSED_STATE_DATES`` contributes at least one selected segment that
    no open-state item (baseline or source) contains, and so does EACH date,
    because each renders a P4 shape no other item does. Deleting the closed
    items from ``corpus()`` turns this test red by name (proof recorded in
    the 1.7.4 build report).
    """
    closed, open_state = {}, set()
    for label, segment in scan:
        if label.startswith(CLOSED_STATE_LABEL):
            closed.setdefault(label, set()).add(segment)
        else:
            open_state.add(segment)
    wanted = {CLOSED_STATE_LABEL + iso for iso in CLOSED_STATE_DATES}
    assert set(closed) == wanted, (
        f"closed-state corpus items selected: {sorted(closed)}; expected "
        f"{sorted(wanted)}. The closed branch is reaching this gate only as "
        "f-string skeletons.")
    for label in sorted(closed):
        own = closed[label] - open_state
        assert own, (
            f"{label} contributes no selected segment that the open-state "
            "corpus lacks, so it adds nothing this gate would not see anyway")


def counts() -> dict:
    """The registry's live measurements, for the reporting aid below."""
    sel = selected()
    return {
        "selected occurrences": len(sel),
        "distinct segments": len({seg for _label, seg in sel}),
        "registry keys": len(ROUND_STATUS_CLAIMS),
        "keys with claims": sum(1 for v in ROUND_STATUS_CLAIMS.values() if v),
        "claim items (stage 2)": len(_CLAIM_ITEMS),
        "source modules": len(source_files()),
        "corpus segments": sum(len(segments(t)) for _label, t in corpus()),
    }


if __name__ == "__main__":  # pragma: no cover - a reporting aid
    # ``python -m tests.test_round_status_consistency --counts`` prints the
    # measurements the floors and comments above refer to, so they are read
    # from a run rather than typed (1.7.4; the methodology's carried item).
    import sys as _sys
    if "--counts" in _sys.argv:
        for _name, _value in counts().items():
            print(f"{_value:8,d}  {_name}")

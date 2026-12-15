"""THE CLOSED STATE, THROUGH EVERY SURFACE THAT RENDERS THE NOTE (1.7.4).

WHY THIS MODULE EXISTS (methodology v1 audit N5). Every fixture gate --
the rendered baselines, the invariant allowlist, the attribution allowlist,
the status registry -- renders the note as of ``LAST_VERIFIED``
(``tests/conftest.provenance_note_as_verified``), and when
this module was written ``LAST_VERIFIED`` was before the application
deadline (the 1.7.4 post-close commit moved it past). So the closed-state
branch would otherwise have shipped without ever passing through a
renderer, the attribution scan, a
Streamlit page, ``RecommendationSet.summary()`` or a notebook. Each test
here pins the Eastern date to a closed-state day and renders through the
real surface; each was proven by a mutation that freezes ONLY that
surface's call site to an open-state date (methodology v2 N5a-f, v2.1
RN4a-d) and turns only that surface's node red.

THE MARKERS ARE TYPED HERE, not imported from the renderer, so a renderer
edit cannot move both sides of a comparison.

SURFACES NOT GATED HERE, BY DISPOSITION (v2.1 item 5): notebooks 01/02 call
``app.generate()`` with no date argument, the path the format tests below
prove; the docs-site sample output is a build artifact, redeployed by the
release workflow's ``docs`` job at the tag.
"""
from __future__ import annotations

import contextlib
import datetime as _dt
import re

import pytest

from nmtcapp.renderers import _round_provenance as rp

CLOSED_DAY = _dt.date(2026, 11, 11)
DUE_TODAY_DAY = _dt.date(2027, 1, 14)
#: typed, not imported: a renderer edit must not move both sides.
CLOSED_MARKER = ("THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, 5:00 p.m. ET "
                 "on November 10, 2026, HAS PASSED as of November 11, 2026")


@contextlib.contextmanager
def eastern_date(day):
    real = rp._eastern_today
    rp._eastern_today = lambda: day
    try:
        yield
    finally:
        rp._eastern_today = real


def _squash(text):
    return re.sub(r"\s+", "", text)


@pytest.fixture(scope="module")
def closed_renders(tmp_path_factory):
    from tests.test_invariant_output import FORMATS, _extract
    from nmtcapp.core.application import Application
    from nmtcapp.core.cde import CDEProfile
    from nmtcapp.core.pipeline import Pipeline

    out = tmp_path_factory.mktemp("closed")
    app = Application(cde=CDEProfile.sample(), requested_allocation=65_000_000)
    app.add_pipeline(Pipeline.sample(n=20))
    with eastern_date(CLOSED_DAY):
        paths = app.generate(str(out), formats=list(FORMATS))
        summary = app.recommendations().summary()
    assert set(paths) == set(FORMATS), sorted(paths)
    texts = {fmt: _extract(fmt, path) for fmt, path in paths.items()}
    texts["summary"] = summary
    return texts


@pytest.mark.parametrize("surface", ["markdown", "word", "excel", "pdf", "summary"])
def test_the_closed_state_reaches_the_surface(closed_renders, surface):
    text = closed_renders[surface]
    assert _squash(CLOSED_MARKER) in _squash(text), (
        f"{surface} rendered on {CLOSED_DAY} does not carry the closed-state "
        "paragraph 0")
    assert _squash("with applications due 5:00 p.m. ET") not in _squash(text), (
        f"{surface} on {CLOSED_DAY} still renders the open-state clause")


def test_the_closed_state_note_is_attributed():
    """The attribution gate's TRIGGERS over closed-state text (N4/N5a).

    Every triggered clause that the LV-frozen scan never sees must be on the
    main allowlist or on the closed-state allowlist -- ``_closed_allowlist()``
    below, a function in THIS module (currently empty), kept apart from
    ``tests/attribution_allowlist.txt`` so the main gate's dead-entry check
    does not collide with closed-only clauses. The closed-only list carries
    its own dead-entry check, here.
    """
    from tests.test_attributed_claims import (
        TRIGGERS, _clauses, _exempt, _normalise, _load_allowlist,
        wrapped_fragments)
    from tests.test_invariant_output import _is_prose

    allow = set(_load_allowlist())
    found, exempted = set(), set()
    # SCOPE: the note only. The closed state changes nothing else, and the
    # sample pipeline's street addresses ("1900 W National Ave") trigger
    # "national" on a surface the LV-scenario gate already owns (measured).
    note_lines = []
    for day in (CLOSED_DAY, DUE_TODAY_DAY, _dt.date(2027, 1, 15)):
        note_lines += list(rp.round_provenance_paragraphs(today=day))
    for line in note_lines:
        line = line.strip()
        if not _is_prose(line):
            continue
        for clause in _clauses(line):
            cl = clause.lower()
            if not any(t in cl for t in TRIGGERS):
                continue
            if _exempt(cl, line.lower()):
                exempted.add(_normalise(clause))
                continue
            found.add(_normalise(clause))
    closed_only = set(_closed_allowlist())
    ruled = allow | exempted | closed_only
    absorbed = wrapped_fragments(found - ruled, ruled)
    stray = sorted(found - ruled - set(absorbed))
    # Floor under the measurement (4 triggered clauses at the build head), so
    # a broken splitter or trigger list cannot pass on an empty set.
    assert len(found) >= 3, f"only {len(found)} triggered clauses: scan broken"
    assert not stray, "unattributed closed-state clause(s):\n" + "\n".join(stray)
    # Every closed-only entry must actually render, or it is dead.
    dead = sorted(closed_only - found)
    assert not dead, f"closed-state allowlist entries that never render: {dead}"


def _closed_allowlist():
    return ()


def test_the_due_today_shape_reaches_the_workbook(tmp_path):
    from tests.test_invariant_output import _extract
    from nmtcapp.core.application import Application
    from nmtcapp.core.cde import CDEProfile
    from nmtcapp.core.pipeline import Pipeline

    app = Application(cde=CDEProfile.sample(), requested_allocation=65_000_000)
    app.add_pipeline(Pipeline.sample(n=20))
    with eastern_date(DUE_TODAY_DAY):
        paths = app.generate(str(tmp_path), formats=["excel"])
    text = _extract("excel", paths["excel"])
    assert "THE DEADLINE DATE IS TODAY, January 14, 2027" in text
    assert "EVERY CY 2026 DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED" not in text


def test_a_streamlit_page_renders_the_closed_state(monkeypatch):
    """AppTest runs the script in-process, so the patched clock reaches it."""
    from streamlit.testing.v1 import AppTest
    import tests.streamlit_render as sr

    monkeypatch.setattr(rp, "_eastern_today", lambda: CLOSED_DAY)
    at = AppTest.from_file(str(sr._APP_DIR / "app.py"), default_timeout=300).run()
    assert not at.exception, at.exception
    bodies = " ".join(text for _kind, text in sr.texts(at))
    assert _squash(CLOSED_MARKER) in _squash(bodies), (
        "app.py did not render the closed-state paragraph 0 on " f"{CLOSED_DAY}")
    assert "\\$5 billion" in bodies or "$5 billion" in bodies


def test_notebook_03_prints_the_closed_state(tmp_path):
    """Audit L1: examples/03 cell 25 prints RecommendationSet.summary(), which
    renders paragraph 0. Executed with the kernel's clock pinned by a
    prepended cell (the kernel is a separate process, so monkeypatch here
    cannot reach it)."""
    import os
    import nbformat
    from nbclient import NotebookClient

    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(
        __file__))), "examples", "03_intelligence_and_optimization.ipynb")
    if not os.path.exists(path):
        pytest.skip("examples/ is pruned from the sdist")
    nb = nbformat.read(path, as_version=4)
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    nb.cells.insert(0, nbformat.v4.new_code_cell(
        # THE KERNEL IS ANOTHER PROCESS: pin it to THIS tree's nmtcapp, or it
        # imports whatever the venv's editable install points at (measured:
        # it imported a different checkout and the gate read eecf16b's note).
        f"import sys; sys.path.insert(0, {repo!r})\n"
        "import nmtcapp\n"
        f"assert nmtcapp.__file__.startswith({repo!r}), nmtcapp.__file__\n"
        "import datetime as _d\n"
        "from nmtcapp.renderers import _round_provenance as _rp\n"
        f"_rp._eastern_today = lambda: _d.date({CLOSED_DAY.year}, "
        f"{CLOSED_DAY.month}, {CLOSED_DAY.day})"))
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(tmp_path)}}).execute()
    out = " ".join(
        o.get("text", "") for c in nb.cells if c.cell_type == "code"
        for o in c.get("outputs", []) if o.get("output_type") == "stream")
    assert _squash(CLOSED_MARKER) in _squash(out), (
        "notebook 03's printed recommendations did not carry the closed P0")


@pytest.mark.parametrize("iso", ["2026-10-08", "2026-11-10", "2026-11-11",
                                 "2027-01-07", "2027-01-14", "2027-01-15"])
def test_every_note_paragraph_fits_one_excel_row(iso):
    """Excel row heights (v2.1 item 5 / RL5). The workbook caps a row at
    ``MAX_ROW_HEIGHT`` and CLIPS (``excel_builder``: ``min(MAX_ROW_HEIGHT,
    required_row_height(...))``), so a paragraph that outgrows the cap loses
    text silently in Excel. All five paragraphs, at both sides of every
    round-close seam."""
    from nmtcapp.renderers._sheet_geometry import (
        MAX_ROW_HEIGHT, required_row_height)
    from nmtcapp.renderers.excel_builder import DASHBOARD_FULL_SPAN_PTS
    paras = rp.round_provenance_paragraphs(today=_dt.date.fromisoformat(iso))
    heights = [required_row_height(p, DASHBOARD_FULL_SPAN_PTS, 9) for p in paras]
    assert max(heights) < MAX_ROW_HEIGHT, (iso, heights)


#: v2.1 RN4: every Streamlit page, cold, closed state. Parametrised over the
#: page DIRECTORY (page_files), not a list, so a new page is gated on arrival.
#: app.py is one of the nodes; ``test_a_streamlit_page_renders_the_closed_
#: state`` above is the N5d node for it and also checks the $ survives md().
def _page_files():
    from tests.test_streamlit_surface_enumeration import page_files
    return sorted(page_files())


@pytest.mark.parametrize("relpath", _page_files())
def test_every_page_renders_the_closed_state(monkeypatch, relpath):
    """Instant: Eastern date 2026-11-11 (rp._eastern_today patched; AppTest
    runs the page in-process). Assertion: the page's rendered prose contains
    the typed closed-state marker and NOT the open clause. Pages 2 and 3
    render P0 above their st.stop(), so a cold run with no session state
    reaches it."""
    from streamlit.testing.v1 import AppTest
    import tests.streamlit_render as sr

    monkeypatch.setattr(rp, "_eastern_today", lambda: CLOSED_DAY)
    at = AppTest.from_file(str(sr._APP_DIR / relpath), default_timeout=300).run()
    assert not at.exception, at.exception
    bodies = _squash(" ".join(text for _kind, text in sr.texts(at)))
    assert _squash(CLOSED_MARKER) in bodies, (
        f"{relpath} did not render the closed-state paragraph 0 on {CLOSED_DAY}")
    assert _squash("with applications due 5:00 p.m. ET") not in bodies, relpath

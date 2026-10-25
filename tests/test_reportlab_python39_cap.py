"""Every reportlab requirement keeps Python 3.9 off reportlab 5.1+ (1.7.4).

THE DEFECT (measured 2026-10-24 on the published 1.7.3)
=======================================================

reportlab 5.1.0 (uploaded 2026-10-22) declares ``Requires-Python >=3.9,<4``
and raises ``ImportError: reportlab requires 3.10+`` from its ``__init__`` on
3.9. So on Python 3.9 ``pip install "nmtc-application-builder[output]==1.7.3"``
resolves reportlab 5.1.0, ``renderers/pdf_builder``'s import guard sets
``_REPORTLAB_AVAILABLE = False``, and ``Application.generate()`` returns no
``pdf`` path while logging "PDF output skipped: reportlab is not installed"
-- about a library that IS installed.

THE FIX is a marker-scoped cap on every requirement that names reportlab:
``reportlab>=4.0.0,<5.1; python_version < '3.10'`` beside the unchanged
``reportlab>=4.0.0; python_version >= '3.10'``. It is NOT the deferred
renderer-bounds decision (see the note in pyproject.toml): it bounds no
Python on which reportlab's own support claim is true.

WHAT THIS GATE HOLDS, and how far it is grep-proof
==============================================

It does not keep a list of extras. It finds EVERY requirement string whose
distribution is reportlab, in every block of ``pyproject.toml`` and in
``streamlit_app/requirements.txt``, and requires that:

  * every reportlab requirement carries an environment marker (an unmarked
    one would apply to 3.9 uncapped);
  * every one whose marker admits Python 3.9 carries exactly ``<5.1`` and
    rejects 5.1.0, 5.1.1, 5.2.0 and 6.0 (fix round 2, audit L1: ``!=5.1.0``
    passed the first version of this gate);
  * every block that mentions reportlab at all has a requirement covering
    BOTH sides (a 3.9 line and a 3.10+ line), so a new extra cannot add
    "reportlab>=4.0.0" alone, and a block cannot lose its 3.10+ line.

Requirement strings are read in BOTH TOML quote styles (fix round 2, L1: a
single-quoted 'reportlab>=4.0.0' was invisible until the wheel was rebuilt).
LIMIT: the reader is a regex over ``name = [ ... ]`` blocks, not a TOML
parser (tomllib is 3.11+); a reportlab requirement written in some other
TOML shape is caught by the wheel-metadata test once the wheel is rebuilt,
which CI's non-editable install does.

The same rules are applied to the built wheel's METADATA (``Requires-Dist``)
when one is available -- the installed distribution's metadata if this is an
install, or ``NMTCAPP_WHEEL=<path.whl>`` -- because METADATA is what pip
actually reads. Markers are evaluated with ``packaging`` (a pip/setuptools
dependency, present wherever this suite runs).

IT DOES NOT CHECK the 3.10+ side's upper bound: there is none, by ruling
(the six-dependency round).
"""
from __future__ import annotations

import os
import re
import zipfile

import pytest

from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet

from tests.test_output_extra_is_named import _pyproject_text

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_FIRST_BROKEN = "5.1"           # the first reportlab release that will not import on 3.9
#: Fix round 2 (audit L1): "admits 5.1.0" is not enough -- "!=5.1.0" passed.
#: The 3.9 specifier must reject every one of these, and must spell the
#: bound as "<5.1" exactly.
_MUST_REJECT_ON_39 = ("5.1.0", "5.1.1", "5.2.0", "6.0")
#: Any TOML string, either quote style (audit L1: single-quoted strings were
#: invisible to the block reader).
_TOML_STRING = re.compile(r'"([^"]*)"|\'([^\']*)\'')
_PY39 = {"python_version": "3.9", "python_full_version": "3.9.25"}
_PY310 = {"python_version": "3.10", "python_full_version": "3.10.0"}


def _is_reportlab(req: str) -> bool:
    return re.split(r"[<>=!~\[; ]", req.strip(), maxsplit=1)[0].lower() == "reportlab"


def _applies(req: Requirement, env: dict) -> bool:
    if req.marker is None:
        return True
    full = {"extra": ""}
    full.update(env)
    return req.marker.evaluate(full)


def _block_problems(where: str, reqs: list) -> list:
    """Problems with one block's reportlab requirements (strings)."""
    problems = []
    parsed = [Requirement(r) for r in reqs]
    for raw, req in zip(reqs, parsed):
        if req.marker is None:
            problems.append(f"{where}: {raw!r} has no python_version marker, so "
                            "Python 3.9 resolves it uncapped")
        if _applies(req, _PY39):
            spec = SpecifierSet(str(req.specifier))
            admitted = [v for v in _MUST_REJECT_ON_39 if spec.contains(v, prereleases=True)]
            if admitted:
                problems.append(f"{where}: {raw!r} applies on Python 3.9 and admits "
                                f"reportlab {admitted}; {_FIRST_BROKEN}+ raises ImportError there")
            if not any(s.operator == "<" and s.version == _FIRST_BROKEN for s in spec):
                problems.append(f"{where}: {raw!r} applies on Python 3.9 without the "
                                f"exact upper bound <{_FIRST_BROKEN}")
    if not any(_applies(r, _PY39) for r in parsed):
        problems.append(f"{where}: no reportlab requirement applies on Python 3.9 "
                        "(the 3.9 line is missing)")
    if not any(_applies(r, _PY310) for r in parsed):
        problems.append(f"{where}: no reportlab requirement applies on Python 3.10+ "
                        "(the 3.10+ line is missing)")
    return problems


def _pyproject_blocks() -> dict:
    """``{block: [reportlab requirement, ...]}`` for EVERY block in pyproject
    that names reportlab -- found by content, not by a list of extras."""
    out = {}
    for name, body in re.findall(r"^\s*(dependencies|\w[\w.-]*)\s*=\s*\[(.*?)^\]",
                                 _pyproject_text(), re.M | re.S):
        reqs = [a or b for a, b in _TOML_STRING.findall(body)]
        reqs = [r for r in reqs if r and _is_reportlab(r)]
        if reqs:
            out[name] = reqs
    return out


def test_every_pyproject_reportlab_requirement_caps_python_39():
    blocks = _pyproject_blocks()
    # Floor under the measurement: [pdf], [output], [docs], [dev] at 1.7.4.
    assert len(blocks) >= 4, f"only {sorted(blocks)} name reportlab: the reader is broken"
    problems = [p for name, reqs in sorted(blocks.items())
                for p in _block_problems(f"pyproject.toml [{name}]", reqs)]
    assert not problems, "\n".join(problems)


def test_no_reportlab_line_escapes_the_block_reader():
    """Grep-proof: every line of pyproject.toml that QUOTES a reportlab
    requirement is one the block reader saw. A reportlab requirement added in
    a shape the reader misses cannot pass by being invisible."""
    text = _pyproject_text()
    # A quoted string starting "reportlab" then a specifier, marker or end:
    # prose that merely mentions the name ("reportlab requires 3.10+") is not
    # a requirement.
    quoted = [m for m in re.findall(
        r'"(reportlab\s*(?:[<>=!~;\[][^"]*)?)"|\'(reportlab\s*(?:[<>=!~;\[][^\']*)?)\'',
        text, re.I)]
    quoted = [a or b for a, b in quoted]
    seen = [r for reqs in _pyproject_blocks().values() for r in reqs]
    assert sorted(quoted) == sorted(seen), (quoted, seen)


def test_the_streamlit_app_requirements_cap_python_39_if_they_name_reportlab():
    path = os.path.join(_ROOT, "streamlit_app", "requirements.txt")
    if not os.path.exists(path):
        pytest.skip("streamlit_app/requirements.txt absent")
    reqs = [ln.split("#", 1)[0].strip() for ln in open(path, encoding="utf-8")]
    reqs = [r for r in reqs if r and _is_reportlab(r)]
    if not reqs:
        return   # 1.7.4: the app does not list reportlab; it gets it from nowhere
    assert not _block_problems("streamlit_app/requirements.txt", reqs)


def _metadata_text():
    """The METADATA pip reads: NMTCAPP_WHEEL's, else the installed dist's."""
    wheel = os.environ.get("NMTCAPP_WHEEL")
    if wheel:
        with zipfile.ZipFile(wheel) as zf:
            name = next(n for n in zf.namelist() if n.endswith(".dist-info/METADATA"))
            return wheel, zf.read(name).decode("utf-8")
    from importlib import metadata
    try:
        reqs = metadata.requires("nmtc-application-builder") or []
    except metadata.PackageNotFoundError:
        pytest.skip("nmtc-application-builder is not installed and NMTCAPP_WHEEL is unset")
    # requires() reads Requires-Dist from whatever metadata the install has
    # (METADATA, or PKG-INFO for an editable build), so reconstruct the lines.
    return "installed metadata", "\n".join("Requires-Dist: " + r for r in reqs)


def test_the_built_metadata_caps_reportlab_on_python_39_in_every_extra():
    where, text = _metadata_text()
    by_extra: dict = {}
    for line in text.splitlines():
        if not line.startswith("Requires-Dist:"):
            continue
        raw = line.split(":", 1)[1].strip()
        if not _is_reportlab(raw):
            continue
        extras = re.findall(r'extra\s*==\s*"([^"]+)"', raw)
        by_extra.setdefault(extras[0] if extras else "", []).append(raw)
    assert len(by_extra) >= 4, f"{where}: reportlab under only {sorted(by_extra)}"
    problems = []
    for extra, reqs in sorted(by_extra.items()):
        parsed = [Requirement(r) for r in reqs]
        env39 = dict(_PY39, extra=extra)
        env310 = dict(_PY310, extra=extra)
        on39 = [r for r in parsed if r.marker is None or r.marker.evaluate(env39)]
        on310 = [r for r in parsed if r.marker is None or r.marker.evaluate(env310)]
        if not on39 or not on310:
            problems.append(f"{where} [{extra}]: a Python side has no reportlab requirement")
        for r in on39:
            spec = SpecifierSet(str(r.specifier))
            admitted = [v for v in _MUST_REJECT_ON_39 if spec.contains(v, prereleases=True)]
            if admitted:
                problems.append(f"{where} [{extra}]: {r} admits reportlab {admitted} on 3.9")
            if not any(s.operator == "<" and s.version == _FIRST_BROKEN for s in spec):
                problems.append(f"{where} [{extra}]: {r} lacks the exact bound <{_FIRST_BROKEN}")
    assert not problems, "\n".join(problems)

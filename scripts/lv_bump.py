"""The scripted LAST_VERIFIED bump -- the ONE post-audit edit of a release.

usage:
    python -I scripts/lv_bump.py <repo> <old-iso> <new-iso> --release-date <iso>
    python -B -m tests.regen_rendered_baseline          (from <repo>)
    python -I <audited copy of lv_bump_check.py> <repo> <audited-head> \
        <old-iso> <new-iso> --release-date <iso>

WHAT IT DOES (round-close methodology v2 B4, v2.1 RN2; 1.7.4 build):
  * refuses a bump that CROSSES a Table 1 row date: the fixtures render the
    note as of LAST_VERIFIED, so a crossing changes paragraph 2-4 CONTENT and
    is not a date bump;
  * rp: ``LAST_VERIFIED = "<old>"`` -> ``"<new>"`` (RECHECK_AFTER follows);
  * tests/invariant_allowlist.txt: every ``<old>`` ISO, and the digit-masked
    "<Month> N N" ONLY in the four contexts where the note renders
    LAST_VERIFIED ("As of ", "GENERATED, ", "confirmed published on ",
    "as of ") -- the masked form is ambiguous with other dates in the month;
  * tests/test_round_status_consistency.py: ISO and US long form;
  * THE RELEASE DATE (1.7.4): CHANGELOG.md's current heading
    ``## [X.Y.Z] — UNRELEASED`` -> ``## [X.Y.Z] — <release-date>``, CITATION.cff's
    ``date-released`` -> ``<release-date>``, and one record line inserted after
    the ``<!-- human-check:begin -->`` marker. The release date is the planned
    TAG date, passed explicitly; it is never inferred;
  * deletes every __pycache__ under nmtcapp/, tests/ and streamlit_app/: the
    rp rewrite keeps the byte count and usually the second, so a cached .pyc
    can still match and the regen would render the OLD date (v2.1, measured).

Everything else a release-day human writes (the human-check record) goes
between the two markers, by hand, and lv_bump_check.py enforces that.
"""
import datetime as d
import os
import re
import shutil
import sys

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
BEGIN = "<!-- human-check:begin -->"


def us(iso):
    y, m, dd = (int(x) for x in iso.split("-"))
    return f"{MONTHS[m - 1]} {dd}, {y}"


def mon(iso):
    return MONTHS[int(iso.split("-")[1]) - 1]


def main(argv):
    args = list(argv)
    release = None
    if "--release-date" in args:
        i = args.index("--release-date")
        release = args[i + 1]
        del args[i:i + 2]
    if len(args) != 3 or release is None:
        sys.exit(__doc__)
    repo, old, new = args
    for iso in (old, new, release):
        d.date.fromisoformat(iso)
    if d.date.fromisoformat(release) < d.date.fromisoformat(new):
        sys.exit(f"REFUSED: release date {release} is before the check {new}")

    def path(rel):
        return os.path.join(repo, rel)

    def sub(rel, pairs):
        with open(path(rel), encoding="utf-8") as fh:
            s = fh.read()
        t = s
        for a, b in pairs:
            t = t.replace(a, b)
        with open(path(rel), "w", encoding="utf-8") as fh:
            fh.write(t)
        return s != t

    sys.path.insert(0, os.path.abspath(repo))
    from nmtcapp.renderers import _round_provenance as rp_mod
    lo, hi = d.date.fromisoformat(old), d.date.fromisoformat(new)
    crossed = [r.iso for r in rp_mod.NOAA_TABLE_1
               if lo < d.date.fromisoformat(r.iso) <= hi]
    if crossed:
        sys.exit(f"REFUSED: {old} -> {new} crosses Table 1 row date(s) "
                 f"{crossed}; that is a content change, not a mechanical bump")

    rp = "nmtcapp/renderers/_round_provenance.py"
    if not sub(rp, [(f'LAST_VERIFIED = "{old}"', f'LAST_VERIFIED = "{new}"')]):
        sys.exit(f'REFUSED: {rp} has no LAST_VERIFIED = "{old}"')
    masked = [(f"{k} {mon(old)} N N", f"{k} {mon(new)} N N")
              for k in ("As of", "GENERATED,", "confirmed published on", "as of")]
    sub("tests/invariant_allowlist.txt", [(old, new)] + masked)
    sub("tests/test_round_status_consistency.py", [(old, new), (us(old), us(new))])

    # THE RELEASE DATE: CHANGELOG heading, CITATION date-released, one record line.
    with open(path("CHANGELOG.md"), encoding="utf-8") as fh:
        cl = fh.read()
    heads = list(re.finditer(r"^## \[(\d+\.\d+\.\d+)\] — UNRELEASED$", cl, re.M))
    first = re.search(r"^## \[", cl, re.M)
    if len(heads) != 1 or heads[0].start() != first.start():
        sys.exit("REFUSED: CHANGELOG.md's newest heading is not the one "
                 "'## [X.Y.Z] — UNRELEASED' heading")
    version = heads[0].group(1)
    cl = cl[:heads[0].start()] + f"## [{version}] — {release}" + cl[heads[0].end():]
    if cl.count(BEGIN) != 1:
        sys.exit(f"REFUSED: CHANGELOG.md must carry exactly one {BEGIN}")
    record = (f"\n* `LAST_VERIFIED` {old} → {new}, set by `scripts/lv_bump.py`; "
              f"`RECHECK_AFTER` follows it by `RECHECK_CADENCE_DAYS`. Release "
              f"date {release}.")
    cl = cl.replace(BEGIN, BEGIN + record, 1)
    with open(path("CHANGELOG.md"), "w", encoding="utf-8") as fh:
        fh.write(cl)
    with open(path("CITATION.cff"), encoding="utf-8") as fh:
        cff = fh.read()
    cff, n = re.subn(r'^date-released: "[0-9-]+"$', f'date-released: "{release}"',
                     cff, flags=re.M)
    if n != 1:
        sys.exit("REFUSED: CITATION.cff has no single date-released line")
    with open(path("CITATION.cff"), "w", encoding="utf-8") as fh:
        fh.write(cff)

    for top in ("nmtcapp", "tests", "streamlit_app"):
        for dirpath, dirnames, _ in os.walk(path(top)):
            if "__pycache__" in dirnames:
                shutil.rmtree(os.path.join(dirpath, "__pycache__"))
    print(f"bumped {old} -> {new}; release date {release} "
          "(bytecode caches removed; regenerate with python -B)")


if __name__ == "__main__":
    main(sys.argv[1:])

"""Mechanical check that a LAST_VERIFIED bump changed nothing but LV-derived text.

usage (run the AUDITED HEAD's copy of this file, never the working tree's,
so a bump cannot also edit its own checker):

    # after `git commit` of the bump, on a CLEAN tree (index == HEAD == worktree)
    git -C <repo> show <audited-head>:scripts/lv_bump_check.py > /tmp/lvcheck.py
    python -I /tmp/lvcheck.py <repo> <audited-head> <old-iso> <new-iso> \
        --release-date <iso>

Exit 0 = the working tree is the audited head with ONLY the scripted bump
(scripts/lv_bump.py) plus the baseline regen plus human-check record lines
added inside the marked region of the current CHANGELOG entry. Exit 1 =
anything else, with every PROBLEM printed.

DESIGN (round-close methodology v2.1 RN2; 1.7.4 build edit-check EN2/EN4):

  1. ONE-DIRECTION SUBSTITUTION, EXACT BYTES. For every changed file except
     CHANGELOG.md, CITATION.cff and the PDF baseline: take the AUDITED file,
     substitute old -> new (each spelling in SUBS) and require the working
     tree to equal the result byte for byte. A reverted occurrence, a joined
     line, an indent, a masked "October N N" swapped back -- all differ.
  2. CHANGELOG.md (EN2): ADDITIONS ONLY, INSIDE THE MARKED REGION. The
     audited file, with its one ``## [X.Y.Z] — UNRELEASED`` heading dated to
     ``--release-date``, must be a SUBSEQUENCE of the working file, and every
     added line must sit between ``<!-- human-check:begin -->`` and
     ``<!-- human-check:end -->``, which must both be inside the current
     (first) entry. So a rewritten historical date, a changed published test
     count, an edit anywhere outside the markers, or a deleted line all fail;
     the edit-check measured both of the first two exiting 0 under v2.1.
  3. CITATION.cff: exact bytes after setting ``date-released`` to
     ``--release-date``; the CHANGELOG heading date must equal it.
  4. THE PDF BASELINE is compared as a TOKEN sequence with page-marker /
     running-header / page-number runs removed, after the same substitution
     applied to the tokens, because the renderer reflows a paragraph when a
     date's width changes (a word crosses a page break; measured). THAT MAKES
     THIS CHECKER BLIND TO PDF LAYOUT (EN4): deleting a page-header run or
     moving a line break passes here. THE PDF GUARD IS
     ``tests/test_rendered_output_baseline.py::test_the_rendered_output_
     matches_the_reviewed_baseline[pdf]``, which compares the regenerated
     baseline to a fresh render line for line and goes red on both (shown in
     the 1.7.4 build report); CI green on main is required before the tag.
  5. EVERY FILE STATE IS LISTED (``git status --porcelain --untracked-files
     =all`` and ``git diff --name-status <head>``). Added, deleted, renamed
     and untracked files fail; modified files outside the allowed set fail.
     IT CERTIFIES WHAT IS COMMITTED (1.7.4 fix round 2, audit N2): the index
     must equal the working tree and HEAD must equal the working tree, so a
     change staged or committed and then hidden by restoring the working
     copy cannot pass. Run it after committing the bump, on a clean tree.
  8. THE HUMAN-CHECK RECORD IS PROSE ONLY (audit L2): an added line between
     the markers may not be a heading (``#`` ...) or contain ``## [``.
  9. THE RELEASE DATE IS NOT BEFORE THE RE-CHECK DATE (audit L3).
  6. LV MOVED EVERYWHERE TOGETHER: rp carries exactly
     ``LAST_VERIFIED = "<new>"`` and no ``"<old>"``; no allowed file still
     holds an old spelling it held at the audited head.
  7. COMPILES, IMPORTS, RENDERS: compileall over nmtcapp/ and tests/, then a
     ``-I -B`` subprocess with this repo first on sys.path imports
     _round_provenance (asserting where from), checks LAST_VERIFIED == new,
     and renders at the new LV, 2026-11-11, 2027-01-14 and with no argument.
"""
import difflib
import os
import re
import subprocess
import sys

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
BEGIN, END = "<!-- human-check:begin -->", "<!-- human-check:end -->"
RP = "nmtcapp/renderers/_round_provenance.py"
PDF = "tests/rendered_baseline/pdf.txt"
CHANGELOG, CITATION = "CHANGELOG.md", "CITATION.cff"
ALLOWED = {RP, "tests/invariant_allowlist.txt",
           "tests/test_round_status_consistency.py", CHANGELOG, CITATION,
           "tests/rendered_baseline/excel.txt",
           "tests/rendered_baseline/markdown.txt", PDF,
           "tests/rendered_baseline/word.txt"}
#: The masked LV spelling is substituted only where the note renders
#: LAST_VERIFIED (or the generation date frozen to it) -- "October N N" is
#: also the 6 Oct Registration row. Listed independently of lv_bump.py.
_MASK_CONTEXTS = ("As of ", "GENERATED, ", "confirmed published on ", "as of ")


def us(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{MONTHS[m - 1]} {d}, {y}"


def mon(iso):
    return MONTHS[int(iso.split("-")[1]) - 1]


def main(argv):
    args = list(argv)
    release = None
    if "--release-date" in args:
        i = args.index("--release-date")
        release = args[i + 1]
        del args[i:i + 2]
    if len(args) != 4 or release is None:
        sys.exit(__doc__)
    repo, head, old_iso, new_iso = args
    repo = os.path.abspath(repo)
    subs = [(us(old_iso), us(new_iso)), (old_iso, new_iso)] + [
        (f"{c}{mon(old_iso)} N N", f"{c}{mon(new_iso)} N N") for c in _MASK_CONTEXTS]

    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True,
                              text=True, check=True).stdout

    def at_head(path):
        return git("show", f"{head}:{path}")

    def read(path):
        full = os.path.join(repo, path)
        if not os.path.exists(full):
            return None
        with open(full, encoding="utf-8") as fh:
            return fh.read()

    def substitute(text):
        for a, b in subs:
            text = text.replace(a, b)
        return text

    def pdf_tokens(text):
        text = re.sub(r"@@PAGE \d+\n[^\n]*CONFIDENTIAL\n(?:Page \d+\n)?", "\n", text)
        return text.split()

    def first_diff(expected, actual):
        el, al = expected.split("\n"), actual.split("\n")
        for i in range(max(len(el), len(al))):
            if (el[i] if i < len(el) else None) != (al[i] if i < len(al) else None):
                return i + 1
        return -1

    problems = []

    # 9. release date not before the check (lv_bump.py refuses it too, but
    # the checker must not rely on the bump script it is checking)
    if release < new_iso:
        problems.append(f"--release-date {release} is before the re-check date {new_iso}")

    # 5b. certify the COMMIT: index == worktree, HEAD == worktree
    unstaged = git("diff", "--name-only").strip()
    if unstaged:
        problems.append("the index differs from the working tree (stage and "
                        "commit the bump, or reset): " + unstaged.replace("\n", ", "))
    if git("diff", "--name-only", "HEAD").strip():
        problems.append("the working tree differs from HEAD: commit the bump "
                        "before checking, so what is certified is what is pushed")

    # 5. every file state
    changed = set()
    for line in git("diff", "--name-status", head).splitlines():
        code, *paths = line.split("\t")
        if code[0] != "M":
            problems.append(f"{code} {' -> '.join(paths)}: files may only be MODIFIED")
        changed.update(paths)
    for line in git("status", "--porcelain", "--untracked-files=all").splitlines():
        if line.startswith("??"):
            problems.append(f"untracked file {line[3:]}")
    for f in sorted(changed - ALLOWED):
        problems.append(f"{f}: outside the allowed set")

    # 1/4. exact one-direction substitution (PDF by token)
    for f in sorted((changed & ALLOWED) - {CHANGELOG, CITATION}):
        actual = read(f)
        if actual is None:
            problems.append(f"{f}: missing from the working tree")
            continue
        if f == PDF:
            exp_t = substitute(" ".join(pdf_tokens(at_head(f)))).split()
            if exp_t != pdf_tokens(actual):
                problems.append(f"{f}: differs from old->new substitution beyond reflow")
            continue
        expected = substitute(at_head(f))
        if expected != actual:
            problems.append(f"{f}: not the exact old->new substitution "
                            f"(first at line {first_diff(expected, actual)})")

    # 2. CHANGELOG: additions only, inside the marked region of the current entry
    cl_head, cl_now = at_head(CHANGELOG), read(CHANGELOG)
    heads = list(re.finditer(r"^## \[(\d+\.\d+\.\d+)\] — UNRELEASED$", cl_head, re.M))
    first = re.search(r"^## \[", cl_head, re.M)
    if len(heads) != 1 or heads[0].start() != first.start():
        problems.append(f"{CHANGELOG} at {head}: the newest heading is not the one "
                        "'## [X.Y.Z] — UNRELEASED' heading")
    elif cl_now is None:
        problems.append(f"{CHANGELOG}: missing from the working tree")
    else:
        version = heads[0].group(1)
        dated = (cl_head[:heads[0].start()] + f"## [{version}] — {release}"
                 + cl_head[heads[0].end():])
        old_lines, new_lines = dated.split("\n"), cl_now.split("\n")
        try:
            b = old_lines.index(BEGIN)
            e = old_lines.index(END)
        except ValueError:
            b = e = -1
        second = [i for i, l in enumerate(old_lines) if l.startswith("## [")][1:2]
        if b < 0 or e < 0 or not (b < e) or (second and e > second[0]) \
                or old_lines.count(BEGIN) != 1 or old_lines.count(END) != 1:
            problems.append(f"{CHANGELOG} at {head}: the {BEGIN} / {END} pair is "
                            "not exactly once, in order, inside the current entry")
        else:
            sm = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    continue
                if tag != "insert":
                    problems.append(
                        f"{CHANGELOG}: line {i1 + 1} of the audited entry is "
                        f"{'deleted' if tag == 'delete' else 'rewritten'} "
                        f"({old_lines[i1][:70]!r}); only ADDITIONS between the "
                        "human-check markers are allowed")
                elif not (b < i1 <= e):
                    problems.append(
                        f"{CHANGELOG}: {j2 - j1} line(s) added at line {j1 + 1}, "
                        "outside the human-check markers of the current entry")
                else:
                    for k in range(j1, j2):
                        line = new_lines[k]
                        if line.lstrip().startswith("#") or "## [" in line:
                            problems.append(
                                f"{CHANGELOG}: line {k + 1} added between the "
                                f"human-check markers is a heading ({line[:60]!r}); "
                                "the record is prose only")

    # 3. CITATION.cff: date-released only
    cff_head, cff_now = at_head(CITATION), read(CITATION)
    expected_cff, n = re.subn(r'^date-released: "[0-9-]+"$',
                              f'date-released: "{release}"', cff_head, flags=re.M)
    if n != 1:
        problems.append(f"{CITATION} at {head}: no single date-released line")
    elif cff_now != expected_cff:
        problems.append(f"{CITATION}: not exactly date-released -> {release} "
                        f"(first at line {first_diff(expected_cff, cff_now or '')})")

    # 6. LV moved everywhere together
    rp_now = read(RP) or ""
    if RP not in changed:
        problems.append(f"{RP}: unchanged -- LAST_VERIFIED was not bumped")
    if f'LAST_VERIFIED = "{new_iso}"' not in rp_now:
        problems.append(f'{RP}: LAST_VERIFIED = "{new_iso}" absent')
    if f'"{old_iso}"' in rp_now:
        problems.append(f'{RP}: still carries "{old_iso}"')
    for f in sorted(ALLOWED - {CHANGELOG, CITATION}):
        before, now = at_head(f), read(f)
        if now is None:
            problems.append(f"{f}: missing from the working tree")
            continue
        hay = " ".join(pdf_tokens(now)) if f == PDF else now
        for a, _b in subs:
            if a in before and a in hay:
                problems.append(f"{f}: old spelling {a!r} still present")

    # 7. compiles, imports, renders
    cc = subprocess.run([sys.executable, "-m", "compileall", "-q",
                         os.path.join(repo, "nmtcapp"), os.path.join(repo, "tests")],
                        capture_output=True, text=True)
    if cc.returncode:
        problems.append("compileall failed: " + (cc.stdout + cc.stderr).strip()[-300:])
    probe = (
        "import sys, datetime as d\n"
        f"sys.path.insert(0, {repo!r})\n"
        "from nmtcapp.renderers import _round_provenance as rp\n"
        f"assert rp.__file__.startswith({repo!r}), rp.__file__\n"
        f"assert rp.LAST_VERIFIED == {new_iso!r}, rp.LAST_VERIFIED\n"
        f"for day in (d.date.fromisoformat({new_iso!r}), d.date(2026, 11, 11), "
        "d.date(2027, 1, 14)):\n"
        "    rp.round_provenance_paragraphs(today=day)\n"
        "rp.round_provenance_paragraphs()\n"
    )
    im = subprocess.run([sys.executable, "-I", "-B", "-c", probe],
                        capture_output=True, text=True)
    if im.returncode:
        tail = (im.stderr.strip().splitlines() or ["?"])[-1]
        problems.append("import/render failed: " + tail)

    print("changed:", sorted(changed))
    if cl_now is not None:
        added = [l for l in difflib.ndiff(cl_head.split("\n"), cl_now.split("\n"))
                 if l.startswith("+ ")]
        print(f"CHANGELOG.md lines added ({len(added)}), for review by eye:")
        for line in added:
            print("   ", line[2:][:160])
    for p in problems:
        print("PROBLEM:", p)
    print("RESULT:", "PASS" if not problems else "FAIL")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

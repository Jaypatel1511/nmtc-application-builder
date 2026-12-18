#!/bin/bash
# Self-test of scripts/lv_bump_check.py (round-close v2.1 RN2; 1.7.4 build EN2/EN4).
#
# usage: lv_check_selftest.sh <scratch-clone> <audited-head> <python>
#
# <scratch-clone> MUST be a throwaway full clone: every case runs
# `git reset --hard <audited-head>` and `git clean -fd` in it. Each case
# resets to the audited head, applies the clean scripted bump
# (2026-10-08 -> 2026-11-02, release date 2026-11-03) and the -B regen,
# applies ONE edit, COMMITS it (git commit -a: tracked and staged changes;
# untracked files stay untracked), then runs the AUDITED HEAD's copy of the
# checker on that commit -- the runbook order since 1.7.4 fix round 2 (N2).
# Rows flagged "nocommit" test the uncommitted states themselves.
# Columns: id | edit | checker exit | expected | verdict | first PROBLEM.
# The two EN4 rows also run the rendered-baseline gate, which is the PDF
# guard the checker is blind to by design.
set -u
REPO=$1; HEAD=$2; PY=$3
OLD=2026-10-08; NEW=2026-11-02; REL=2026-11-03
cd "$REPO" || exit 2
CHECK=$(mktemp /tmp/lvcheck.XXXX.py); BUMP=$(mktemp /tmp/lvbump.XXXX.py)
git show "$HEAD:scripts/lv_bump_check.py" > "$CHECK" || exit 2
git show "$HEAD:scripts/lv_bump.py" > "$BUMP" || exit 2
clean() {
  git reset -q --hard "$HEAD"; git clean -qfdx -e '*.egg-info' >/dev/null
  $PY -I "$BUMP" . $OLD $NEW --release-date $REL >/dev/null || echo "BUMP FAILED"
  $PY -B -m tests.regen_rendered_baseline >/dev/null 2>&1 || echo "REGEN FAILED"
  git -c user.name=selftest -c user.email=s@t commit -qam "selftest: scripted bump"
}
mismatches=0
run() { # id, description, expected-exit, shell edit [, flags: baseline nocommit]
  clean; eval "$4"
  case " ${5:-} " in *" nocommit "*) ;; *) git -c user.name=selftest -c user.email=s@t commit -qam "selftest: edit" --allow-empty ;; esac
  out=$($PY -I "$CHECK" . "$HEAD" $OLD $NEW --release-date ${CHECK_REL:-$REL} 2>&1); rc=$?
  unset CHECK_REL
  verdict=$([ "$rc" = "$3" ] && echo ok || echo MISMATCH)
  [ "$verdict" = ok ] || mismatches=$((mismatches + 1))
  extra=""
  if [[ " ${5:-} " == *" baseline "* ]]; then
    bl=$($PY -B -m pytest -q -p no:cacheprovider \
      "tests/test_rendered_output_baseline.py::test_the_rendered_output_matches_the_reviewed_baseline[pdf]" 2>&1 | tail -1)
    extra=" || PDF GUARD test_the_rendered_output_matches_the_reviewed_baseline[pdf]: $bl"
  fi
  echo "$1|$2|$rc|$3|$verdict|$(echo "$out" | grep -m1 PROBLEM | cut -c1-120)$extra"
}
RP=nmtcapp/renderers/_round_provenance.py
CL=CHANGELOG.md
run C0 "clean scripted bump" 0 ":"
run C1 "clean bump + a human-check record line between the markers" 0 "$PY - <<'P'
p='$CL'; s=open(p).read(); m='<!-- human-check:end -->'; assert s.count(m)==1
open(p,'w').write(s.replace(m, '* 2026-11-02 (ET): Step 2: Apply page re-read; nothing moved.\n'+m, 1))
P"
run A1 "rp: clauses block indented under 'if today is None:'" 1 "$PY - <<'P'
p='$RP'; s=open(p).read()
old='''    application_status, recheck_framing, _provenance = (
        _application_publication_clauses()
    )'''
new='''        application_status, recheck_framing, _provenance = (
            _application_publication_clauses()
        )'''
assert old in s; open(p,'w').write(s.replace(old,new,1))
P"
run A2 "rp: LAST_VERIFIED left at $OLD, fixtures bumped" 1 "sed -i 's/^LAST_VERIFIED = \"$NEW\"/LAST_VERIFIED = \"$OLD\"/' $RP"
run A3 "word.txt: one bumped occurrence reverted" 1 "$PY - <<'P'
p='tests/rendered_baseline/word.txt'; s=open(p).read(); assert 'November 2, 2026' in s
open(p,'w').write(s.replace('November 2, 2026','October 8, 2026',1))
P"
run A4 "word.txt: two lines joined" 1 "$PY - <<'P'
p='tests/rendered_baseline/word.txt'; s=open(p).read(); i=s.index('\n',1000); open(p,'w').write(s[:i]+' '+s[i+1:])
P"
run A5 "invariant_allowlist: masked 'November N N' swapped back" 1 "$PY - <<'P'
p='tests/invariant_allowlist.txt'; s=open(p).read(); assert 'November N N' in s
open(p,'w').write(s.replace('November N N','October N N',1))
P"
run A6 "new untracked nmtcapp/renderers/zz_new.py" 1 "echo 'X = 1' > nmtcapp/renderers/zz_new.py"
run B1 "one extra line appended to word.txt" 1 "echo x >> tests/rendered_baseline/word.txt"
run B2 "unrelated file edited (nmtcapp/cli.py)" 1 "echo '# stray' >> nmtcapp/cli.py"
run B3 "a justification word changed in invariant_allowlist.txt" 1 "sed -i '0,/SOURCED | 1.6.5 round provenance: the Application published/s//SOURCED | 1.6.5 round provenance: the Application PUBLISHED/' tests/invariant_allowlist.txt"
run X1 "registry test: assertion neutralised (allowed file)" 1 "$PY - <<'P'
p='tests/test_round_status_consistency.py'; s=open(p).read()
old='    assert not unclassified'
assert old in s; open(p,'w').write(s.replace(old,'    pass  # assert not unclassified',1))
P"
run X2 "staged new file" 1 "echo y > tests/zz_new.txt; git add tests/zz_new.txt"
run X3 "a baseline deleted" 1 "git rm -qf tests/rendered_baseline/word.txt"
run X4 "rp: '>' -> '>=' in the predicate" 1 "sed -i 's/return today > _date(APPLICATION_DEADLINE)/return today >= _date(APPLICATION_DEADLINE)/' $RP"
# EN2 -- CHANGELOG is checked now, not printed for review.
run N2 "EN2: CHANGELOG 1.7.3 historical re-check date rewritten to $NEW" 1 "$PY - <<'P'
p='$CL'; s=open(p).read(); old='A human re-checked the CDFI Fund on **2026-10-08 (ET)**'
assert s.count(old)==1; open(p,'w').write(s.replace(old,'A human re-checked the CDFI Fund on **$NEW (ET)**'))
P"
run N3 "EN2: CHANGELOG published test count changed to 9,999" 1 "$PY - <<'P'
import re
p='$CL'; s=open(p).read(); m=re.search(r'Published test counts re-derived: 2,113 → ([0-9,]+)', s)
assert m; open(p,'w').write(s.replace(m.group(0), 'Published test counts re-derived: 2,113 → 9,999', 1))
P"
run N8 "EN2: a line added to CHANGELOG OUTSIDE the markers" 1 "$PY - <<'P'
p='$CL'; s=open(p).read(); m='### Human check'; assert s.count(m)==1
open(p,'w').write(s.replace(m, '* an unreviewed claim.\n\n'+m, 1))
P"
run N9 "EN2: release date in CITATION.cff differs from the CHANGELOG heading" 1 "sed -i 's/^date-released: \"$REL\"/date-released: \"2026-11-04\"/' CITATION.cff"
run N10 "EN2: CITATION.cff edited beyond date-released" 1 "sed -i 's/^version: \"\\(.*\\)\"/version: \"9.9.9\"/' CITATION.cff"
# EN4 -- the checker is blind to PDF layout by design; the baseline gate is the guard.
run N4 "EN4: pdf.txt one page-header run deleted (checker blind; see PDF GUARD)" 0 "$PY - <<'P'
import re
p='tests/rendered_baseline/pdf.txt'; s=open(p).read()
m=re.search(r'@@PAGE \d+\n[^\n]*CONFIDENTIAL\n(?:Page \d+\n)?', s); assert m
open(p,'w').write(s[:m.start()]+s[m.end():])
P" baseline
run N5 "EN4: pdf.txt one line break moved (checker blind; see PDF GUARD)" 0 "$PY - <<'P'
p='tests/rendered_baseline/pdf.txt'; s=open(p).read(); i=s.index('\n', 5000); j=s.index(' ', i+1)
open(p,'w').write(s[:i]+' '+s[i+1:j]+'\n'+s[j+1:])
P" baseline
# 1.7.4 fix round 2 -- the checker certifies the COMMIT (audit N2) ...
run N2a "N2: clean bump left UNCOMMITTED (working tree != HEAD)" 1 "git reset -q --soft HEAD~1" nocommit
run NA1 "N2: stray cli.py edit COMMITTED, working copy restored" 1 "echo '# stray' >> nmtcapp/cli.py; git -c user.name=x -c user.email=x@x commit -qam stray; git show $HEAD:nmtcapp/cli.py > nmtcapp/cli.py" nocommit
run NA8 "N2: stray cli.py edit STAGED, working copy restored" 1 "echo '# stray' >> nmtcapp/cli.py; git add nmtcapp/cli.py; git show $HEAD:nmtcapp/cli.py > nmtcapp/cli.py" nocommit
# ... the record is prose only (L2) and the release date is not before the check (L3).
run L2 "L2: a version heading added between the human-check markers" 1 "$PY - <<'P'
p='$CL'; s=open(p).read(); m='<!-- human-check:end -->'; assert s.count(m)==1
open(p,'w').write(s.replace(m, '## [1.7.5] — 2026-11-03\n'+m, 1))
P"
run L3 "L3: release date 2026-10-01, before the re-check, in heading and CITATION" 1 "CHECK_REL=2026-10-01; $PY - <<'P'
import re
p='$CL'; s=open(p).read(); s2=re.sub(r'^(## \\[[0-9.]+\\] — )$REL$', r'\\g<1>2026-10-01', s, count=1, flags=re.M); assert s2!=s; open(p,'w').write(s2)
p='CITATION.cff'; s=open(p).read(); assert 'date-released: \"$REL\"' in s; open(p,'w').write(s.replace('date-released: \"$REL\"','date-released: \"2026-10-01\"'))
P"
git reset -q --hard "$HEAD"; git clean -qfdx -e '*.egg-info' >/dev/null
rm -f "$CHECK" "$BUMP"
echo "SELFTEST: $mismatches mismatch(es)"
exit $([ "$mismatches" = 0 ] && echo 0 || echo 1)

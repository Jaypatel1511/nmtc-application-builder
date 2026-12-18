#!/bin/bash
# Release-day probe (round-close methodology v2.1, re-audit RN3; shipped in
# scripts/ at 1.7.4). Run it from OUTSIDE any checkout (it cds to a mktemp dir).
#
# usage:  release_probe.sh pypi <X.Y.Z> <sdist.tar.gz> [streamlit-spec]
#         release_probe.sh wheel <path.whl> <sdist.tar.gz> [streamlit-spec]
#
# EXITS NON-ZERO ON ANY FAIL (v2 always exited 0). The pip spec puts extras
# BEFORE the version -- "nmtc-application-builder[dev]==X.Y.Z" -- verified:
# "...==1.7.3[dev]" is rejected by pip ("Extras after version").
# streamlit-spec defaults to UNPINNED, i.e. whatever users resolve today
# (1.66.x on 2026-10-24); pass "streamlit==1.65.0" for the floor run.
set -u
MODE=$1; ARG=$2; SDIST=$3; ST=${4:-streamlit}
#: SUITE_AT: the frozen instant for the sdist suite (release day,
#: 2026-12-18 17:00:00 UTC).
SUITE_AT=${SUITE_AT:-2026-12-18 17:00:00}
W=$(mktemp -d /tmp/rcprobe.XXXX)
fail=0
#: PROBE_PYTHON: the interpreter the fresh venv is made from (default 3.12).
${PROBE_PYTHON:-python3.12} -m venv "$W/venv" || exit 2
case "$MODE" in
  pypi)
    SPEC="nmtc-application-builder[dev]==$ARG"
    for i in 1 2 3 4 5 6; do   # the index can lag the upload by minutes
      "$W/venv/bin/pip" install -q --no-cache-dir --timeout 60 --retries 5 "$SPEC" "$ST" && break
      [ "$i" = 6 ] && { echo "FAIL: could not install $SPEC"; exit 1; }
      sleep 60
    done ;;
  wheel)
    # --timeout/--retries (audit L5): a stalled socket hung pip indefinitely
    # in two runs; on release day that must be a FAIL, not a hang.
    "$W/venv/bin/pip" install -q --timeout 60 --retries 5 "nmtc-application-builder[dev] @ file://$(readlink -f "$ARG")" "$ST" \
      || { echo "FAIL: could not install $ARG"; exit 1; } ;;
  *) echo "usage"; exit 2 ;;
esac
echo "installed: $("$W/venv/bin/pip" list 2>/dev/null | grep -iE '^(nmtc-application-builder|streamlit) ' | tr -s ' ' | tr '\n' ' ')"
cd "$W"
check()   { if printf '%s' "$OUT" | grep -qF -- "$1"; then echo "  ok   [$2]"; else echo "  FAIL [$2] lacks: $1"; fail=1; fi; }
# nocheck is CASE-INSENSITIVE (1.7.4 fix round 2, audit N1): P4's head is
# upper-case "HAS PASSED AS OF", and a case-sensitive "HAS PASSED as of"
# missed a P4 head rendered on Nov 10 (mutation NM1 probed PASS).
nocheck() { if printf '%s' "$OUT" | grep -qiF -- "$1"; then echo "  FAIL [$2] has: $1"; fail=1; else echo "  ok   [$2]"; fi; }
for U in "2026-11-10 21:59:00" "2026-11-10 22:01:00" "2026-11-11 05:01:00" "2027-01-07 17:00:00" "2027-01-14 17:00:00" "2027-01-15 17:00:00"; do
  OUT=$(TZ=UTC faketime -f "$U" "$W/venv/bin/python" -I -c "import nmtcapp, nmtcapp.renderers._round_provenance as rp; print('FILE', nmtcapp.__file__); print(rp.round_provenance_note())") || { echo "FAIL: render at $U"; fail=1; }
  echo "== $U UTC"
  check "FILE $W/venv/lib/" "imports the installed wheel"
  case "$U" in
    "2026-11-10 21:59:00"|"2026-11-10 22:01:00")
      check "with applications due 5:00 p.m. ET on November 10, 2026" "open P0"
      check "THE DEADLINE DATE IS TODAY, November 10, 2026 (Eastern), AND THE TIME SHOWN IS ITS CLOSE: CY 2026 Allocation Application deadline" "due-today group"
      nocheck "HAS PASSED as of" "no closed clause"
      nocheck "APPLICATION DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED" "no P4 closed head";;
    "2026-11-11 05:01:00")
      check "THE APPLICATION DEADLINE IN TABLE 1 OF THE NOAA, 5:00 p.m. ET on November 10, 2026, HAS PASSED as of November 11, 2026 (Eastern)" "closed P0"
      check "2 of the 10 deadlines in Table 1 are still ahead after today" "count"
      check "The rows dated January 7, 2027 and January 14, 2027 are tagged for prior Allocatees because section III.A.6(a) of the NOAA, as this tool reads it" "scoped attribution (RN1)"
      check "AND IF YOU ARE A PRIOR ALLOCATEE APPLYING IN CY 2026, TABLE 1 SETS DATES OF ITS OWN" "P3 heading (RB1/EN1)"
      check "as this tool reads it, makes eligibility conditions on a CY 2026 applicant that is a prior Allocatee" "P3 reading attributed and scoped (EN1)"
      nocheck "window has closed" "no closure claim (B1)"
      nocheck "no longer accept" "no closure claim (B1)"
      nocheck "BINDS YOU" "no unattributed binding (RB1)"
      nocheck "with applications due" "no open clause";;
    "2027-01-07 17:00:00")
      check "1 of the 10 deadlines in Table 1 is still ahead after today" "count"
      check "THE DEADLINE DATE IS TODAY, January 7, 2027 (Eastern)" "due-today group";;
    "2027-01-14 17:00:00")
      check "NO CY 2026 DEADLINE IN TABLE 1 OF THE NOAA FALLS AFTER THE EASTERN DATE THIS DOCUMENT WAS GENERATED, January 14, 2027." "none-after lead"
      check "THE DEADLINE DATE IS TODAY, January 14, 2027 (Eastern), AND THE TIME SHOWN IS ITS CLOSE: Report QEIs" "due-today group"
      nocheck "HAS PASSED AS OF THE EASTERN DATE" "no every-passed lead";;
    "2027-01-15 17:00:00")
      check "EVERY CY 2026 DEADLINE IN TABLE 1 OF THE NOAA HAS PASSED AS OF THE EASTERN DATE THIS DOCUMENT WAS GENERATED, January 15, 2027" "every-passed lead";;
  esac
  TODAY=$(TZ=UTC faketime -f "$U" "$W/venv/bin/python" -I -c "import nmtcapp.renderers._round_provenance as rp; print(rp._us_date(rp._eastern_today().isoformat()))")
  STRAY=$(printf '%s' "$OUT" | sed -e "s/January 7, 2027//g; s/January 14, 2027//g; s/$TODAY//g" | grep -c "2027")
  if [ "$STRAY" = 0 ]; then echo "  ok   [every 2027 is a row date or the generation date]"; else echo "  FAIL [stray 2027 on $STRAY line(s)]"; fail=1; fi
done
# sdist suite, the release.yml way: copy ONLY tests/ streamlit_app/ README.md
# pyproject.toml CHANGELOG.md CITATION.cff into a directory with NO nmtcapp/,
# --import-mode=importlib. A failed copy is a FAIL, never a silent skip.
mkdir -p "$W/sd" && tar -xzf "$SDIST" -C "$W/sd" && SD=$(ls -d "$W"/sd/*/)
mkdir "$W/run" && cp -r "$SD/tests" "$SD/streamlit_app" "$SD/README.md" "$SD/pyproject.toml" "$SD/CHANGELOG.md" "$SD/CITATION.cff" "$W/run/" || { echo "  FAIL [could not copy the sdist files into the run dir]"; fail=1; }
[ -e "$W/run/nmtcapp" ] && { echo "  FAIL [nmtcapp/ present in run dir]"; fail=1; }
cd "$W/run"
ORIGIN=$("$W/venv/bin/python" -c "import nmtcapp; print(nmtcapp.__file__)")
case "$ORIGIN" in "$W"/venv/lib/*) echo "  ok   [sdist run imports $ORIGIN]";; *) echo "  FAIL [sdist run imports $ORIGIN]"; fail=1;; esac
CLOCK="tests/test_examples_execute.py tests/test_q25_modelled_surfaces.py tests/test_release_floor.py tests/test_streamlit_chart_smoke.py tests/test_streamlit_page_drive.py tests/test_streamlit_page_provenance.py tests/test_streamlit_surface_enumeration.py tests/test_version_labels.py tests/test_winner_pattern_claims.py tests/test_closed_state_surfaces.py tests/test_recommendation_surface_disclosures.py"
IGN=""; for m in $CLOCK; do IGN="$IGN --ignore=$m"; done
TZ=UTC FAKETIME_DONT_FAKE_MONOTONIC=1 faketime -f "$SUITE_AT" "$W/venv/bin/python" -m pytest tests -m "not wheel" -q -p no:cacheprovider --import-mode=importlib -rf $IGN > "$W/sdist_p1.log" 2>&1 || fail=1
echo "  sdist pass 1 (frozen $SUITE_AT UTC): $(tail -1 "$W/sdist_p1.log")"; grep "^FAILED" "$W/sdist_p1.log" | sed 's/ - .*//; s/^/    /'
TZ=UTC timeout 1500 faketime -f "@$SUITE_AT" "$W/venv/bin/python" -m pytest -m "not wheel" -q -p no:cacheprovider --import-mode=importlib -rf $CLOCK > "$W/sdist_p2.log" 2>&1 || fail=1
echo "  sdist pass 2 (advancing from $SUITE_AT UTC): $(tail -1 "$W/sdist_p2.log")"; grep "^FAILED" "$W/sdist_p2.log" | sed 's/ - .*//; s/^/    /'
echo "PROBE RESULT: $([ $fail = 0 ] && echo PASS || echo FAIL)  ($ST; workdir $W)"
exit $fail

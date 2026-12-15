"""release.yml's FLOOR is a hand-typed count inside a gate. This re-derives it.

WHY

The sdist job asserts that the tarball's suite actually EXECUTED tests, rather
than shipping every module and deselecting the lot. The threshold is a shell
variable:

    FLOOR=520

and it has been stale FIVE times in one release cycle: ``FLOOR=125``; ``440``
carried forward from 1.2.0 after the suite grew; ``133`` hand-typed in three
separate places; ``470`` derived from ``954 / -11 / 943``; and ``500``, which
1.3.0 re-derived to 520. Every one of them was WRONG IN THE SAFE DIRECTION,
which is the problem: a floor that is too low never fails, so nothing ever
tells you it is stale. It sits in the file looking like evidence.

FIX-2 makes it six, and the sixth is a new shape: **520 was right and the
measurement recorded for it was not.** The comment beside it read "1,068
collected, 11 skipped, 1,057 executed" -- a run taken from inside the unpacked
tarball, which release.yml's own comment forbids, and which un-skips nine
checks by putting the tarball's source tree on sys.path. The job's real
invocation skipped eighteen there, and twenty here. A digit that is
stale gets remeasured; a
derivation that is merely plausible gets copied forward, so this is the worse
half of the pattern rather than a footnote to it. FLOOR was 530 there, derived
from 1,096 collected and 20 skipped, identically on 3.9.25 and 3.12.13.

1.3.1 MAKES IT SEVEN, AND THIS TEST IS WHAT FOUND IT. The round added 47 tests
and went red on ``FLOOR=530`` before anything in release.yml was touched --
the first stale floor in this file's history caught by a check rather than by
somebody re-reading the comment beside it. FLOOR became 560, derived from
1,143 collected and 23 skipped, identically on 3.9.25 and 3.12.13.

1.3.1's FIX ROUND RE-DERIVED IT AND IT DID NOT MOVE. That round added six
tests (three gates for R1, one for R5, and two for the widened test-count
gate), taking the sdist collection to 1,150 under ``-m "not wheel"`` with 25
skipped -- 1,125 executed, half of which is 562, rounded down to 560. Measured
identically on 3.9.25 and 3.12.13: both 1,125 passed / 25 skipped / 1
deselected. The two new skips are this round's own and are the same
environment class as the other twenty-three: test_docs_refusal_claims' call-site
sweep reads nmtcapp/, and test_test_count_claims' CONTRIBUTING.md site is a
surface the job ships but does not copy out of the tarball.

(The "3.9.12" written here before was a typo for 3.9.25 -- no 3.9.12 was ever
run. A hand-typed coordinate in the paragraph recording a re-derivation, which
is the class R3 of that round is about.)

WHICH OF THE GATES IN THIS FILE ACTUALLY ENFORCES FRESHNESS (A3a). Two
things here are easy to confuse, and 250 lines of comment above and below
never distinguish them:

  FLOOR ITSELF IS A CATASTROPHE DETECTOR, NOT A FRESHNESS GATE. It compares the
  executed total against a floor with enormous slack -- 1,193 executed against
  FLOOR=590 is 50.5% headroom. It cannot notice a suite that stopped growing,
  a module that quietly stopped being collected, or a floor nobody re-measured.
  It notices the tarball shipping tests and running almost none of them. That
  is worth having and it is not what keeps this number honest. The paragraphs
  above call every stale value "WRONG IN THE SAFE DIRECTION" and the reason is
  exactly this slack: a floor that is too low never fails.

  ``test_release_floor_is_derived_from_the_current_suite`` IS THE FRESHNESS
  GATE. It re-collects the suite in a subprocess and pins FLOOR inside a band
  roughly twenty-seven wide, so a floor that stopped tracking the tree fails
  even though the sdist still runs fine. IT HAS FIRED IN THREE CONSECUTIVE
  ROUNDS -- 1.3.1 went red on 530 before anything in release.yml was touched,
  and the two rounds after it moved for the same reason. Every stale floor
  caught by a check rather than by somebody re-reading a comment was caught by
  that test, not by FLOOR.

  AND ``MAX_SDIST_SKIPS`` IS THE ONE INPUT THAT CAN DISARM IT, because it only
  ever widens that band downward. Which is why it is now bounded from ABOVE as
  well as below -- see
  ``test_max_sdist_skips_is_bounded_from_ABOVE_as_well``. Set it to 400 and,
  before that gate existed, the whole suite stayed green.

MAX_SDIST_SKIPS below is the same shape one layer in, and 1.3.0 tightened it
for the same reason.

Deriving it inside the workflow does not work, and that is worth stating rather
than leaving for the next person to rediscover. The floor exists to catch a
marker change or an ``-m`` expression that deselects the suite; a threshold
computed from the same deselected run moves down with it and can never fail.
The reference count has to come from somewhere the deselection cannot reach.
That somewhere is here — a fresh collection, in CI, from the checkout.

WHAT THIS ASSERTS

The derivation rule release.yml states in its own comment: half of what the
sdist genuinely runs, rounded down to a multiple of ten. This test recomputes
both ends of that from a live collection and requires FLOOR to sit between
them. Grow the suite without re-deriving the floor and the lower bound rises
past it, and this fails — which is the whole point.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

import pytest

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKFLOW = os.path.join(_REPO_ROOT, ".github", "workflows", "release.yml")

#: The job's own marker expression. The reference collection has to use it too,
#: or the two numbers are not measuring the same suite.
MARKER_EXPR = "not wheel"

#: Deliberate sdist-only skips, as a CEILING rather than as today's count.
#:
#: It is a ceiling and not the measurement because this test runs from a
#: CHECKOUT, where none of these skip, so it cannot observe the real number.
#: Widening the band by the ceiling is the honest way to say that.
#:
#: TIGHTENED FROM 40 TO 20 IN 1.3.0 B1, then RE-DERIVED TO 24 IN FIX-2 -- and
#: the interesting part is that 20 was tightened onto a measurement that had
#: been taken the wrong way.
#:
#: 1.3.0 justified 20 as "1.8x the measurement", against a measured 11. That 11
#: came from running the suite INSIDE the unpacked tarball, which release.yml's
#: own comment forbids: doing so puts the tarball's source tree on sys.path and
#: un-skips every check that asks whether nmtcapp/ sits beside tests/. Run as
#: the job actually runs it -- from a directory holding only the tarball's
#: tests/ and streamlit_app/ -- ff49064 skips EIGHTEEN, and this tree skips
#: TWENTY. So the ratio was never 1.8x. It was 1.11x at ff49064 and 1.00x
#: here: a ceiling exactly equal to the thing it is supposed to bound.
#:
#: A RATIO WAS THE WRONG WAY TO PICK IT, which is why this note no longer
#: quotes one. The ceiling only changes anything when it crosses a rounding
#: boundary. With 1,096 collected, the lower bound is
#:
#:     ((1096 - MAX_SDIST_SKIPS) // 2) // 10 * 10
#:
#: which returns 530 for every ceiling from 17 to 36 and drops to 520 at 37.
#: Combined with the measured 20 -- a ceiling below its own measurement is not
#: a ceiling -- the live range is [20, 36]. At 37 it starts admitting a floor
#: no measurement of this tree produces, which is what 40 was doing and what
#: made it an abstention rather than a ceiling.
#:
#: RE-DERIVED TO 28 IN 1.3.1, AND 24 WAS ONE SKIP FROM BEING WRONG. The sdist
#: skipped 20 at FIX-2 and skips 23 now, so the ceiling had a single skip of
#: headroom left -- and a ceiling that is about to be crossed by its own
#: measurement stops bounding anything the moment it is.
#:
#: The arithmetic that picks it, restated for this tree. With 1,150 collected
#: the lower bound is
#:
#:     ((1150 - MAX_SDIST_SKIPS) // 2) // 10 * 10
#:
#: which returns 560 for every ceiling up to 30 and drops to 550 at 31. A
#: ceiling below its own measurement is not a ceiling, and the measurement is
#: now 25, so the live range is [25, 30]. At 31 the band starts admitting a
#: floor no measurement of this tree produces, which is what 40 was doing
#: before 1.3.0 and what made it an abstention rather than a ceiling.
#:
#: 28 SITS THREE SKIPS ABOVE THE MEASUREMENT AND TWO BELOW THE SLACK POINT,
#: and that is tighter than it has been. It was five above and sixteen below
#: when it was chosen; this round's two new environment skips took three of
#: that headroom and a larger collection took the rest. It is still a ceiling
#: -- above its own measurement, below the point the band goes slack -- but
#: the next environment skip puts it one from the edge. Re-derive it then;
#: do not widen it to buy room.
#:
#: What skips in the tarball and why -- all twenty-five are environment skips
#: and each names its own reason (the two added in 1.3.1's fix round are
#: test_docs_refusal_claims' guard-call-site sweep, which reads nmtcapp/, and
#: test_test_count_claims' CONTRIBUTING.md claim site, which the job ships but
#: does not copy out): tests needing a git checkout (5, one of them
#: new in 1.3.1: test_the_changelogs_baseline_class_table_adds_up), the
#: constant SWEEPS and the CHANGELOG derivations in test_pinned_constants that
#: read the package SOURCE where this job deliberately has none (9), the docs
#: hooks and docs scans in test_121_financial_tables and
#: test_fund_attribution_source because MANIFEST.in prunes docs/ (4), three
#: that ask about .github/workflows/, which MANIFEST.in does not ship (this
#: module's own two and test_ci_fetches_enough_history_to_answer_this_gate),
#: and two new in 1.3.1 -- test_truncated_lists' F1 sweep and its
#: ruled-exception check, which read nmtcapp/ and streamlit_app/ where this
#: job puts neither beside tests/.
#:
#: If the skip count ever approaches this, the right response is to ask why the
#: sdist stopped being able to answer its own suite's questions -- not to raise
#: the ceiling.
#: RE-DERIVED TO 45 IN THE 1.5.0 FIX ROUND, AND 40 HAD BEEN OVERTAKEN BY ITS
#: OWN MEASUREMENT -- the same sentence, for the fourth round running. The fix
#: round adds two gates that read trees the tarball does not ship
#: (test_orphaned_functions reads nmtcapp/, test_version_labels reads
#: CHANGELOG.md), and both were caught by BUILDING THE SDIST AND RUNNING IT,
#: not by reasoning: their first drafts had no environment guard at all and
#: ERRORED there while the checkout stayed green. The sdist now skips
#: FORTY-TWO. Measured, with the job's exact invocation, from a directory
#: holding only what the tarball shipped:
#:
#:     collected under -m "not wheel" 1,238
#:     skipped in the sdist             -42
#:     EXECUTED                       1,196
#:     half                             598
#:     rounded down                     590
#:
#: FLOOR therefore does not move; the CEILING does. 45 sits THREE skips above
#: its own measurement, and the band goes slack at 62, so the live range is
#: [42, 61]. The resulting FLOOR band is [590, 620] -- thirty wide, inside the
#: forty this file now enforces from above in
#: test_max_sdist_skips_is_bounded_from_ABOVE_as_well.
#:
#: RE-DERIVED TO 40 IN 1.5.0, AND 28 HAD BEEN OVERTAKEN BY ITS OWN
#: MEASUREMENT. The sdist now skips THIRTY-SIX -- a ceiling below the thing it
#: bounds is not a ceiling, which is the sentence the 1.3.1 note wrote about
#: 24 and which came true here.
#:
#: The arithmetic, restated for this tree. With 1,230 collected the lower bound
#: is
#:
#:     ((1230 - MAX_SDIST_SKIPS) // 2) // 10 * 10
#:
#: which returns 590 for every ceiling up to 50 and drops to 580 at 51. The
#: measurement is 37, so the live range is [37, 50] and 40 sits THREE skips
#: above its own measurement and ELEVEN below the slack point.
#:
#: WHY THE COUNT JUMPED 25 -> 37. Eleven are the same environment class
#: already enumerated: 1.5.0 adds SIX test modules, several of which sweep
#: nmtcapp/ or docs/, and neither tree sits beside tests/ in the job's
#: directory. (This said SEVEN until the fix round -- a hand-typed count inside
#: the file whose entire subject is stale hand-typed counts. The round adds
#: seven FILES to tests/; the seventh is ``tests/scoring_attribution.txt``, a
#: data file that skips nothing. The fix round then added three more modules --
#: test_orphaned_functions and test_version_labels -- and the 1.5.1 AUDIT round
#: adds tests/test_readiness_geographic_surfaces.py, and 1.5.2 adds
#: tests/test_grade_threshold_twins.py and
#: tests/validation/test_readiness_narrative_withdrawn.py, so the current
#: figure is ELEVEN modules since v1.4.0. The last three skip nothing new: the
#: 1.5.1 module's docs-reading tests carry the same skipif the existing docs
#: gates use and its readiness tests need no tree the tarball prunes; 1.5.2's
#: twins gate reads streamlit_app/pages/1_Pipeline_Analyzer.py, which
#: MANIFEST.in SHIPS, so its skipif does not fire in the tarball either; and
#: its withdrawal gate reads no tree at all. That is why MAX_SDIST_SKIPS did
#: not move with any of them -- re-measured on the 1.5.2 sdist at 43 skips,
#: headroom two, the same figure 1.5.1 recorded. It is stated here as a
#: derivation of the tree
#: and re-derived by
#: ``test_the_module_count_in_this_comment_matches_the_tree`` rather than
#: trusted.) THE TWELFTH IS A NEW KIND and is worth naming rather than absorbing:
#: tests/test_round_provenance.py's live cdfifund.gov check is marked
#: `network` and skips in EVERY environment, checkout included, by the hook in
#: tests/conftest.py. It is the first skip in this package that is not about
#: the environment at all -- it is opt-in by design, so CI never depends on a
#: federal website being up.
#:
#: 1.5.0 ALSO GAVE THIS CEILING A MEASUREMENT IT CAN FAIL AGAINST, which it
#: never had: tests/test_small_claims.py::test_max_sdist_skips_is_measured_against_something
#: bounds it by the number of test modules structurally capable of skipping in
#: an sdist. Until then nothing in the suite compared this number to anything,
#: and its own comment ("if the skip count ever approaches this...") described
#: a watch nobody was keeping.
#:
#: 1.5.4 AUDIT CLOSE -- RAISED 45 -> 49, BECAUSE 45 HAD BEEN OVERTAKEN BY ITS
#: OWN MEASUREMENT AGAIN. The 1.5.4 sdist skips FORTY-NINE, re-measured this
#: round with the job's exact invocation, and release.yml recorded that number
#: beside "MAX_SDIST_SKIPS = 45 ... Recorded, not raised." A ceiling four below
#: the thing it bounds is not a ceiling -- this file's own sentence, written
#: about 24 and true twice since.
#:
#: THE DIRECTION OF THE ERROR IS THE POINT, and it is the opposite of this
#: constant's recorded failure mode. Every past move (40 -> 20 -> 24 -> 28 ->
#: 40 -> 45) RAISED it to buy room for a FLOOR nobody re-measured. Too LOW does
#: the reverse: ``lower = floor_to_ten((collected - MAX_SDIST_SKIPS) // 2)``
#: rises as the ceiling falls, so an undersized ceiling makes the band TOO
#: TIGHT and can fail a FLOOR that is correct. That is a false red, not a
#: loophole.
#:
#: AND IT IS FREE TODAY, WHICH IS WHY IT IS DONE NOW RATHER THAN UNDER
#: PRESSURE. Measured on this tree (1,421 collected under -m "not wheel"), the
#: FLOOR band is [680, 710] at 45 and [680, 710] at 49 -- IDENTICAL. Nothing
#: about FLOOR's falsifiability changes; only the sentence about what the
#: ceiling bounds becomes true again. FLOOR was re-derived from a real sdist
#: run this round regardless, so no unmeasured number is being accommodated.
#: Band width is 30, inside the 40 that
#: test_max_sdist_skips_is_bounded_from_ABOVE_as_well enforces.
#: 1.5.5 AUDIT CLOSE: 49 -> 57, MEASURED. The close adds four gates that read
#: trees MANIFEST.in prunes -- examples/, docs/, scripts/ -- so each skips in
#: the tarball, and the sdist skip count went 49 -> 57. Every one is the
#: environment class already enumerated above, not a new one:
#:
#:     4  test_examples_execute       runs the three example notebooks
#:     2  test_documented_keys        the notebook column-selector gate
#:     1  test_application_round      the widened CY2025 sweep
#:     1  test_application_round      the N2 Excel scope assertion (reads
#:                                    nmtcapp/ source)
#:
#: Derived twice from real sdist builds, not extrapolated: 1,590 collected,
#: 57 skipped, 1,533 executed, and the tarball green. Band [760, 795], width
#: 35, inside the 40 the bound below permits -- so raising it has not made
#: FLOOR meaningfully harder to falsify.
#: 1.7.1: 57 -> 77, MEASURED, AND THE OLD NUMBER WAS ALREADY UNDER WATER.
#: Read off the 1.7.0 release job itself (run 35425909441, test-sdist on
#: 3.12, `gh run view --job 105851730781 --log`): "1826 passed, 69 skipped,
#: 1 deselected" -- SIXTY-NINE, while release.yml's 1.7.0 block and this
#: constant said 57. A ceiling twelve below the thing it bounds is the 1.5.4
#: sentence a third time. The twelve are test_q25_modelled_surfaces (12,
#: docs/ pruned -- the 1.7.0 block said "skips on the docs surface only",
#: which is true, and did not count them), less test_documented_keys'
#: 8 -> 10 and test_application_round's 1 -> 2 and test_examples_execute's
#: 4, all of which the 1.5.5 close had already enumerated but the 57 never
#: absorbed. 1.7.1 adds exactly eight: tests/test_release_docs_deploy.py,
#: which reads .github/workflows/, which MANIFEST.in does not ship. Measured
#: on this tree from a real sdist build, the job's exact invocation, on
#: 3.14.6: 1,938 collected, 77 skipped, 1,861 executed -- the same 69 as the
#: 1.7.0 job module for module, plus the eight. Band [930, 969], width 39,
#: inside the 40 the bound below permits.
#:
#: 1.7.1 R9-R11: 77 -> 79, AND THE TWO ARE NAMED RATHER THAN ABSORBED. The
#: round adds two test modules and twenty tests, and NONE of them skips in the
#: sdist: both render documents from the INSTALLED package and read no tree
#: the tarball prunes, which was checked by running them there (20 passed, 0
#: skipped) rather than reasoned about. The two new skips are both in
#: tests/test_test_count_claims.py, which R10 gave a FOURTH claim site --
#: CHANGELOG.md, plus the scope proof beside it. MANIFEST.in ships
#: CHANGELOG.md and the job did not then copy it out of the tarball, exactly
#: as for CONTRIBUTING.md, so both took the checkout-marker skip that site
#: already carries (the job copies CHANGELOG.md since the 1.7.4 post-close
#: build; see the last paragraph). Re-measured on this tree from a real sdist build
#: (python -m build --sdist), installed --no-deps into a venv so `import
#: nmtcapp` resolves under site-packages, run with the job's exact invocation
#: from a directory holding only tests/, streamlit_app/, README.md and
#: pyproject.toml out of the tarball:
#:
#:     collected under -m "not wheel" 1,960   (1,961 collected, 1 deselected)
#:     skipped in the sdist             -79
#:     EXECUTED                       1,881
#:     half                             940
#:     rounded down                     940
#:
#: FLOOR MOVES 930 -> 940, and it is the measurement that moved it. Band
#: [940, 980], width 40 -- ON the bound below, not inside it, which is worth
#: a sentence rather than a shrug: the band's width is
#: MAX_SDIST_SKIPS//2 plus up to nine of rounding slack, so at 79 it sits
#: between 39 and 48 and this tree happens to land on 40. The next round that
#: adds two tests will breach it. The answer then is to re-measure the
#: ceiling, not to widen max_band_width (max_ceiling_share since 1.7.2), which is the 40 -> 20 -> 24 -> 28 ->
#: 40 history that bound exists to stop.
#:
#: 1.7.2 (F1-F4): RE-MEASURED AT 79, UNCHANGED, AND THE BAND WIDTH IS THE
#: PROBLEM THE PARAGRAPH ABOVE PREDICTED. The round adds three test modules
#: and 39 tests; NONE skips in the sdist -- the enumeration reads
#: streamlit_app/, which the job copies out; the two rendered-page modules
#: drive the copied-out pages through AppTest against the installed package;
#: the winner-pattern gate scans docs/ only in a checkout (the mkdocs.yml
#: marker test_fund_attribution_source uses) and asserts, rather than skips,
#: what it can reach. Measured from a real sdist build of this tree, the
#: job's exact invocation on 3.12, `import nmtcapp` resolving under
#: site-packages at 1.7.2, from a directory holding only tests/,
#: streamlit_app/, README.md and pyproject.toml out of the tarball:
#:
#:     collected under -m "not wheel" 1,999   (2,000 collected, 1 deselected)
#:     skipped in the sdist             -79
#:     EXECUTED                       1,920
#:     half                             960
#:     rounded down                     960
#:
#: Band [960, 999], width 39. BUT THE WIDTH IS NOT A PROPERTY OF THE SUITE;
#: it is 39 + ((collected - 79) // 2) % 10 + (0 if collected is odd else 1)
#: at this ceiling, so test_max_sdist_skips_is_bounded_from_ABOVE_as_well was
#: green at only three collected counts in every twenty -- 1,999, 2,000 and
#: 2,001 -- and re-measuring could not help: the ceiling is its measurement.
#: The same release's nmtc-calc contract test took the suite to 2,007 and
#: reddened it. RESOLVED IN 1.7.2 BY CORRECTING WHAT THAT GATE MEASURES (see
#: its body): it asserts MAX_SDIST_SKIPS <= 2 * max_ceiling_share (80) --
#: independent of the collected count, red at 81 and 400 -- and leaves the
#: band's total width (up to 49) to the rule release.yml states. At 79 the
#: ceiling has ONE skip of headroom. Re-measured after the nmtc-calc fix:
#: 2,007 collected under -m "not wheel", 79 skipped, 1,928 executed, FLOOR
#: unchanged at 960. Re-measured again after fix round 1 (36 more tests):
#: 2,043 collected, 79 skipped, 1,964 executed, half 982, FLOOR 980, band
#: [980, 1021]. Re-measured after fix round 2 (44 more tests): 2,087
#: collected, 79 skipped, 2,008 executed, half 1,004, FLOOR 1000, band
#: [1000, 1043]. Re-measured after fix round 3 (24 more): 2,111 collected,
#: 79 skipped, 2,032 executed, half 1,016, FLOOR 1010, band [1010, 1055].
#:
#: 79 -> 80 AT 1.7.4, RAISED BY THE MEASUREMENT AND THE NEW SKIP NAMED. A real
#: sdist of the 1.7.4 build (`python -m build --sdist` off a clean export,
#: installed with [dev] into a fresh 3.12 venv, ONLY tests/, streamlit_app/,
#: README.md and pyproject.toml copied out, `--import-mode=importlib`):
#: 2,160 collected under -m "not wheel", 80 skipped, 2,080 executed. The one
#: new skip is tests/test_closed_state_surfaces.test_notebook_03_prints_the_
#: closed_state -- MANIFEST.in prunes examples/, the same environment class
#: as test_examples_execute's four. 80 is EXACTLY 2 * max_ceiling_share.
#: This paragraph went on to say "ZERO headroom: the next sdist-only skip
#: reddens the ceiling gate". That was false, and the next skip showed it:
#: the ceiling gate bounds this CONSTANT, not the tarball's skip count, so a
#: new skip leaves it green and only raising the constant reddens it.
#:
#: 80 -> 73 AT THE 1.7.4 POST-CLOSE BUILD, LOWERED BY THE MEASUREMENT. The
#: post-close build adds tests/test_citation_matches_changelog.py, which
#: reads CHANGELOG.md and CITATION.cff. With the job copying neither out of
#: the tarball it skipped there, and the job measured 81 against this 80 --
#: a ceiling below its own measurement, while every gate stayed green (the
#: post-close build audit, B2). Raising the constant to 81 needs a wider
#: max_ceiling_share, which is the 40 -> 20 -> 24 -> 28 -> 40 history that
#: bound exists to stop. So the job now copies CHANGELOG.md and CITATION.cff
#: out of the tarball, beside README.md and pyproject.toml, and FAILS the
#: step if either is missing. Eight gates stop skipping and run against the
#: tarball's own files: the citation gate, three in test_small_claims, two in
#: test_test_count_claims and two in test_version_labels. Re-measured from a
#: real sdist of the post-close tree (`python -m build --sdist` off a clean
#: export, both files listed in the tarball), the job's two steps run as
#: written in release.yml on 3.12, `import nmtcapp` resolving under
#: site-packages:
#:
#:     collected under -m "not wheel" 2,163   (2,164 collected, 1 deselected)
#:     skipped in the sdist             -73
#:     EXECUTED                       2,090
#:     half                           1,045
#:     rounded down                   1,040   (FLOOR unchanged)
#:
#: 73 is 7 below 2 * max_ceiling_share. That headroom is in the constant's
#: bound only: a new sdist-only skip leaves every gate green, as the citation
#: gate's did, and the only thing that catches it is re-measuring the job.
MAX_SDIST_SKIPS = 73

_FLOOR_RE = re.compile(r"^\s*FLOOR=(\d+)\s*$", re.MULTILINE)
_COLLECTED_RE = re.compile(r"(\d+)(?:/\d+)? tests? collected")


def _floor_to_ten(n: int) -> int:
    return (n // 10) * 10


@pytest.fixture(scope="module")
def declared_floor() -> int:
    if not os.path.exists(WORKFLOW):
        pytest.skip(
            ".github/workflows/release.yml is absent (this is an unpacked "
            "sdist or an installed tree, not a checkout). MANIFEST.in does not "
            "ship the workflows, and this gate asks a question about the "
            "repository rather than about the tarball."
        )
    with open(WORKFLOW, encoding="utf-8") as fh:
        text = fh.read()
    matches = _FLOOR_RE.findall(text)
    assert len(matches) == 1, (
        f"expected exactly one 'FLOOR=<n>' assignment in release.yml, found "
        f"{len(matches)}: {matches}. Two assignments is the hazard "
        "benchmark_thresholds.DEEP_DISTRESS_MIN_PCT already demonstrated — the "
        "second silently wins and the pin stays green over the first."
    )
    return int(matches[0])


@pytest.fixture(scope="module")
def collected_count() -> int:
    """A fresh collection of the same suite the sdist job runs.

    A subprocess rather than this session's own item list: this session may
    itself be a filtered run (``pytest tests/test_release_floor.py``), and
    deriving the reference from a filtered run is the same class of error the
    floor exists to catch.
    """
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests", "--collect-only", "-q",
         "-p", "no:randomly", "-p", "no:cacheprovider",
         "-m", MARKER_EXPR, "--strict-markers"],
        cwd=_REPO_ROOT, capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        "the reference collection failed, so this gate cannot answer its "
        f"question:\n{proc.stdout[-3000:]}\n{proc.stderr[-2000:]}"
    )
    matches = _COLLECTED_RE.findall(proc.stdout)
    assert matches, (
        "could not read a collected count out of pytest's own summary line; "
        f"the tail of its output was:\n{proc.stdout[-1500:]}"
    )
    count = int(matches[-1])
    assert count > 500, (
        f"the reference collection found only {count} tests — it is not "
        "collecting the whole suite, and every bound below would be wrong"
    )
    return count


def test_release_floor_is_derived_from_the_current_suite(
    declared_floor, collected_count
):
    """FLOOR must still be half of what the sdist runs, rounded down to ten.

    Upper bound: the sdist can never execute more than it collects, so half the
    collected count is the largest defensible floor.

    Lower bound: the sdist executes ``collected - skips``; with the skip count
    bounded above, half of that rounded down to ten is the smallest floor the
    stated rule can produce. A floor beneath it is stale, not conservative.
    """
    upper = collected_count // 2
    lower = _floor_to_ten((collected_count - MAX_SDIST_SKIPS) // 2)
    assert lower <= declared_floor <= upper, (
        f"release.yml carries FLOOR={declared_floor}, but the suite now "
        f"collects {collected_count} tests under -m {MARKER_EXPR!r}.\n\n"
        f"The rule release.yml states is half of what the sdist genuinely "
        f"runs, rounded down to a multiple of ten. That puts the floor between "
        f"{lower} and {upper} today.\n\n"
        "Re-derive it: build the sdist, run the job's exact invocation from a "
        "directory containing only what the tarball shipped, and take "
        "(total - skipped) // 2 rounded down to ten. Do not nudge this test's "
        "band to accommodate a number nobody re-measured — that is how FLOOR "
        "got to 440, then 470, while the suite grew underneath it."
    )


def test_max_sdist_skips_is_bounded_from_ABOVE_as_well(collected_count):
    """The ceiling must also be too SMALL to make FLOOR unfalsifiable (A3b).

    THE DEFECT. The assertion above is ONE-DIRECTIONAL. It fires when the
    ceiling is too low and never when it is too high -- and too high is the
    entire recorded failure mode of this constant: 40 -> 20 -> 24 -> 28 -> 40,
    where every widening bought room for a FLOOR nobody re-measured. A hostile
    pass set MAX_SDIST_SKIPS to **400** and the whole suite stayed green.

    It also compared the wrong units: MODULES on the left, a ceiling denominated
    in TESTS on the right. Nine against forty looks like comfortable headroom
    and is not a comparison at all.

    WHAT ACTUALLY CONSTRAINS IT, and it is not a taste question. This constant
    has exactly one consumer:
    ``test_release_floor_is_derived_from_the_current_suite`` builds the band

        lower = floor_to_ten((collected - MAX_SDIST_SKIPS) // 2)
        upper = collected // 2

    and asserts FLOOR sits inside it. MAX_SDIST_SKIPS ONLY EVER WIDENS THAT
    BAND DOWNWARD. So raising it cannot make any test stricter and can only
    make FLOOR harder to falsify: at 40 with 1,234 collected the band is
    [590, 617], twenty-seven wide; at 400 it is [410, 617], two hundred and
    seven wide, and every stale floor of the last five releases fits inside it.

    So the upper bound is on the CEILING's contribution to the band:
    ``MAX_SDIST_SKIPS <= 2 * max_ceiling_share`` (80). It is not a bound on
    the band's total width, which can reach 49 -- see the note in the body.
    """
    lower = _floor_to_ten((collected_count - MAX_SDIST_SKIPS) // 2)
    upper = collected_count // 2

    # 1.7.2: THIS IS A BOUND ON THE CEILING, AND IT IS WRITTEN AS ONE.
    #
    # Through 1.7.1 it asserted the whole band width, upper - lower <= 40.
    # That width is the ceiling's share (MAX_SDIST_SKIPS / 2, give or take one
    # for the collected count's parity) PLUS 0-9 of floor-to-ten rounding set
    # by the collected count's last digit. At the ceiling it was calibrated
    # for (40, width 27) the rounding fit in the headroom. At the measured
    # ceiling of 79 the share alone is 39-40, so the gate was green at only 3
    # collected counts in every 20 whatever MAX_SDIST_SKIPS was -- 1,998 red,
    # 1,999-2,001 green, 2,007 red -- and re-measuring could not help, because
    # the ceiling IS its measurement. The only other ways back to green were a
    # wider maximum or adding tests until the count hit a window; both refused.
    #
    # WHAT IT NOW SAYS, PLAINLY: MAX_SDIST_SKIPS <= 2 * max_ceiling_share,
    # i.e. <= 80. The first cut of this fix bounded
    # upper - (collected - MAX_SDIST_SKIPS) // 2 instead, which is the same
    # bound up to parity -- and at 81 that verdict still flipped with the
    # collected count's parity (40 at odd counts, 41 at even). The explicit
    # form does not: 80 passes and 81 fails at every count.
    #
    # WHAT IT DOES NOT BOUND: the band's total width. The accepted band is the
    # ceiling's share plus up to 9 of rounding, so it can reach 49 wide
    # (share 40 + rounding 9). The rounding sits in the band the freshness
    # gate above uses -- that is the rule release.yml states -- and is not
    # charged to the ceiling.
    #
    # HEADROOM: MAX_SDIST_SKIPS is 73 at the 1.7.4 post-close build, 7 below
    # the 80 this allows. This bounds the CONSTANT, not the tarball: a change
    # that adds an sdist-only skip leaves this green (the round-close build's
    # "the next skip reddens this" was false, and the post-close build's new
    # gate proved it). What reddens it is raising the constant past 80, and
    # the answer then is to ask why the tarball stopped answering its own
    # questions, not to raise max_ceiling_share.
    #
    #: Half the widest skip ceiling this package accepts -- the ceiling's
    #: share of the FLOOR band. When first derived (1,234 collected, ceiling
    #: 40) that share was 20 -- upper 617 less (1,234 - 40) // 2 = 597 -- in a
    #: band 27 wide [590, 617]; 40 is stated as a number so that raising it is
    #: an edit somebody has to defend.
    max_ceiling_share = 40
    share = upper - (collected_count - MAX_SDIST_SKIPS) // 2

    assert MAX_SDIST_SKIPS <= 2 * max_ceiling_share, (
        f"MAX_SDIST_SKIPS = {MAX_SDIST_SKIPS}, above 2 * max_ceiling_share = "
        f"{2 * max_ceiling_share}. Its share of the FLOOR band [{lower}, "
        f"{upper}] is {share}.\n\n"
        "MAX_SDIST_SKIPS only ever widens this band downward, so a large value "
        "cannot make anything stricter; it can only stop "
        "test_release_floor_is_derived_from_the_current_suite from failing on "
        "a stale FLOOR. That test is what actually enforces freshness, and "
        "this ceiling is the one input that can disarm it.\n\n"
        "Re-derive the ceiling from a real sdist run -- build the tarball, run "
        "the release job's exact invocation from a directory holding only what "
        "it shipped, read the skip count off the summary -- rather than "
        "raising it until the band admits the floor you already have. That is "
        "the 40 -> 20 -> 24 -> 28 -> 40 history this bound exists to stop."
    )


#: The number of test MODULES this release adds, as claimed in the comment
#: above. Re-derived from the tree by the gate below rather than trusted.
#:
#: 31 -> 32 at 1.6.1: tests/test_one_ruling_on_prior_awards.py, the gate for
#: the one ruling Sections C and E now share on the prior-award count. IT ADDS
#: NO SKIPPING CASE, deliberately -- its "nothing to adopt" cases are a
#: FILTERED PARAMETRIZE (``DISAGREEING``) and not a ``pytest.skip``, because
#: MAX_SDIST_SKIPS has zero headroom and a skipping case would breach a
#: ceiling this repository has declined to raise four times.
#:
#: 32 -> 33 at 1.6.3: tests/test_round_status_consistency.py, which binds every
#: round-status sentence in the rendered output, in nmtcapp/ and in
#: streamlit_app/ to _round_provenance's two published-state constants. IT ADDS
#: NO SKIPPING CASE EITHER, and for the same reason -- headroom is still zero.
#: It needs no tree the tarball prunes, and it resolves its two source trees
#: DIFFERENTLY because the sdist job treats them differently:
#:
#:   tests/rendered_baseline/*.txt  shipped by `recursive-include tests *.txt`
#:   nmtcapp/                       through `nmtcapp.__file__` -- the job
#:                                  deliberately does NOT copy nmtcapp/ out of
#:                                  the tarball, so `../nmtcapp` would be absent
#:   streamlit_app/                 as `../streamlit_app` -- the job DOES copy
#:                                  it out, the same resolution
#:                                  test_cde_scoring_inputs already relies on
#:
#: so in the sdist job it scans the INSTALLED package and the copied-out
#: Streamlit tree instead of skipping. Verified against a real sdist build in
#: the 1.6.3 fix round: 1,845 collected, 57 skipped, and this module
#: contributes none of the 57.
#:
#: 33 -> 34 at 1.6.4: tests/test_noaa_table_1.py, which parses the Federal
#: Register's own typesetting of the CY 2026 NOAA's Table 1 (carried verbatim
#: in tests/noaa_2026_18883_table_1.txt, shipped by `recursive-include tests
#: *.txt`) and compares it row by row to _round_provenance.NOAA_TABLE_1, then
#: binds the rendered note to that table in both directions against a frozen
#: Eastern date. IT ADDS NO SKIPPING CASE: it needs the fixture text and the
#: installed package, both of which the sdist job has, and its fail-closed
#: control is an assertion at a frozen date rather than a skip.
#:
#: 34 -> 35 at 1.7.0 (R1 addendum 2): tests/test_q25_modelled_surfaces.py,
#: which holds the docs page and the About page to the renderer's count and
#: per-field provenance of the Question 25 area types this package models. It
#: SKIPS in the sdist job on the docs surface only (an unpacked sdist prunes
#: docs/, the same rule test_the_changelogs_review_process_sweep_matches_the_tree
#: already applies) and importorskips streamlit for the About page, which the
#: sdist job's copied-out Streamlit tree satisfies.
#:
#: 35 -> 41 at 1.7.1 (the settle-read corrections), one module per item:
#: tests/test_pipeline_column_count.py (R2), tests/test_pdf_text_integrity.py
#: (R3+R4), tests/test_no_markdown_syntax_leaks.py (R5),
#: tests/test_document_properties.py (R6+R7),
#: tests/test_headline_distress_denominator.py (R8) and
#: tests/test_release_docs_deploy.py (R1). The last SKIPS in the sdist job —
#: MANIFEST.in does not ship .github/, the same rule this module's own
#: declared_floor fixture applies. The other five need only the installed
#: package and the fixture the baseline gate already carries; the two source
#: sweeps among them walk the INSTALLED package, so they do not skip and do
#: not pass vacuously on a directory the sdist job does not have.
#:
#: 41 -> 43 in the same round's R9-R11, one module per item:
#: tests/test_key_metrics_denominator.py (R9) and
#: tests/test_partial_unverified_lower_bound.py (R11). R10 adds no module —
#: it widens tests/test_test_count_claims.py, which has existed since 1.3.1.
#: NEITHER new module skips in the sdist: both render from the installed
#: package, and the second builds the partial-unverified analysis from a
#: fixture the suite already ships. Verified by running them in the unpacked
#: tarball, 20 passed and 0 skipped, rather than inferred.
#:
#: 43 -> 46 at 1.7.2 (the 1.7.1 app settle read, F1-F4):
#: tests/test_streamlit_surface_enumeration.py (F4),
#: tests/test_winner_pattern_claims.py (F2) and
#: tests/test_streamlit_page_provenance.py (F1, F3). tests/streamlit_render.py
#: is a shared helper the last two import, not a test module, and is not
#: counted. NONE of the three skips in the sdist job -- measured there, not
#: reasoned: 79 skipped before and after, module for module.
#:
#: 46 -> 47 in the same release: tests/integrations/test_calc_contract.py,
#: the nmtc-calc contract gate (0.3.0 renamed a field the adapter read, and a
#: blanket except hid it). It does not skip in the sdist either: it needs
#: only the installed nmtc-calc and pyproject.toml, which the job copies out,
#: and its ci.yml half is conditional on a checkout rather than a skip.
#:
#: 47 -> 48 at 1.7.4: tests/test_closed_state_surfaces.py, the round close's
#: closed-state surface gate. In the sdist job it skips exactly one test
#: (notebook 03; examples/ is pruned) -- measured, see MAX_SDIST_SKIPS.
#: 48 -> 49 in the same release's fix round 1: tests/test_reportlab_python39_
#: cap.py. It skips nothing in the sdist job (pyproject.toml is copied out
#: and the metadata check reads the installed dist) -- measured.
#: 49 -> 50 at the 1.7.4 post-close build: tests/test_citation_matches_
#: changelog.py. It skips nothing in the sdist job either: the job copies
#: CHANGELOG.md and CITATION.cff out of the tarball since that build, and
#: fails the step if either is missing -- measured there, 1 passed.
CLAIMED_NEW_TEST_MODULES = 50


def test_the_module_count_in_this_comment_matches_the_tree():
    """A hand-typed count inside the file whose subject is hand-typed counts.

    THE DEFECT (1.5.0 F8a). The MAX_SDIST_SKIPS derivation above read "1.5.0
    adds seven test modules". The tree adds SIX. The seventh file the round
    adds to ``tests/`` is ``tests/scoring_attribution.txt`` -- a DATA file,
    which skips nothing and cannot contribute to a skip count, in a sentence
    whose whole job is to explain a skip count.

    That is this module's own subject turned on itself: 250 lines here exist
    because FLOOR was hand-typed and went stale five times, and the paragraph
    explaining why carried a hand-typed number that was wrong.

    So the count is derived. Modules added since the last published release
    (``v1.4.0``, the tag this series builds on), counting only ``test_*.py``
    -- and counting untracked files too, because a gate that only sees
    committed work would pass on exactly the tree a developer is about to
    commit.
    """
    # EXISTS, NOT ISDIR (1.7.4, build edit-check EN3). In a `git worktree`
    # `.git` is a FILE pointing at the main repository's git dir, so isdir()
    # made these history gates skip silently in every worktree -- the
    # round-close methodology's stand-in head measured "green" with two of
    # them off. A worktree is a checkout and can answer the question.
    if not os.path.exists(os.path.join(_REPO_ROOT, ".git")):
        pytest.skip("not a checkout (this is an unpacked sdist)")

    def _git(*args) -> str:
        proc = subprocess.run(["git", *args], cwd=_REPO_ROOT,
                              capture_output=True, text=True)
        assert proc.returncode == 0, f"git {' '.join(args)} failed: {proc.stderr}"
        return proc.stdout

    if subprocess.run(["git", "rev-parse", "-q", "--verify", "v1.4.0^{commit}"],
                      cwd=_REPO_ROOT, capture_output=True).returncode != 0:
        pytest.skip("v1.4.0 tag not present (shallow clone); nothing to derive from")

    added = set()
    for line in _git("diff", "--name-status", "v1.4.0", "--", "tests/").splitlines():
        if not line.startswith("A\t"):
            continue
        path = line.split("\t", 1)[1]
        if os.path.basename(path).startswith("test_") and path.endswith(".py"):
            added.add(path)
    for path in _git("ls-files", "--others", "--exclude-standard", "tests/").split():
        if os.path.basename(path).startswith("test_") and path.endswith(".py"):
            added.add(path)

    assert len(added) == CLAIMED_NEW_TEST_MODULES, (
        f"this file claims {CLAIMED_NEW_TEST_MODULES} new test modules since "
        f"v1.4.0; the tree has {len(added)}:\n\n"
        + "\n".join(f"  {p}" for p in sorted(added))
        + "\n\nRe-derive it. The last time this number was typed rather than "
        "derived it counted a .txt data file as a test module, inside the "
        "paragraph explaining a skip count -- in the one file in this "
        "repository whose entire subject is hand-typed counts going stale."
    )


def test_release_floor_is_a_round_number(declared_floor):
    """The stated rule ends in 'rounded down to a round number'."""
    assert declared_floor % 10 == 0, (
        f"FLOOR={declared_floor} is not a multiple of ten. release.yml's own "
        "derivation rounds down to one, and a floor that looks precise invites "
        "the reader to believe it was measured to that precision."
    )

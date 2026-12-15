# Changelog

All notable changes to `nmtc-application-builder` are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [1.7.4] — 2026-12-18

**PATCH. THE ROUND CLOSE: THE NOTE HAS A RENDERING FOR THE DAY AFTER THE CY
2026 APPLICATION DEADLINE.** No threshold, weight, band, gate, grade or score
moves; no Table 1 date, allocation figure or URL moves. Released after the
November 10, 2026 application deadline, so the closed state is the state it
ships in. `LAST_VERIFIED` moves from 2026-10-08 to 2026-12-14, and it got
there in this order: a human CDFI Fund check on 2026-12-14 (recorded under
"Human check" below); then one commit that moved `LAST_VERIFIED` from
2026-10-08 to 2026-12-14, with the closed-state fixtures regenerated and
re-keyed in it; then a fresh hostile audit before the tag. Methodology:
round-close v2 with the v2.1 delta, hostile-audited (v1 FIX FIRST → v2
re-audit FIX FIRST → v2.1 edit-check SHIP); post-close v2 with the v2.1
delta (see "Post-close" below).

### What a user sees move

* **Paragraph 0 is dated**, in both branches: "As of {date} (Eastern), this
  tool encodes …". A saved Word or PDF file, a circulated workbook and the
  docs sample now say which day they describe.
* **From the day after the Table 1 application deadline (2026-11-11 ET)**
  paragraph 0 states only the dated fact: "THE APPLICATION DEADLINE IN TABLE
  1 OF THE NOAA, 5:00 p.m. ET on November 10, 2026, HAS PASSED as of
  {date} (Eastern). This tool states no award date and no award outcome for
  the CY 2026 round." It never says the window "has closed" or that
  applications are "no longer accepted": the Fund can extend a deadline, and
  an extension leaves this sentence understated, not false. Paragraph 1
  says the CY 2026 materials "were published at {Step 2: Apply} (confirmed
  {LAST_VERIFIED})", never that they "remain" there.
* **Paragraph 3's heading is scoped**: "AND IF YOU ARE A PRIOR ALLOCATEE
  APPLYING IN CY 2026, TABLE 1 SETS DATES OF ITS OWN". It said "TABLE 1
  BINDS YOU", to every prior Allocatee. The section III.A.6(a)
  eligibility-condition reading is attributed: "as this tool reads it".
* **Paragraph 4** counts rows strictly after today ("N of the 10 deadlines
  in Table 1 are still ahead after today"); a row due today gets its own
  group ("THE DEADLINE DATE IS TODAY, {date} (Eastern), AND THE TIME SHOWN
  IS ITS CLOSE: …"); on 2027-01-14 the lead is "NO CY 2026 DEADLINE … FALLS
  AFTER …" with row 10 due that day (1.7.3's design would have said
  "EVERY … HAS PASSED"). From the deadline date on, the January rows still
  ahead or due are explained in one attributed sentence that names their
  dates; rows 3, 5 and 6 keep their tag and are not explained by it.

### Fixed — no PDF on Python 3.9 since reportlab 5.1.0

reportlab 5.1.0 (uploaded 2026-10-22) declares `Requires-Python >=3.9,<4`
but raises `ImportError: reportlab requires 3.10+` on 3.9. Measured on
2026-10-24 with the published 1.7.3 in a fresh Python 3.9.25 venv:
`pip install "nmtc-application-builder[output]==1.7.3"` installs reportlab
5.1.0; `import nmtcapp` succeeds; `Application.generate(out,
formats=["pdf"])` raises nothing, writes no file and returns `{}`, and logs
one WARNING: "PDF output skipped: reportlab is not installed. All four output
formats are available through the 'output' extra — install it with:  pip
install "nmtc-application-builder[output]"" — wrong about the cause, since
reportlab is installed, and following it changes nothing. `generate()` with
the default formats returns Markdown, Word and Excel only, with the same
warning. Constructing `PDFApplicationBuilder` directly raises `ImportError:
reportlab is required for PDF output. Install with: pip install reportlab`.
Python 3.10+ is unaffected. An explicitly requested format whose renderer
cannot import is still skipped with a warning, not raised; recorded as a
follow-up.

Every extra that lists reportlab (`pdf`, `output`, `docs`, `dev`) now carries
`reportlab>=4.0.0,<5.1; python_version < '3.10'` beside the unchanged
`reportlab>=4.0.0; python_version >= '3.10'`, so 3.9 resolves 5.0.1 and
3.10+ still resolves the newest release. This is not the deferred
renderer-bounds round: it bounds no Python on which reportlab's own support
claim is true (pyproject.toml records why).
`tests/test_reportlab_python39_cap.py` holds the cap on every reportlab
requirement in `pyproject.toml`, found by content rather than by a list of
extras, and in the built wheel's `Requires-Dist`.
`streamlit_app/requirements.txt` lists no reportlab and is unchanged.

### The Nov 10 evening seam (named and accepted)

Comparisons are day-level. At any hour of 2026-11-10 ET, including
17:00–23:59, paragraph 0 still reads "with applications due 5:00 p.m. ET on
November 10, 2026", paragraph 1 "AVAILABLE NOW" (the materials), and
paragraph 4 puts the application row in the due-today group with its close
time. No sentence that evening is false; the note does not say the deadline
has passed until the next Eastern date. An instant-aware default path for
that window is the recorded follow-up (Q4).

### Gates

`_note_problems` (tests/test_noaa_table_1): direction 5 counts rows after
today and refuses a count when none is; 7 types the phase markers and
refuses closure claims; 8 refuses binding verbs and unattributed eligibility
readings; 9 refuses an every-passed lead while a row is due and requires the
due-today group; 10 refuses award timing in any spelling; 11 requires P0's
date and refuses "remain at" (word-bounded). EN1: paragraph 3's heading is
typed, and every eligibility reading must name "a CY 2026 applicant that is
a prior Allocatee". `test_the_round_is_not_over` is redefined as
`test_the_note_states_the_round_phase_it_is_in`; the cadence is pinned at
30; `tests/test_closed_state_surfaces.py` renders the closed state through
all four formats, `summary()`, every Streamlit page, notebook 03 and the
Excel row cap. The registry corpus gains the note at three closed-state
dates (G5-reg). The history gates skip on `os.path.exists(".git")`, not
`isdir` (EN3): in a git worktree `.git` is a file.

### Fixtures, re-keyed at `LAST_VERIFIED` = 2026-10-08

Baselines regenerated with `python -B -m tests.regen_rendered_baseline`:

> **41 insertions, 39 deletions** in `tests/rendered_baseline/`, measured
> `eecf16b`..`dbe48f7`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Measured to the round-close build commit that regenerated the
> baselines, not to `HEAD`: the post-close commit regenerated them again at
> `LAST_VERIFIED` = 2026-12-14 (see "Post-close" below), and this figure
> describes the round-close regeneration only.)*

* `tests/test_round_status_consistency.py`: 41 keys added, each classified
  by hand, 13 dead keys removed; the stale typed counts in comments replaced by `--counts`.
* `tests/invariant_allowlist.txt`: 6 rows re-pointed, 6 wrap fragments
  added; the stale "as of September 17, 2026 this tool" quotation removed
  from three justifications and "states NO negative" reworded to "no
  UNDATED negative" (carried item N4), with a gate that holds both.
* `tests/attribution_allowlist.txt` row 105 and the fund-attribution row for
  `_round_provenance`'s docstring re-keyed.

### Carried items

* **Award timing.** At the 1.7.3 re-check the program page gave the CY 2026
  announcement date as "Fall 2027" while the Step 2: Apply timeline said
  "Summer 2027". Recorded here only: this package renders no award timing,
  and direction 10 refuses it in any spelling, with or without a year. The
  source comment that quoted one of the two phrasings no longer does.
* **`RECHECK_ITEMS` item 6** is kept as a dated statement about this tool's
  own looking ("as of {LAST_VERIFIED} this tool had not found a published
  CY 2026 Review Process"); a later Review Process cannot falsify it.
* **Stale comments** (carried N5): `UPCOMING_ROUND`, `LAST_VERIFIED`, the
  cadence note, `next_hard_deadline`'s fail-closed docstring and
  `streamlit_app/utils.py`'s sample-round comment reworded so none decays on
  2026-11-11.
* **Kept, recorded as open questions:** paragraph 2's "its next opportunity
  is a future round" (Q7); the local-date "Generated on" stamps beside the
  Eastern "As of" (Q8); the sample round label (Q1).

### Post-close: `LAST_VERIFIED` = 2026-12-14

The human check came first and is recorded below. Then one commit, made by
hand: `scripts/lv_bump.py` and `scripts/lv_bump_check.py` were not used, and
must not be until two closed-state defects in them, recorded for the next
`LAST_VERIFIED` move, are fixed and audited. Two earlier
builds of this commit were audited FIX FIRST; this commit is the rebuild
with both audits' blocking findings applied. It:

* moves `LAST_VERIFIED` in `renderers/_round_provenance.py` from 2026-10-08
  to 2026-12-14, and replaces the comment above it, which described the
  `lv_bump.py` procedure, with one that says how this value was set. No
  other line of that module spells the value, in either form.
* regenerates the four rendered baselines (`python -B -m
  tests.regen_rendered_baseline`). Each was checked equal to a direct render
  of the code at Eastern date 2026-12-14, in all four formats, and unequal
  at 2026-12-13 and 2026-12-15.
* re-keys the three registries against the closed-state text at 2026-12-14.
  Entries that no longer render were deleted, not date-swapped; every new
  entry was classified by hand. `tests/invariant_allowlist.txt`: 14 open-branch
  rows deleted, 2 closed-branch rows added (the Markdown and Word lines that
  carry the whole note), each justified against the NOAA and the Step 2: Apply
  page. `tests/attribution_allowlist.txt`: 1 row deleted (the open "available
  now … which the cdfi fund publishes at" clause; the closed wording names no
  authority). `tests/test_round_status_consistency.py`: 9 keys deleted and 9
  added, 3 written non-claim reasons deleted and 2 added.
* sets `CITATION.cff`'s `date-released` to this heading's date, with a new
  gate, `tests/test_citation_matches_changelog.py`, holding the two together.
* makes the release workflow's sdist job copy `CHANGELOG.md` and
  `CITATION.cff` out of the unpacked tarball, failing the step if either is
  missing, so the gates that read them run against the tarball instead of
  skipping there; `scripts/release_probe.sh` copies the same two files.
  `MAX_SDIST_SKIPS` goes from 80 to 73, the skip count measured from a
  real sdist with the job's own steps (81 without the copy).

### Human check

<!-- human-check:begin -->
Human CDFI Fund check, 2026-12-14 (US Eastern), by Jay Patel.

1. Application deadline: no extension or change to 5:00 p.m. ET on November 10, 2026 (Step 2: Apply page; CDFI Fund news).
2. NOAA 2026-18883, section III.A.6(a): the QEI issuance and QLICI thresholds are an exception to prior award recipients' eligibility to apply, and a CDE "is not eligible to receive an NMTC Allocation pursuant to this NOAA" if an Affiliate of the Applicant is a prior Allocatee and has not met them. This matches the tool's reading: the January 7 and January 14, 2027 rows concern CY 2026 applicants that are prior Allocatees.
3. Federal Register: no correction or amendment to 2026-18883 published on or after 2026-09-15. The only other NMTC documents are 2026-21455 (Oct 20) and 2026-22240 (Oct 30), both Paperwork Reduction Act notices.
4. No CY 2026 Review Process, award announcement or CY 2027 NOAA has been published. The Step 2: Apply page gives awards as "Fall 2027".
5. The Step 2: Apply page is live and offers the CY 2026 Application materials (FAQs and webinar updated October 21, 2026).
<!-- human-check:end -->

### Census and verification

* Published test counts re-derived: 2,113 → 2,164 in `README.md`,
  `CONTRIBUTING.md`, `streamlit_app/app.py` and this entry
  (`pytest tests/ --collect-only -q`). The README badge moves with them.

## [1.7.3] — 2026-10-08

**PATCH. THE `LAST_VERIFIED` CADENCE RE-CHECK, RECORDED.** No threshold,
weight, band, gate, grade or score moves; no methodology changes; no Table 1
date, allocation figure or URL moves.

### The re-check

* A human re-checked the CDFI Fund on **2026-10-08 (ET)**: the Step 2: Apply
  page still links the CY 2026 Allocation Application, and every material on it
  is dated September 15 or 17, 2026; the news feed carries nothing about the
  NMTC round newer than `news/741` (its only newer items are three September 30
  Paperwork Reduction Act comment notices, none about the NMTC round); a
  Federal Register search for "New Markets Tax Credit" published on or after
  2026-09-15 returns only NOAA 2026-18883, with no correction; the Step 3:
  Award Announcement page's newest Review Process is CY 2024-2025's (December
  23, 2025), so no CY 2026 Review Process has been published. The program page
  now gives the CY 2026 announcement date as "Fall 2027" while the Step 2:
  Apply timeline still says "Summer 2027"; this package renders no award
  timing, so no user-facing sentence depends on it. Nothing this package states
  moved, so this is a date, not content.
* `LAST_VERIFIED` 2026-09-17 → 2026-10-08. `RECHECK_AFTER` follows it by
  `RECHECK_CADENCE_DAYS` = 30. `UPCOMING_APPLICATION_RETRIEVED_DATE` stays
  2026-09-17: the re-check is not a re-retrieval.
* What a user sees move, in all four formats: paragraph 1's RECHECK_ITEMS item
  6 ("as of October 8, 2026 this tool had not found a published CY 2026 Review
  Process") and paragraph 4's provenance clause ("confirmed published on
  October 8, 2026"). Deadline status was already computed from the real Eastern
  date and does not move.

### Fixtures

* The fixtures render the note as of `LAST_VERIFIED`, so the frozen date now
  crosses 22 September and 6 October: paragraph 2 reads "has CLOSED",
  paragraph 3 "the Subsidiary CDE certification date has passed", and
  paragraph 4 "6 of the 10" with an "Already passed:" list. Baselines
  regenerated with `python -m tests.regen_rendered_baseline`, not hand-edited:

> **37 insertions, 37 deletions** in `tests/rendered_baseline/`, measured
> `cd61870`..`c85b7ab`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Pinned at 1.7.4 from `HEAD` to the commit that ended this release, the
> 1.7.3 commit; the figure is unchanged.)*

* `tests/invariant_allowlist.txt`: six masked-line fields re-pointed at the
  re-dated lines, categories kept; the seven justifications that state the
  fixture date ("rendered here as of LAST_VERIFIED = …") re-dated.
* `tests/test_round_status_consistency.py`: six registry keys re-keyed to the
  re-dated segments, five with their claims kept; the sixth, the PDF wrap
  fragment that now ends "…and published September", reclassified from `()` to
  `(('NOAA', True),)` because it now says the NOAA published (one more
  parametrized claim test); the new "Already passed:" segment classified `()`
  with a written reason.

### Census and verification

* Published test counts re-derived: 2,112 → 2,113 in `README.md`,
  `CONTRIBUTING.md`, `streamlit_app/app.py` and this entry
  (`pytest tests/ --collect-only -q`). The README badge moves with them; it is
  still hand-typed and unchecked by any gate.

## [1.7.2] — 2026-09-29

**PATCH. THE 1.7.1 APP SETTLE READ, EXECUTED: F1–F4.** No threshold,
weight, band, gate, grade or score moves; no methodology changes; no federal
claim is added. **No generated document moves** — `tests/rendered_baseline/`
is byte-identical to `0f0d4c2`, because none of the claims this release
strikes ever reached a generated document. `tests/cli_baseline/` moves by
four lines, all one completeness warning (fix round 1, P12). What moves is
the deployed Streamlit app, the README, the docs site, the example notebook,
one chart title, one CLI warning and the package's docstrings.

Two items stop a surface overclaiming the provenance of a house heuristic
(F2 — the one the settle read ranked first — and F3's disclosure half), one
restores the diagnostic that found two P0s (F1), one gives the Pipeline
Optimizer the round context every other page carries (F3), and one fixes the
instrument the next settle read will be run from (F4). **This release also
ships the two changes merged to `main` since 1.7.1 without a version** — the
`docs-deploy.yml` ref guard (PR #43) and the `test_noaa_table_1` date-set
fix (PR #42) — recorded at the end of this entry as they were written.

**And it repairs a dependency break that reached 1.7.1 on PyPI.** nmtc-calc
0.3.0, published 2026-09-28, renamed a field this package's economics adapter
read; a blanket `except Exception` turned the break into a silent fallback on
every fresh install. Measured on the published 1.7.1, **no figure moved** —
see *nmtc-calc 0.3.0* below for the diffs — and the adapter now runs its
library path on nmtc-calc 0.2.x and 0.3.x and fails loudly on anything else.

### F4 — the app's surface list is derived from the directory

`02_current_state` recorded "five prose entry points across four pages". The
app has **five pages**, and one of the five "entry points" was a line inside
`md()`'s docstring. The recorded instrument,
`grep -rn "q25_basis_note\|round_provenance_paragraphs"`, enumerates two
function names, so it could not see Home or the Pipeline Optimizer — the two
pages the settle read found defects on.

`tests/test_streamlit_surface_enumeration.py` replaces it. Pages are counted
from `streamlit_app/` (`app.py` plus every `pages/*.py`), each must be
classified in `PAGE_REGISTRY` and every entry must be a file on disk; the
`st.navigation` list must name exactly those files; every prose render site of
a known shape (`st.markdown`/`write`/`caption`/`info`/`warning`/`error`/
`success`/`title`/`header`/`subheader`/`text`/`toast`/`expander`/`code`/
`metric`/`dataframe`/`table`/`tabs`, the same on `st.sidebar` and on layout
containers including subscripted ones, every `help=` tooltip, and the `utils`
helpers that render on a page's behalf — fix round 1 added `code` onwards)
is found by AST walk with its per-page count pinned as a review trigger; and
calls to the provenance functions are counted per page from the AST. A
docstring can never be a site, asserted against the `utils.py` line the old
table counted. **Red-proved:** an added `pages/5_Mutant.py` fails the
both-directions and navigation tests; an added caption on page 3 fails its
count. `python tests/test_streamlit_surface_enumeration.py` prints the table.

After this release the round-provenance / Q25 render sites are **six**:
`app.py`, `1_Pipeline_Analyzer.py` (×2), `2_Win_Alignment_Scorer.py`,
`3_Pipeline_Optimizer.py`, `4_About_and_Methodology.py`.

### F2 — no surface claims the house winner constants were measured from past winners

The Home page's Methodology Disclosure has said since 1.2.x that the winner
patterns are *"this tool's own assumed winner patterns, which are unsourced
house constants — not measurements of past winners, and not a CDFI Fund
publication."* Two surfaces on the same app said the opposite, unqualified —
Home's "Getting started" and the Pipeline Optimizer's subtitle, on the one
page with no disclosure. **A repo-wide sweep found the same claim on
twenty-odd more surfaces**, including one the settle read did not list: the
**Win Alignment Scorer's own Methodology Notice**, *"The alignment score
measures how closely this application matches patterns observed in historical
NMTC award winners (CY2020–CY2024)"* — false twice, because the patterns were
never observed **and the score on that page does not read them**
(`intelligence/win_probability` scores the CY 2024-2025 Review Process
structure; its own `_METHODOLOGY` says so).

**The fix is R11's.** The clause moves into `renderers/_disclosure` as
`ASSUMED_WINNER_PATTERNS` / `ASSUMED_WINNER_PATTERNS_CLAUSE`, verbatim from
Home; surfaces interpolate it; the Home
disclosure becomes `utils.METHODOLOGY_DISCLOSURE`, rendered on Home and on the
Pipeline Optimizer from one string.

**What changed, by surface.** Struck and replaced:

* **App.** Home "Getting started" step 2 (now: *"score your application
  against the CY 2024-2025 Review Process structure. It is not a win
  probability"*) and step 3; Home's Win Alignment Scorer card (*"patterns in
  historical NMTC winners across five dimensions"* — the five were the
  OPTIMIZER's objectives; the card now says what page 2's own header says);
  page 2's Methodology Notice (now states what the score applies and where the
  house winner patterns do appear — the recommendations and the optimizer —
  with the clause); page 3's subtitle, plus the shared disclosure; page 4
  Known Limitations 3 (*"uses winner patterns only"*); the optimizer's
  `methodology_note`, rendered in page 3's expander and by `summary()`.
* **Package.** The sector-mix chart title at two sites (*"vs. Winner
  Patterns"* → *"vs. This Tool's Assumed Winner Patterns"* — B3's precedent,
  one function over); docstrings in `optimizer/objectives` (6),
  `optimizer/pipeline_optimizer` (2), `core/application` (2),
  `intelligence/pattern_analysis` (3), `data/historical_awards` (4, plus the
  data-quality note that still said *"inferred from these public
  disclosures"*); comments in `historical_awards`, `benchmark_thresholds`
  Section B (*"Inferred from award data"*), `schema`, `impact_aggregator`
  and `streamlit_app/utils`.
* **README** (8), **`streamlit_app/README.md`**, **docs** (`limitations`,
  `why`, `api`, `data-sources`, `methodology`, `optimization`,
  `output-formats`), and **the example notebook**'s two sections. Among them:
  the README's *"scoring your pipeline against five years of CDFI Fund award
  data"*, `api.md`'s *"per-metric tier classifications and percentile
  positions"* (the bands are explicitly not percentiles), and
  `output-formats.md`'s two workbook columns *"showing winner benchmarks"*,
  which do not exist.

Where a twin described the Win Alignment Scorer, the replacement is that
page's own description — **not** the clause, which would have swapped one
false provenance for another.

**`tests/test_winner_pattern_claims.py` — a spelling registry, not a
detector.** (1) FORBIDDEN spellings — *historical … winners*, *observed in …
winners*, *trained on … winner data*, *typical winner*, *what winners do*,
*winning applications*, *compared to past winners*, and after fix round 1
(P8/X4) *award data*, *measured from … award recipients*, *award-winning*,
*successful … applicants*, possessive *winners'*,
*past/prior/previous/recent/historical* near *winn\**, and *winners* after
*vs./against/compared*; and after fix round 2 *winner p75/median/mean*,
winners as the subject of a measurement verb (*Winners consistently exceed*,
*Award winners concentrate*), *across winners*, *winning CDEs*, awardees /
allocatees / award and allocation recipients **only in a claim context**
(a statistic of them, a comparison with them, a possessive, or
*past/recent/prior-round* on the plural), the award books or Public Data
Release as a band's calibration source, and *top-ranked / selected CDEs from
prior rounds*; and after fix round 3 a statistic word within 3 tokens of an
allocatee / awardee / recipient noun (*Prior Allocatees averaged*, *top
quartile of allocatees*, *historical allocatee data*), a selected population
with a statistic verb (*Winning pipelines average*, *awarded CDEs exceed*),
and derivations from *actual NMTC awards*, *award data* and *award books* —
over every page rendered cold and after its action, the committed
rendered and CLI baselines, the installed package, `streamlit_app/`, README
and `pyproject.toml` as whole files, and in a checkout `docs/`, `examples/`,
`scripts/`, `mkdocs.yml`, `CONTRIBUTING.md`, `CITATION.cff`. Rendered text
gets no exemption; a source line that QUOTES withdrawn wording to record it
is a listed RECORD with its reason, excusing exactly one line, never dead.
(2) AGREEMENT — a winner pattern/benchmark/figure/distribution must carry a
qualifier within 6 tokens, in the same clause (fix round 1; the first cut
accepted one anywhere in the sentence). A negation excuses a rule-1 match
only when it directly governs it — before the match or its determiner, or
before a denial head that takes it as object (*not measurements of past
winners*); fix round 1's 4-token window excused *It is no secret that past
winners averaged 80%* (fix round 2). (3) The clause's
true half is pinned. (4) The clause is verbatim on every page that is not
classified otherwise (page 1 is, with its reason), in the README and in three
docs pages, and no `.py` retypes it. **Red-proved on ten mutations**, among
them Home's step 2 and page 3's subtitle restored, page 2's 1.7.1 notice
restored, the clause softened, the clause retyped and a dead record.

`tests/fund_attribution_allowlist.txt`: the About page's Known Limitations
key is re-derived (ruling unchanged — the new sentence denies a Fund
attribution rather than adding one), and the NARRATIVE entry that accepted
`pattern_analysis`'s *"aggregates data from CDFI Fund award announcements"*
is removed, because that sentence is struck.

### F1 — every page says which release is serving

`utils.render_version_stamp()` renders *"Running nmtc-application-builder
vX.Y.Z"* under every page's title, read from `nmtcapp.__version__` at call
time through R6's own `_document_properties.generator_stamp()`. Through 1.7.1
the only thing that identified the deployed release was the Home banner's
test count. `tests/test_streamlit_page_provenance.py` asserts the stamp on
every page (parametrized from the directory), cold and after the page's
action, against the installed distribution's version, and once with the
version monkeypatched. **Red-proved:** the stamp removed from page 4; page 3's
stamp typed as a literal.

### F3 — the Pipeline Optimizer renders the round-provenance note

Page 3 renders `round_provenance_paragraphs()[0]` via `st.info(md(...))`,
above its `st.stop()`; Home does too, because its sample-CDE box names a
round. The same module asserts the note on the COLD render of every page;
an exemption needs a written reason and there are none. **Red-proved:** the
call removed (the 1.7.1 state); the call moved below `st.stop()`.

### nmtc-calc 0.3.0 — the adapter's library path had stopped running on every fresh install

**What broke.** `pyproject.toml` declared `nmtc-calc>=0.1.0`, so every fresh
install — **including `nmtc-application-builder==1.7.1` from PyPI** — resolved
nmtc-calc 0.3.0 from its release on 2026-09-28. 0.3.0 renamed
`TransactionResult.leverage_ratio` to `leverage_loan_to_equity_ratio`.
`integrations/nmtc_calc_adapter` read the old name inside a blanket `except
Exception`, so the `AttributeError` became a manual fallback with one log
line: *"nmtc-calc computation failed ('TransactionResult' object has no
attribute 'leverage_ratio'). Using manual computation fallback."*
`tests/test_cli_baseline` was red on untouched `main` for this reason alone.

**The harm, measured on the published 1.7.1** — two fresh venvs,
`nmtc-application-builder[output]==1.7.1` with nmtc-calc 0.2.1 and with 0.3.0:

* The four generated formats, extracted as text (markdown, `.docx`
  paragraphs and cells, `.xlsx` cells, PDF text): **no difference.**
* `nmtcapp analyze --demo` stdout: **no difference.** Its stderr gains the
  fallback line.
* `compute_pipeline_economics` on the 20-, 5- and 1-project samples: **every
  key identical** (20 projects: total QEI $122,500,000, NMTCs $47,775,000,
  investor equity $39,653,250, leverage loans $82,846,750, CDE fees
  $3,062,500, leverage/equity 2.089 under both). The fallback models the same
  identity; that is why nothing moved, and nothing checked it.
* Rounding, stressed: 400 random pipelines with odd-cent QEIs, library path
  (0.2.1) against the fallback: 1 differed, by **$1** in `total_qei`.
* Streamlit: the warning goes to the server log. No rendered element on any
  of the five pages carries it (279 elements scanned under 0.3.0).

**The fix.**

* The ratio is read through `leverage_to_equity()`, which accepts
  `LEVERAGE_TO_EQUITY_FIELDS` — `leverage_loan_to_equity_ratio` (≥ 0.3.0),
  `leverage_ratio` (0.2.x) — and raises, naming the installed version, when
  neither exists. Verified from both sources: `structure()` computes
  `deal.leverage_loan / deal.investor_equity` (0.2.1 `transaction.py:85`,
  0.3.0 `:127`), and 0.3.0's own note says *"(0.2.1 called it
  leverage_ratio.)"*. `qei`, `total_nmtcs` (39% of QEI; 0.3.0 derives it as
  `statute.TOTAL_CREDIT_RATE`, the seven §45D percentages summed, 0.39),
  `investor_equity` (credits × price), `leverage_loan` (QEI − equity) and
  `cde_fee` (QEI × rate) are unchanged in name and definition.
* The `NMTCDeal` keywords the adapter passes are all still fields in 0.3.0
  (it passes no `compliance_years`, which 0.3.0 dropped). The house constants
  clear 0.3.0's new contract: every rate in [0, 1), and `cde_fee_rate` 0.025
  against the negative-tranche bound 0.39 × 0.83 = 0.3237.
* The blanket handler is split. `ModuleNotFoundError` for `nmtccalc` itself
  falls back (nmtc-calc not installed); a missing submodule or name inside it
  propagates (fix round 1, X7). `ValueError` falls back — nmtc-calc's
  documented input refusal (`NegativeTrancheError` and `UnbalancedStackError`
  subclass it); a row with QEI above total project cost is refused by every
  nmtc-calc version and accepted by `PipelineProject`. `ArithmeticError`
  falls back too — a row of 5e-324 underflows equity to 0 and `structure()`
  divides by it; 1.7.1 fell back there, the first cut of 1.7.2 crashed
  (fix round 1, X6). Both fall back only from `NMTCDeal(...)` and
  `structure()` for one project; the adapter's own summing and rounding are
  outside the handler, and totals too large for a float raise
  `PipelineTotalsOverflow` from either path (fix round 2). **Everything else
  propagates.**
* Bound: **`nmtc-calc>=0.2.1,<0.4`**. The floor is the version CI now runs
  the whole suite against; 0.1.0 and 0.2.0 were probed (the library path runs
  and equals the fallback on the 20-project sample) but are not admitted,
  because nothing exercises them. The ceiling is because 0.3.0 broke this
  adapter on a minor.
* `ci.yml` gains an `nmtc-calc-floor` job: Python 3.12, `".[dev]"` plus
  `nmtc-calc==0.2.1`, the version asserted, the whole suite. The `test`
  matrix resolves the newest version the bound admits.
* `tests/integrations/test_calc_contract.py`, against whichever nmtc-calc is
  installed: inside the bound, and `ci.yml`'s floor pin equals it; every
  `result.<field>` read and `NMTCDeal` keyword, derived from the adapter by
  AST walk, exists; the fields mean what the adapter assumes; the house
  constants clear the input contract; **the library path is taken** (the
  fallback is made to raise) and equals the fallback; an API mismatch raises;
  an import failure and an input refusal each fall back with a warning.
  **Red-proved:** 1.7.1's `result.leverage_ratio` read (3 red); with the
  blanket `except` as well (3 red); the blanket `except` alone (1 red);
  `cde_fee_rate` 0.33 (4 red); the `ci.yml` floor pin at 0.2.0 (1 red).

### Fix round 1 — two fresh hostile lanes (surfaces and prose; execution and release) returned FIX FIRST

* **X1, X2 — the new Streamlit tests.** `test_the_home_and_optimizer_disclosures_are_one_string`
  failed on Python 3.9, where the resolver picks streamlit 1.50 and `st.info`
  keeps a leading emoji in its text; both forms are now accepted and nothing
  else. It also failed when selected alone (`import utils` before the helper
  that sets `sys.path`); every one of the 51 test ids in the new modules was
  then run one at a time. **Measured on a real Python 3.9.23.**
* **X3 — the ceiling gate** now says what it bounds (see *Census*).
* **X6, X7 — nmtc-calc and degenerate rows.** See *nmtc-calc 0.3.0*.
  `PipelineProject` also refuses NaN and inf by name (`nan <= 0` is False, so
  NaN passed every sign check), and `_required_int` no longer raises a bare
  `OverflowError` on `"inf"`.
* **P1 — "280–340 applications per round with a ~35% acceptance rate"**
  (README, the PyPI page; `why.md`). `NMTC_AWARD_ROUNDS` records 196–341
  applications and 29.3%–65.7% acceptance, and 1.5.0 F5 deleted the 30–35%
  forecast. The figures are dropped, not retyped.
* **P2 — the example notebook's summary** compared benchmarks "vs.
  CY2020-2024 winners" and gave Top Tier a "High probability of Phase 2
  advancement". Both corrected; Top Tier is labelled this tool's own.
* **P3 — `contributing.md`** told contributors to update the `WINNER_*`
  dicts from annual reports. It now states the house ruling: source it or
  delete it.
* **P4 — the methodology source table** credited award announcements to the
  benchmarks module, which reads only house bands; `why.md` cited annual
  reports. Corrected.
* **P5 — "CY2024 data is partially estimated … the CY2024 NOFA structure"**
  (`limitations.md` ×2, `data-sources.md`). There is no `CY2024` key; the
  `CY2024-2025` row carries the Award Book's figures.
* **P6 — Home's disclosure** now names what uses the house patterns: *"The
  optimizer's alignment score and the benchmark bands measure similarity
  to …"*, then what the Win Alignment Scorer applies. The clause is
  unchanged; Home's rendered disclosure changes by design.
* **P7 — `historical_awards.py`'s own comments** asserted measurements
  ("Winners consistently exceed this floor", "rarely awarded", "winners
  rarely exceed 35%"). Struck; `WINNER_IMPACT_BENCHMARKS` and
  `AWARD_SIZE_TIERS` get house headers; 39 `scoring_attribution.txt` reasons
  that quoted the old headers are re-derived, rulings unchanged.
* **P8, X4 — the F2 gate** is widened and its qualifier and negation must
  bind (see *F2*). Eleven evasions the lanes wrote, plus one more, are
  parametrized cases; those twelve pass the pre-fix gate and fail this one.
  That is a statement about those twelve, not about evasions in general:
  fix round 2's probes passed this gate (see *Fix round 2*).
* **P9, X5 — the enumeration and the rendered scan** now count `st.code`,
  metrics, dataframes/tables, tabs, subscripted containers and `help=`
  tooltips: **46** newly counted sites, each read — page 1 +30, page 2 +3,
  page 3 +12, page 4 +1, Home 0, none removed (the old and new enumerators
  run over the same pages: 0 sites dropped, 46 added). This entry and
  `c06ab76`'s commit message said 54; the per-page figures there were right
  and the sum was not.
* **P10, X9 — the call-time stamp test** runs on every page.
* **P11 — "with this tool's own sub-score weights"** understated the house
  content: Special Targeting (5 of Community Outcomes' 50) is a criterion in
  none of the primary documents, and **four** sub-scores use `HOUSE_`
  thresholds — product flexibility, track record alignment, special
  targeting and unrelated entities (an AST walk of
  `win_probability._score_*`). This entry and `aee8f1d`'s commit message
  said five.
  Now *"this tool's own sub-criteria, weights and thresholds"* on page 2, the
  Home card, the disclosure, README, `api.md`, `limitations.md`,
  `docs/index.md`, `methodology.md` and About; page 2 names Special
  Targeting as this tool's own criterion.
* **P12 — "a 1.2–1.5× pipeline is typical"** (the completeness check, the
  CLI) is now labelled this tool's own house band of 0.9–1.5×; the CLI
  baseline moves four lines, all this warning. `data-sources.md` said the
  NOAA supplies "scoring criteria weights for the five application
  categories (… Management Capacity, Capitalization, Prior Awards)"; the
  repo's own sources say the weights are the Review Process's two scored
  sections plus Priority Points, with Management Capacity and Capitalization
  Strategy in Phase 2. Corrected.
* **X10 — `CITATION.cff`.** 1.7.0 and 1.7.1 set `date-released` and the
  CHANGELOG heading to the build date in the build's version commit, then
  re-dated both in a separate release-day commit before the merge
  (`9fb68ae`, `5685289`). This build had dated only the CHANGELOG; both now
  read 2026-09-29, and the runbook's dating step re-dates both.

### Fix round 2 — lane X returned SHIP; lane P returned SHIP pending cheap corrections

* **Figures in this entry that did not reproduce**, each re-derived by
  running it: the four new modules' test count (see *Census*), the sub-scores
  using `HOUSE_` thresholds (four, not five: see *P11*), and the newly
  counted enumeration sites (46, not 54: see *P9, X5*). The commit messages
  that carry the old figures (`aee8f1d`, `c06ab76`) are left as written;
  this entry is the correction.
* **The F2 gate, both directions.** It flagged true sentences — *"Enter the
  CDE's past NMTC awards in the track record table"*, *"List your most
  recent award and its QEI amount"*, *"Section E lists the CDE's recent
  awards"*, *"The CDFI Fund publishes award recipients each round"* — and
  passed 19 of the 21 new claim spellings the lanes sent, including two
  that slipped through its negation window (*"It is no secret that past
  winners averaged 80%"*, *"Scores are never far from successful NMTC
  applicants"*). Bare *award(s)* is dropped from the past-winners rule;
  awardees, allocatees and recipients fire only in a claim context; a
  negation must directly govern the match; the new spellings are listed
  under *F2*. Now 0 of the 21 pass and 0 of the 4 are flagged. EVASIONS
  12 → 33 and NOT_CLAIMS 8 → 19 carry every probe listed in the fix-round-2
  instructions this build received; the lanes' own reports were not
  available to it, so that is not "every probe the lanes wrote", and fix
  round 3's audit then found fifteen phrasings this gate passed (see *Fix
  round 3*). The wider rules
  found three real claims in docstrings and an error string (*"Winner median
  distress"*, *"above winner p75"* twice, *"from the winner mean"*), now
  fixed, and 29 lines that quote withdrawn wording or deny the claim with a
  negation that does not sit on the phrase, now RECORDS with reasons; 4
  records went dead and are removed (57 in all). **It is still a spelling
  registry. A phrasing nobody has written down yet will pass it, as every
  one of this round's probes did before this round.**
* **The scoped disclosure lead-in is pinned** in the Home and page-3
  renders. Restoring *"Alignment scores measure similarity to"* in
  `utils.METHODOLOGY_DISCLOSURE` turns the new test red while the one-string
  test stays green, which was the gap.
* **Page 2's notice** now says *"Some recommendations below, and the Pipeline
  Optimizer, compare …"*: `RecommendationEngine` reads
  `WINNER_PATTERN_THRESHOLDS` only for the eligibility recommendation.
* **The adapter's fallback handler wraps nmtc-calc's calls only.** With every
  row at 1e308 the totals overflow; the log used to blame nmtc-calc
  (*"nmtc-calc refused a deal's inputs (OverflowError …)"*) and the fallback
  then raised the same `OverflowError`. Now `PipelineTotalsOverflow` names
  the adapter's arithmetic, from either path; an AST test pins the handler's
  body to `NMTCDeal` and `structure`.
* **Nits.** `historical_awards.py`'s sector and impact headers now say what
  the struck lines actually asserted (the sector source line did not claim a
  winner measurement, its header and field comments did; the impact lines
  never mentioned winners). *"Neither is a win probability"* followed three
  things: now *"None of the three"* (disclosure, README). The below-90%
  completeness warning names its cut point as this tool's own house cut
  point. `test_release_floor`'s comment on `max_ceiling_share` said "27 of a
  40 band"; the ceiling's share at 1,234 collected was 20, in a band 27
  wide. `st.html` is not used anywhere; it is now a counted prose kind, and
  the rendered scan reads its body off AppTest's element tree (AppTest has
  no `html` accessor on streamlit 1.50 or 1.64).

### Fix round 3 — both lanes returned SHIP; four small items

* **Every `except` clause in the nmtc-calc adapter is pinned.** An AST test
  asserts, per function, exactly what each clause catches:
  `{ModuleNotFoundError}` and `{_Refused}` in `compute_pipeline_economics`,
  `{ValueError, ArithmeticError}` in `_compute_via_library`, `{Exception}`
  in `_nmtc_calc_version` (a metadata lookup for an error message). The
  audit added `TypeError` to the refusal tuple and the contract module
  stayed green — 1.7.1's silent-fallback class. That mutation now fails two
  tests (the table, and a behavioural twin in which a `TypeError` from
  `structure()` must propagate); narrowing the tuple and widening the
  `_Refused` clause each fail two as well.
* **F2 gate: allocatee statistics and selected populations.** Fifteen
  phrasings the audit wrote passed the round-2 gate; all fifteen now fail
  and are must-fail cases (EVASIONS 33 → 48). Seven true sentences near the
  new rules are must-pass cases (NOT_CLAIMS 19 → 26): the NOAA's *[prior
  Allocatees]* deadline label, *a program-level goal across all
  Allocatees*, *the Fund does publish Allocatee-level deployment data*,
  *Per-Allocatee distributions ARE published*, *the selected projects must
  span*, a denial, and *the prior Allocatee's track record*. The
  Review Process's *16.90% of awardees* is a RECORD again (58). Known
  limits, in the gate's docstring: the allocatee window is 3 tokens (*Allocatees
  across the five rounds from 2019 to 2023 averaged 80%* passes — checked);
  *data / distribution / population* count only after a past or CY
  qualifier; a negation in the gap breaks the link. No probe had to be left
  out.
* **The sector-mix tiers are this package's own.** `visualizations.md` said
  the bars are *"color-coded by CDFI Fund priority tier"* and listed medium
  as small business and mixed use; the tiers are `schema.TARGET_SECTORS`,
  and medium also holds community facility and clean energy. Relabelled
  house, membership corrected. The sweep found four more Fund attributions
  of the same tiers, all corrected: `pipeline-analysis.md` (which also said
  the high tier *"score[s] highest on the sector diversity dimension"* —
  false: that score is the normalized Shannon entropy of the shares and never
  reads a tier), `sector_analysis`'s `high_priority_pct` docstring,
  `schema.py`'s *"CDFI Fund priority areas (current NOFA guidance)"* header,
  and a `maps.py` comment calling the tiering sourced. The tiers colour the
  chart and feed `high_priority_pct`, which is displayed and scored nowhere.

### Census and verification

* Published test counts re-derived: 1,961 → 2,112 in `README.md`,
  `CONTRIBUTING.md`, `streamlit_app/app.py` and this entry
  (`pytest tests/ --collect-only -q`). Four new test modules, collected at
  each stage: 47 at the build (`4bca7a3`), 74 after fix round 1 (+27), 118
  after fix round 2 (+44), 142 after fix round 3 (+24). Fix round 1's version of this line said "83
  tests, 36 of them from fix round 1": the four modules collected 74, and
  36 was the whole suite's round-1 delta (2,008 → 2,044), not theirs.
* **The README badge read `tests-1881 passing`** — hardcoded, and stale by
  two releases; the 1.7.1 settle read's note that it agreed at 1,961 was
  wrong about the badge. It now reads `tests-2112`, **still hand-typed and
  still unchecked by any gate.**
* New test modules since v1.4.0: 43 → 47.
* `release.yml`'s `FLOOR` 940 → **1010**, from a real sdist build of the
  final tree, the job's exact invocation: 2,111 collected under
  `-m "not wheel"`, 79 skipped, 2,032 executed, half 1,016.
  `MAX_SDIST_SKIPS` re-measured at **79, unchanged** — none of the new tests
  skips there. Band [1010, 1055]. (Fix round 1 had it at 980, band
  [980, 1021], from 2,043 collected; fix round 2 at 1000, band [1000, 1043],
  from 2,087.)
* **`test_max_sdist_skips_is_bounded_from_ABOVE_as_well` now asserts
  `MAX_SDIST_SKIPS <= 2 * max_ceiling_share`, i.e. ≤ 80** (renamed from
  `max_band_width`; the value 40 is unchanged). It used to compare the whole
  band width — the ceiling's share plus 0–9 of floor-to-ten rounding set by
  the collected count's last digit — against 40, and at the measured ceiling
  of 79 the share alone is 39–40. So it was green at three collected counts
  in every twenty whatever the ceiling (1,998 red, 1,999–2,001 green, 2,007
  red), and the only ways back to green were a wider maximum or adding tests
  until the count landed in a window. Both were refused. **What it does not
  bound: the band's total width, which can now reach 49** (share 40 +
  rounding 9). **At 79 skips the ceiling has one skip of headroom.** The
  first cut of this fix bounded the share formula, under which 81 still
  flipped with the count's parity; the explicit form passes at 80 and fails
  at 81 and 400 at every count — red-proved. The freshness gate and
  release.yml's rule are unchanged. Ruled by the planning chat: kept.
* The rendered-string sweep is unchanged in shape, and 293 constants are
  swept (289 at 1.7.1: `_disclosure.ASSUMED_WINNER_PATTERNS`,
  `_disclosure.ASSUMED_WINNER_PATTERNS_CLAUSE`, `maps._SECTOR_MIX_TITLE` and
  `nmtc_calc_adapter.LEVERAGE_TO_EQUITY_FIELDS`); the three historical
  sentences follow, as that gate requires.
* The Review Process corpus count is restated to 135 / 130 (118 / 113 at
  1.7.1): seventeen added across seventeen lines, every one naming the Review
  Process to say what the Win Alignment Scorer's score applies or where its
  weights come from — README (4), `app.py` (3), `utils.py` (2),
  `_disclosure.py`, `streamlit_app/README.md`, `limitations.md`, `api.md`,
  and in fix round 1 `data-sources.md` (2), `limitations.md` and `why.md`.
  None cites it for a bar.
* The 1.7.1 entry's baseline-delta claim is pinned from `HEAD` to `ced93de`,
  the v1.7.1 merge commit, the way 1.7.0's was; re-derived at the pin,
  242/278, unchanged.

### Also released — `docs-deploy.yml` honours a real deploy only from `main` or a release tag

*Merged to `main` after 1.7.1 as PR #43, unversioned; released here. Recorded as written.*

#### Fixed — a hand-run from any branch could publish that branch's docs

**`workflow_dispatch` with `deploy: true` from any branch pushed that
branch's site to `gh-pages`.** The real deploy step was gated on the input
alone. It is now gated on the input *and* the ref: `refs/heads/main` for a
hand-run, or a `v*` tag on a `push` event for release.yml's call. The tag arm
is not optional: a called workflow sees the *caller's* `github` context, so
the release-time deploy that 1.7.1 added runs with `github.ref ==
refs/tags/vX.Y.Z`, and a bare `github.ref == 'refs/heads/main'` guard would
have skipped it on every release — green, and silently undoing 1.7.1's fix.

A requested deploy that is not honoured **fails the run at its first step**
(before any build) instead of skipping the push and going green. A dry run
(`deploy: false`) is still allowed from any ref. A dispatch pointed at a tag
is refused too, since it would overwrite the site with an old release's docs.

`tests/test_release_docs_deploy` now *evaluates* both `if:` expressions over
an (event, ref, deploy) truth table rather than matching their text, and was
seen red on three mutations: the guard removed, the tag arm removed, and the
refusal step removed. The assertions were folded into the existing gated-push
test, so no test was added or removed and the published counts and
`MAX_SDIST_SKIPS` do not move. Not run on a GitHub runner; the Actions
semantics it relies on (a called workflow inheriting the caller's
`github.ref` and `github.event_name`) are documented behaviour, not measured
here.

### Also released — the `test_noaa_table_1` date-set trap

*Merged to `main` after 1.7.1 as PR #42, unversioned; released here. Recorded as written. The same PR also pinned every workflow's `runs-on` from `ubuntu-latest` to `ubuntu-24.04` (`54e0809`) ahead of the 2026-10-19 image flip, because `actions/python-versions` ships no Python 3.9 for Ubuntu 26; that commit carried no CHANGELOG line and is recorded here.*

#### Fixed — a gate that was armed to accuse the renderer of a defect it does not have

**`tests/test_noaa_table_1` would have gone red, with a false diagnostic, on
the next routine bump of `LAST_VERIFIED`.** No shipped output changes; this is
a test-only correction to a booby trap, and the trap had a date on it.

`_note_problems` builds the set of dates the round-provenance note is allowed
to render — Table 1's ten rows, `NOAA_PUBLICATION_DATE`, `NOAA_FILED_DATE`,
`LAST_VERIFIED`, the generation date and `CITED_ROUND_TIMELINE`. Paragraph 0
also renders two dates that were **not** in that set:
`UPCOMING_APPLICATION_PUBLICATION_DATE` (the day the CDFI Fund published the
CY 2026 Allocation Application) and `UPCOMING_APPLICATION_RETRIEVED_DATE` (the
day this tool retrieved and read the PDF). Both hold `2026-09-17`, and so does
`LAST_VERIFIED` — **so the gate was green by coincidence, not by derivation.**

The coincidence was armed to end on the one edit the package's own runbook
tells a maintainer to make. `RECHECK_AFTER` is `2026-10-17`, and from
**2026-10-18 Eastern** `test_the_round_claim_has_not_expired` requires
`LAST_VERIFIED` to be bumped. The cadence re-check reads the program page; it
does **not** re-retrieve the Application, so the two application constants
correctly stay put. On that bump they stop coinciding and six tests redden
with:

> the note renders 'September 17, 2026' (2026-09-17), which is not a Table 1
> date, not one of the note's own as-of dates and not the cited round's
> timeline. **A typed date.**

That message is false. Both dates reach the prose through `_us_date` from
their own constants (`_application_publication_clauses`), and both values are
pinned with their sources in `tests/pinned_constants.txt`. The message would
have sent whoever was clearing the expiry hunting for a hardcoded literal in
the renderer that does not exist — during the one task the expiry gate exists
to make routine.

**What changed.** The two constants are named members of `allowed_iso`, beside
the NOAA dates (issuer events) and `LAST_VERIFIED` (this tool's own looking),
which is the category they belong to — they are provenance, not deadlines, and
they are not Table 1 rows. The diagnostic now names the provenance category,
and the module docstring's description of direction 1 matches the set again.

**The gate did not go vacuous.** `allowed_iso` remains a closed enumeration of
module constants, so a date in the prose that no constant backs still reddens:
the hostile audit's mutation MI, `" Also due 31 Aug 2026."`, was re-injected
and seen red. What this set has never been is a check on a constant's *value*
— a constant that is both rendered and named here moves both sides at once.
That was already true of `LAST_VERIFIED` and the two NOAA dates before this
change, and was verified by mutating `NOAA_FILED_DATE` against the *pre-fix*
file and watching `test_noaa_table_1` stay green. Those values are owned by
`tests/pinned_constants.txt` and the rendered baselines, both of which were
seen red on a mutated `UPCOMING_APPLICATION_PUBLICATION_DATE`.

**The expiry gate is untouched and still fires.** Simulated across the
boundary: green at 2026-10-16 and 2026-10-17 ET, red at 2026-10-18 and
2026-10-19 ET. After this fix a real bump to `2026-10-18` reddens only the
seven tests that are *supposed* to redden — the four rendered baselines and
three invariant-allowlist entries, regenerated in the same commit as the bump
— instead of those seven plus six false ones.

No test was added or removed: 1,960 passed / 1 skipped, 1,961 collected,
before and after.

### Found outside the scope, reported, not fixed

* ~~**nmtc-calc 0.3.0 breaks this package's economics adapter on any fresh
  install.**~~ — **FIXED ABOVE, in this same release** (*nmtc-calc 0.3.0*).
  Found while building F1–F4: `tests/test_cli_baseline` was red on untouched
  `main` (`0f0d4c2`) for this reason alone.
* ~~`docs/about/limitations.md`'s "CY2024 data is partially estimated"~~ —
  **FIXED in fix round 1 (P5).**
* ~~Home's Methodology Disclosure opening "Alignment scores measure
  similarity to this tool's own assumed winner patterns"~~ — **FIXED in fix
  round 1 (P6).**
* The XLSX upload path fills a blank numeric cell with 0 before the row is
  built, so a blank QEI cell is refused with *"qei_request must be > 0"* —
  refused, but naming the wrong cause. The CSV path says *"left blank"*.
  Not changed here.

---

## [1.7.1] — 2026-09-20

**PATCH. THE 1.7.0 SETTLE READ: NOTHING HERE MAKES THE PACKAGE SAY SOMETHING
FALSE TODAY.** No threshold, weight, band, gate, grade or score moves; no
methodology changes; no federal claim is added. Three items stop a federal
reviewer misreading a number (a workbook column count typed as 33 for a tab
with 29; PDF dollar totals, tract GEOIDs and the one URL that matters cut
inside the token; markdown asterisks printed in Word and PDF), two make the
artifacts diagnosable (the workbook carries no version; both files named
their rendering library as author), one stops the P0 that has now recurred
twice (the docs deploy was manual), and one puts a denominator beside the
first distress figure a reviewer reads. Every item was measured on the
published 1.7.0 artifacts or derived from `a29c983`, and every gate below
was seen red before it was seen green.

**R9–R11 ARE THREE MORE OF THE SAME CLASS, PORTED FROM A PARALLEL
IMPLEMENTATION OF THIS RELEASE AND EACH VERIFIED ABSENT HERE BY
MEASUREMENT.** Two are surface drift — a correction that landed on one
artifact and not its twins: the Key Metrics row stated no denominator on
Word and PDF while the workbook had stated one since 1.3.0 (R9), and the
partial-unverified Executive Summary sentence asserted a verified-only
denominator on Word and PDF, which this package's own `_disclosure` module
adjudicates as false and flattering, while markdown already said the
opposite (R11). The third widens a gate rather than a document: the
CHANGELOG was not a test-count claim site, and the parallel implementation
shipped a false count straight through that hole (R10).

> **242 insertions, 278 deletions** in `tests/rendered_baseline/`, measured
> `a29c983`..`ced93de`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.

| Class | Lines | +/− | Surface |
|---|---|---|---|
| R2: `Full 33-column` → `Full 29-column`, one sentence each | 4 | +2 / −2 | word, pdf |
| R3: cut tokens rejoined — 47 lines of `$125,450,00`/`0`, `360290067`/`02`, `Table (201`/`6–2020` become 31 whole lines | 78 | +31 / −47 | pdf |
| R3: the same tables re-wrapped under content-derived column widths (project names, `Deep Distress`, headers) | 284 | +131 / −153 | pdf |
| R4: the methodology paragraph re-flowed from the URL line onward — the URL is one line, every later break moves | 110 | +55 / −55 | pdf |
| R5: `**Award N (FYyyyy):**` → `Award N (FYyyyy):`, three lines each on markdown and word, seven on pdf | 26 | +13 / −13 | markdown, word, pdf |
| R6: the Summary Dashboard footer gains `by nmtc-application-builder v<VERSION>` | 2 | +1 / −1 | excel |
| R8: the Executive Summary sentence gains `(a share of QEI, not of QLICIs)`; markdown and word one line, pdf wraps to two | 7 | +4 / −3 | markdown, word, pdf |
| Page furniture: R8's extra line pushes one line from page 2 to 3 | 2 | +1 / −1 | pdf |
| R9: the Key Metrics label gains `(a share of QEI, not of QLICIs)` — one line on word | 2 | +1 / −1 | word |
| R9: the same label wraps to two lines inside its PDF cell | 3 | +2 / −1 | pdf |
| Page furniture: R9's extra line pushes one line from page 2 to 3 | 2 | +1 / −1 | pdf |
| R10, R11: none — R10 touches no renderer, and R11's sentence renders only on the partial-unverified path, which the packaged fixture never takes | 0 | +0 / −0 | — |
| `Item`/`Value` extraction rows — none; no table gained or lost a row | 0 | +0 / −0 | — |

**520 lines, zero unexplained.** Recaptured per commit with
`python -m tests.regen_rendered_baseline`; each commit's diff is quoted in
its message.

### R1 — the docs deploy is a release job (`.github/workflows/docs-deploy.yml`)

1.6.5's P0 and 1.7.0's P0 are one defect a release apart: federal-fact
corrections reached PyPI and not the website, because `mkdocs gh-deploy`
was a line in a runbook. The 1.6.5 cycle wrote *a deploy that is manual is a
surface that is stale* and left the remedy as a suggestion.

* One workflow, two triggers. `release.yml` gains a `docs` job that
  `needs: publish` — after, not beside: a site advertising a version PyPI
  does not yet serve is the deployment-pin failure mode in a new place —
  and calls `docs-deploy.yml` with `deploy: true`. `contents: write` is on
  that job only; the workflow keeps `contents: read`.
* `workflow_dispatch` runs the same job by hand, and its **default is a dry
  run**: install `.[docs]` on 3.12 (ci.yml's docs toolchain, verbatim),
  `mkdocs build --strict` (the sample-output hook raises below four
  formats), fetch `gh-pages`, commit the site onto it locally with
  `ghp-import -n` exactly as `gh-deploy` does, and `git push --dry-run` —
  which authenticates, negotiates the fast-forward and writes nothing.
  `deploy=true` is the real push. No `--force`, no `--no-history`: the
  branch is fetched first so the push fast-forwards and history stays one
  line of `Deployed <sha> with MkDocs version: 1.6.1` commits.
* **Proven locally, step for step, on this branch**: strict build rendered
  four formats; the fetch gave `c815aaf` (the manual 1.7.0 deploy);
  `ghp_import -n` committed `6bb5cf0` with parent `c815aaf`;
  `git push --dry-run origin gh-pages` reported `c815aaf..6bb5cf0` and
  `git ls-remote` afterwards still read `c815aaf`. **Not proven here: the
  runner's `GITHUB_TOKEN` path.** That is what the dispatch dry run exists
  for, and the runbook now says to run it before tagging:

      gh workflow run docs-deploy.yml --ref main        # dry run, touches nothing

  The workflow file must be on `main` for `workflow_dispatch` to see it, so
  the proof happens between merge and tag. If it goes red, do not tag.
* `tests/test_release_docs_deploy.py` holds the shape: `needs` is publish
  and only publish; `contents: write` on the docs job and nowhere else; the
  toolchain and pinned action SHAs equal ci.yml's; gh-pages fetched before
  either path; the real push gated on the input, the other `--dry-run`.
  Six mutations, six red (`needs` dropped; `contents: write` hoisted;
  `.[docs]` → `.[dev]`; `--strict` dropped; `--dry-run` dropped; fetch
  dropped). It skips in the sdist job, which does not ship `.github/`.
* `ci.yml`'s docs-job comment, `CONTRIBUTING.md`,
  `docs/about/contributing.md` and `scripts/release.sh` no longer describe
  a manual deploy.

### R2 — Appendix A's column count is derived (`tables/pipeline_table`)

Word and PDF sent the reader to the workbook with *"Full 33-column pipeline
detail … Pipeline Detail tab"*. The tab has **29** — `openpyxl` on the
published 1.7.0 workbook (`max_column == 29`) and `len(_PIPELINE_COLUMNS)`
on the tree agree — and the sentence pointing a federal reviewer at the
attachment miscounted the attachment. Four typed sites (the two sentences,
two docstrings); a widened sweep for *thirty-three*, split strings and
f-strings found no fifth.

* **The Excel writer builds `Pipeline Detail` from `build_pipeline_table`,
  which reindexes to `_PIPELINE_COLUMNS` and raises on disagreement** — so
  deriving the prose count from the list is a correctness fix, not a
  consistency one. `tests/test_pipeline_column_count.py` asserts it on the
  rendered file: header row 3 *is* the list, in order.
* `PIPELINE_COLUMN_COUNT = len(_PIPELINE_COLUMNS)`, guarded at import with
  `raise ImportError` (not `assert`) against 29, interpolated in both
  sentences; the docstrings name the list. PIN row on word,pdf.
* Gates: each surface states the count exactly once and it is the
  constant; `33-column` absent; no source file types a count (walking the
  installed package, so the sdist job cannot pass on a missing directory).
  Mutations: Word retyped 33 → 2 red; PDF retyped 33 → 2 red; 30th column →
  `ImportError`; pin row expecting 30 → red.

### R3 + R4 — the PDF never cuts a figure, a GEOID or a URL (`renderers/pdf_builder`)

Measured on the published PDF: six TOTAL-row figures as `$124,700,00` over
`0` — $124.7 million read as $124,700 — and the CY 2026 Application
Materials URL as `…/pro` over `grams-training/…`. On the baseline fixture
the same defect cut eight figures **and, in the landscape distress
appendix, 11-digit census tracts** (`360290067` / `02`) and the ACS year
range (`Table (201` / `6–2020`).

* **Mechanism, instrumented** (the planning chat's hypothesis was the right
  place to look and not the whole cause): `colWidths=None` made ReportLab
  split the frame equally — 432 pt less 6 pt frame padding a side, over six
  columns, is 70 pt a column and 60 pt inside the cell padding, and the
  bold `$122,500,000` is 61.2 pt; and `ParagraphStyle.splitLongWords`
  defaults to 1, which cuts any single token wider than its line at
  whatever character fits. The URL is 426.7 pt at the 11 pt body size in a
  420 pt column.
* `splitLongWords=0` on the body style and every table cell style: a token
  moves whole or not at all. `_auto_col_widths` sizes unspecified columns
  from content — each at least its widest token plus padding plus a 1 pt
  margin (an exact-fit 61.2 pt token in a 61.2 pt cell still wrapped),
  slack shared max-min fairly so short cells never wrap to buy points for
  prose that wraps regardless, font stepped down to 6 pt if even the widest
  tokens would not fit. The distress appendix sizes by content instead of
  an equal 15-way split. `_fit_urls` renders a URL that does not fit the
  column at the largest whole size at which it does (11 → 10 pt here), one
  token on one line.
* `tests/test_pdf_text_integrity.py`, on the baseline fixture **and the same
  fixture at ten times the dollars** so a width sized for today's figures
  is not evidence: no line ends in a partial digit group; every total and
  every tract appears whole; the URL is on one line; and a **modelled check
  that no cell's wrapped text is wider than its column** — the case the
  text gates cannot see, because an unsplit token that overflows lands
  inside the table where the frame gate does not look (measured: equal
  widths plus `splitLongWords=0` passed both existing gates). Mutations:
  the 1.7.0 renderer → 6 of 9 red (8 and 17 cuts); widths kept and
  splitting restored → green (the widths carry the tables); equal widths
  and splitting off → the cell-overflow check red on eight landscape cells.
* 47 `invariant_allowlist` entries — 1.6.5's hand-entered PDF wraps of the
  provenance note — stopped rendering as those fragments; each is a
  contiguous fragment of a ruled line that survives, so the N-WRAP
  narrowing covers the new wraps and the entries are removed as the gate
  instructs. Nothing was adjudicated.

### R5 — Section E emits plain text (`sections/section_e_prior_awards`)

`f"**Award {i+1} (FY{year}):** …"` — markdown bold in a content dict four
renderers read. Fixed in the section, not the renderers: the dict is the
one representation every format reads, and `sections/base.
_content_to_markdown` is where markdown emphasis belongs. Sweep: grep over
`nmtcapp/sections/` for `**`, `__x`, backticks, `](http` and line-leading
`#` found this site and `base.py:130` (inside `_content_to_markdown`,
correct); a runtime walk of every section's generated content found the
same three strings and nothing else. Gate: no section string carries
markdown syntax, no Word or PDF paragraph prints `**`, the award lines are
still present. Markdown loses the bold on the label.

### R6 + R7 — the workbook stamps its build; files name the CDE (`renderers/_document_properties`)

`1.7.0` appeared in no cell of the workbook — the read that caught both the
1.6.5 and the 1.7.0 P0 on the other three formats. The Summary Dashboard
footer now ends `Generated <date> by nmtc-application-builder vX.Y.Z`, from
`nmtcapp.__version__` at call time (125 characters on a 141-character
span). And every `.docx` carried python-docx's template — author
`python-docx`, comments *generated by python-docx*, **created and modified
`2013-12-23`** — every `.xlsx` openpyxl's creator and no title. Now, from
the CDE and the package only: author/creator the CDE's name; title the
CDE's name and the round phrase the running headers print;
comments/description the package and version; Word's created/modified the
generation time. Subject, keywords, category and manager stay empty — the
profile carries none. Gate: the stamp in exactly one cell beside the date,
moving with a monkeypatched `__version__`; both files' properties equal
the CDE's values, carry no library default, no 2013 date, and leave the
unsupplied fields empty.

### R8 — the Executive Summary's headline states its denominator

`87% of QEI committed to deep/severely distressed tracts`, bold on the first
page, and three more times before the block that says it is *a share of
QEI, not of QLICIs*. The clause now travels with the first occurrence on
markdown, Word and PDF, in the nominal and the partial-unverified branch,
as `_question_25.Q25_QEI_BASIS_CLAUSE` — read, not retyped. The three later
sites are unchanged: the scope was the first occurrence. **No
adjudication**: the clause names no authority, so the fund-attribution
gates have nothing new to rule on (25 passed before, 25 after); the two
invariant DERIVED rows follow their sentences. Gate: headline and clause in
the same sentence on all three surfaces, both branches, no retyped copy.

**Not done, carried: the headline prints 87% where Section B prints
86.7%.** The `.0%` format is shared with the Investment Thesis, the
Pipeline Overview, the Deployment Strategy line and `_disclosure.
qualified_pct`, and the invariant mask renders `86.7%` as `N.N%`, so
aligning them re-keys six more allowlist rows across nine sites.

### R9 — the Key Metrics row states what its figure is a share of

`excel_builder` has rendered **"Deep/Severe Distress Concentration (a share
of QEI, not of QLICIs — see the 'Q25 Basis Note' sheet)"** since 1.3.0 S4,
when that cell was found holding a raw float under a percent format with no
denominator in its label. Word and PDF render the same metric in the Key
Metrics table on the first page of the Executive Summary, and their label
was **"Deep/Severe Distress Concentration"** — no denominator, not even the
word QEI. **So the workbook said what the figure was a share of and the two
documents a federal reviewer reads first did not**, which is the
one-surface-fixed shape 1.6.2's Q25 note and 1.7.0's docs sample both
shipped from. A CDE copying this cell into Question 25 files a QEI figure
against a QLICI commitment.

* **The bare clause, not either pointer suffix.**
  `Q25_QEI_BASIS_SUFFIX_SHEET` names a workbook tab no flowing document
  has. `Q25_QEI_BASIS_SUFFIX` says *"see the basis note below"*, and
  `_question_25`'s own note justifies that pointer by locality — the note
  sits "a few lines under the figure" in the same Section B table — which
  is untrue twenty pages up in the Executive Summary. `Q25_QEI_BASIS_CLAUSE`
  is what R8 put in the sentence three lines above this table, so the row
  and the sentence now state the denominator identically on the same page.
  Read from the constant, not retyped.
* **The PDF label column had to learn to wrap.** A bare `str` in a
  ReportLab table cell is drawn on one line and overruns its column —
  measured at the moment the clause landed: 300.7 pt of Helvetica 10
  against 270.8 pt of cell width. Every Key Metrics label is now a
  `Paragraph` in the table-body style with `splitLongWords=0`, carrying
  R3's no-token-is-ever-cut rule onto this table.
* Gate `tests/test_key_metrics_denominator.py`, **bounded per surface**,
  because the clause legitimately renders three times in each document
  (R8's sentence, this row, Section B's basis note). Measured: with the
  Word row reverted, a whole-document assertion still sees the clause three
  times and stays green. Assertions are made against one Word cell, one
  workbook cell, or the PDF text between this row's label and the next
  metric's, and a companion test asserts the neighbours are outside that
  boundary. Mutations: Word label reverted → 2 red, PDF and Excel green;
  PDF reverted → 2 red, Word and Excel green; **Excel reverted → 1 red**,
  Word and PDF green. One invariant `LABEL` row added.

### R10 — the CHANGELOG is a test-count claim site (`tests/test_test_count_claims`)

`_CLAIM_SITES` held exactly three: `streamlit_app/app.py`, `README.md`,
`CONTRIBUTING.md`. The module's docstring has cited *this* CHANGELOG since
1.3.1 as **evidence** that hand-typed counts go stale, and never read it.

**This entry's count was correct, so R10 closes a hole rather than fixing a
falsehood — and the hole is not hypothetical.** A parallel implementation of
this same 1.7.1 published *"was 1,909"* against a v1.7.0 that collects
1,896, contradicting the three files corrected in its own branch, and
nothing caught it.

* **Scoped to the current entry, and the scope is the design.** Entries
  below state counts that were true when they shipped — 1,881 under 1.6.5,
  1,790 under 1.6.2 — so an unscoped pattern goes red on a true sentence,
  which is how a gate gets deleted instead of fixed. `_CLAIM_SITES` entries
  gain a third member, a scoper; `None` means the whole file.
* **The real set of shapes was established, not assumed.** Every 3+ digit
  run in the current entry was enumerated first. Exactly one is a claim
  about `pytest tests/ --collect-only -q`: the right-hand side of
  *"Published test counts re-derived: X → Y"*. The entry also states an
  `-m "not wheel"` collection, an executed count, a skip count, a `FLOOR`
  and two run results, all legitimately different numbers, and the pattern
  is asserted **not** to match any of them.
* Mutations, on a tree whose four claim sites agreed: a wrong count in the
  current entry → 2 red; the claim sentence reworded away → 2 red; the
  scope replaced with `None` → 1 red, reading **1,790** out of the 1.6.2
  entry. It skips in the sdist job, which does not copy `CHANGELOG.md` out
  of the tarball — see the `FLOOR` note below, where those two skips are
  the whole of the ceiling's movement.

### R11 — Word and PDF stop asserting what `_disclosure` denies

**This is the item the "found outside the scope" list below reported and
did not fix.** On the partial-unverified path Word and PDF ended the
Executive Summary's distress sentence with *"— figures reflect
location-verified projects only."* **That asserts a verified-only
denominator.** `renderers/_disclosure.unverified_banner` adjudicates the
opposite, in the banner printed four lines above it in the same document —
*"count only location-verified projects in the numerator but **all pipeline
QEI in the denominator**, so each is a **LOWER BOUND**"* — and its note
records why the arithmetic is the half that stays: a verified-only
denominator **"OVERSTATES, in the direction that flatters the applicant"**,
one verified deep-distress project out of twenty filing *"100% of QEI in
deep/severe tracts"*, and *"understating is the only safe direction to err
in a federal filing."* So one document carried the banner saying LOWER
BOUND and, a page earlier, a sentence saying the figure was computed the
flattering way. The claim was struck from the **banner** years ago — the
fund-attribution allowlist still records that banner as text that "used to
claim the figures 'reflect verified projects only'" — and survived on two
surfaces in the Executive Summary.

* **Reworded, not deleted, and not rephrased.** Deleting leaves an
  unqualified share standing beside a banner, which is how a reader
  concludes the qualifier belongs to something else; `_disclosure`'s own
  closing rule is that each figure states its own basis. The wording is
  markdown's, which has rendered it since the banner was corrected, moved
  to `_disclosure.LOWER_BOUND_CLAUSE` and read by all three surfaces —
  three hand-typed copies of one sentence in this package once agreed by
  luck. **Markdown's rendered bytes do not move.**
* **No baseline movement at all**: this renders only on the
  partial-unverified branch, which the packaged fixture never takes — so a
  gate reading a default render would not see it. `tests/
  test_partial_unverified_lower_bound.py` builds that branch with
  `_analysis_in_state(..., "partial_unverified")`.
* **Bounded where it must be, unbounded where that is stronger.** Positive
  assertions are scoped to the Executive Summary; the "no verified-only
  claim anywhere" assertion is deliberately document-wide, because absence
  over a larger region is the stronger claim. Vacuity measured: with the
  Word sentence reverted, a document-wide `"lower bound" in text` still
  returns True — the banner satisfies it from **449 characters away in the
  same section**.
* Mutations: each of the three surfaces reverted alone → 3 red each (the
  surface plus the cross-surface identity); the clause **deleted** from
  Word rather than reworded → 2 red; **the banner softened** instead of the
  sentence fixed → 3 red. The last exists because the other way to resolve
  a contradiction is to weaken the true half.

### Found outside the scope, reported, not fixed

* ~~**Word's and PDF's partial-unverified Executive Summary still end
  *"figures reflect location-verified projects only."***~~ — **FIXED IN
  R11 ABOVE, in this same release.** The report stands as written: the
  claim `renderers/_disclosure.unverified_banner` records as withdrawn
  because it is false; an unverified project is absent from the numerator
  and present in the denominator, so the share is a lower bound, which is
  what markdown says and what the banner directly above the sentence says.
  R8 touched that sentence and left the clause per the freeze; R11 carries
  markdown's wording to Word and PDF and gates all three against each
  other.
* `excel_builder._build_pipeline_sheet` retypes `CURRENCY_COLUMNS` as a
  seven-name literal beside the constant that owns it — the R2 shape one
  module over. Consistent today. Carried.
* `build_pipeline_summary_table`'s docstring says *"6-column"* of a dict it
  builds by hand. Consistent today. Carried.
* The rendered baseline's Appendix E prints `0 states` for the fixture CDE's
  three awards; the sample CDE prints `7 states`. Fixture data, not a
  renderer defect; noted because a reader of `pdf.txt` will ask.
* Everything the prompt listed as out of scope is untouched:
  `Q25_AREA_TYPES_MODELLED`, the Sector Diversity disclaimer, the
  round-provenance heading, the `$10bn`/`$5bn` fact, the eligibility repr,
  the round-opening conflation, F7, the 0.60 discontinuity, the unused
  `qualified`, methodology v3, the classifier, the QLICI denominator, `≥`.

### Census and verification

* The rendered-string sweep is unchanged in shape, and 293 constants are swept
  (restated at 1.7.2 for its four; 289 as this entry shipped; 282 at 1.7.0: `PIPELINE_COLUMN_COUNT` and the five `pdf_builder` layout
  constants; R11's `_disclosure.LOWER_BOUND_CLAUSE` is the 289th and needs no
  pin — it renders only on the partial-unverified branch, which the sweep's
  fixture does not take, and the sweep says so on every run rather than a
  written waiver saying it); the two historical sentences follow, as that gate
  requires. The Review Process corpus count is unchanged at 118 / 113.
* The 1.7.0 entry's baseline-delta claim is pinned from `HEAD` to `a29c983`,
  the way 1.6.4's was; re-derived at the pin, 74/59, unchanged.
* New test modules since v1.4.0: 35 → 43, one per item. R9 adds
  `tests/test_key_metrics_denominator.py`, R11 adds
  `tests/test_partial_unverified_lower_bound.py`; R10 adds none — it widens
  `tests/test_test_count_claims.py`, which has existed since 1.3.1.
* `release.yml`'s `FLOOR` re-derived from a real sdist build, the job's exact
  invocation. **Re-derived twice this cycle, and the second time the gate is
  what noticed** — the first derivation's own note said `FLOOR=930` goes red
  at 1,957 collected, and R9–R11 took the suite to 1,960.
  * At the settle-read items: 1,938 collected under `-m "not wheel"`, 77
    skipped, 1,861 executed, half 930, `FLOOR=930` (was 910; band [930,
    969]). **The skip ceiling was found under water**: the 1.7.0 block said
    the job "skipped exactly 57", and the 1.7.0 release job itself (run
    35425909441, test-sdist on 3.12) printed `1826 passed, 69 skipped` — the
    twelve of `test_q25_modelled_surfaces`, acknowledged and not counted.
    `MAX_SDIST_SKIPS` became 77: that 69, module for module, plus the eight
    of `test_release_docs_deploy.py`, which reads `.github/workflows/` and
    the tarball does not ship it.
  * At R9–R11: **1,960 collected** under `-m "not wheel"` (1,961 less one
    deselected), **79 skipped**, **1,881 executed**, half 940, **`FLOOR=940`;
    band [940, 980], width 40 — ON the maximum `test_release_floor` permits,
    not inside it, and it goes red at 1,962 collected.** Measured from a real
    tarball: `python -m build --sdist`, installed `--no-deps` into a venv so
    `import nmtcapp` resolves under site-packages (confirmed, reporting
    1.7.1), only `tests/`, `streamlit_app/`, `README.md` and
    `pyproject.toml` copied out of it into a directory with no `nmtcapp/`.
  * **`MAX_SDIST_SKIPS` 77 → 79, and both new skips are named rather than
    absorbed.** Neither new test module skips there — both render from the
    installed package and read no pruned tree, measured in the tarball at 20
    passed / 0 skipped. The two are R10's fourth claim site, `CHANGELOG.md`,
    and the scope proof beside it: MANIFEST.in ships `CHANGELOG.md` and the
    job does not copy it out, so both take the same checkout-marker skip
    `CONTRIBUTING.md` has taken since 1.3.1. The ceiling was raised by the
    measurement, not to buy room for a floor.
  * **The tarball ran CLEAN, re-built from the final commit: 1,881 passed,
    79 skipped, 1 deselected, zero failures** — and 1,881 // 2 is 940, so
    the executed count the job will actually see equals the derivation
    above exactly. The two red on the first sdist run were this entry's own
    derived counts (the published test count on `README.md` and
    `streamlit_app/app.py`), fixed before commit.
* Published test counts re-derived: 1,896 → 1,961 in `README.md`,
  `CONTRIBUTING.md`, `streamlit_app/app.py` **and, as of R10, this file**.
  Round-status registry: the footer key follows its line; the PDF's spelling
  of the provenance sentence with the cut URL is gone (the PDF now renders
  the sentence the other three surfaces render); one re-flowed PDF wrap and
  three source comments classified, all asserting nothing.
* Verified on Python 3.14.6 (one interpreter; the 3.9–3.12 matrix is CI's),
  from a clean clone of the branch into a fresh venv with `[dev]` plus
  `build` (the `wheel`-marked test shells out to `python -m build`, which
  release.yml's build job installs separately): 1,938 passed, 1 skipped
  (`network`) at the settle-read items. **Re-verified after R9–R11 on Python
  3.11 in this branch's environment: 1,960 passed, 1 skipped (`network`).**

---

## [1.7.0] — 2026-09-19

**MINOR. R1: QUESTION 25(b) OF THE CY 2026 APPLICATION LISTS FIVE AREA
TYPES, AND THE PACKAGE SAID FOUR — AND ONE SUB-SCORE COULD NOT REACH THE
MAXIMUM PRINTED BESIDE IT.** No threshold, weight, band, gate or grade
moves. **One scored output moves**: `_score_outcomes_quality`'s top rung
pays `COMMUNITY_OUTCOMES_QUALITY_MAX` (10) instead of the literal 9, so an
application with quantified, third-party-validated outcomes scores one
Community Outcomes point higher than it did through 1.6.5 — and an
application sitting exactly on the 40-point section gate crosses it. That
is the minor bump. One dead constant is deleted. The rendered text that
changes in the four generated filing documents is the Question 25 basis
note and item 6 of the round-provenance note's re-check list; every page
citation of the Allocation Application in `renderers/_question_25` and
`renderers/_question_22` now names the CY 2026 edition and its pages. **The
score change does not reach the four generated filing documents at all**
— see the F15 section below for where it does reach.

> **IF YOU GENERATED A QUESTION 25 SECTION WITH 1.6.5 OR EARLIER, RE-CHECK
> QUESTION 25(b) BEFORE YOU FILE.** Those documents state that Question 25(b)
> lists four qualifying area types. The CY 2026 Application lists **five** —
> the fifth is **Homeownership Cost Burden**, printed p. 40 / PDF p. 67, and
> it qualifies only to the extent the QLICI activities finance the development
> or rehabilitation of *affordable* homeownership units *in those tracts*. If
> any of your QLICIs sit in CHAS-burdened tracts and finance affordable
> homeownership, that is a qualifying route those documents did not show you,
> and it may change the commitment level you select in Question 25(b)(i) or the
> figure you enter in 25(b)(ii). Re-generate with 1.7.0, or read Question 25(b)
> directly. No figure this package produces answers either Question 25
> commitment; the area-type lists are what changed.

> **74 insertions, 59 deletions** in `tests/rendered_baseline/`, measured
> `d1d5eba`..`a29c983`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.

| Class | Lines | +/− | Surface |
|---|---|---|---|
| The Q25 basis note — markdown line 130 and word `T6\|R7` render it as ONE line each | 4 | +2 / −2 | markdown, word |
| The Q25 basis note, re-chunked at sentence ends for the workbook: six rows (`Q25 Basis Note!A4`–`A9`) become eight (`A4`–`A11`) | 14 | +8 / −6 | excel |
| The Q25 note's opening citation, page 7: `CY 2024-2025 … pp. 38-41` → `CY 2026 … pp. 36-40` | 4 | +2 / −2 | pdf |
| The Q25 note's 25(b) paragraph, page 7: `FOUR` → `FIVE`, the fifth name, its conditional limb, and the enumeration of what a CDE must count, re-wrapped | 32 | +21 / −11 | pdf |
| `6 of the 14` → `6 of the 15`, page 7 | 2 | +1 / −1 | pdf |
| The Q25 note's "carries NOTHING for…" enumeration (now naming Homeownership Cost Burden) and closing parenthetical, re-wrapped across pages 7-8 | 37 | +19 / −18 | pdf |
| Page furniture: the longer note pushes the page 8 and page 9 breaks later; two four-line furniture blocks move | 16 | +8 / −8 | pdf |
| Round-provenance ¶1, item 6 of the re-check list — one row (`Round Provenance!A5`); the markdown `READINESS SCORE` notes line and the word `DISTRESS LEVELS` notes line carry ¶1 whole | 6 | +3 / −3 | excel, markdown, word |
| Round-provenance ¶1 item 6, page 23, re-wrapped | 10 | +6 / −4 | pdf |
| Page furniture: ¶1's two extra lines push two lines of ¶2 from page 23 to 24 and two lines of ¶4's provenance sentence from page 24 to 25 | 8 | +4 / −4 | pdf |
| `Item`/`Value` extraction rows — none; no table gained or lost a row | 0 | +0 / −0 | — |

**133 lines, zero unexplained.**

### The defect

Question 25(b) of the CY 2026 NMTC Allocation Application (printed p. 40 /
PDF p. 67; SHA-256 `b5c36c71…`, the `UPCOMING_APPLICATION_SHA256` pin) lists
**five** qualifying area types. Through 1.6.5 the package said four, on four
generated filing documents, because `renderers/_question_25` encoded the
CY 2024-2025 edition's list and typed the count as the literal `"FOUR"`
beside names interpolated from the tuple. A CDE whose QLICIs sit in
CHAS-burdened tracts financing affordable homeownership was therefore told
by this tool that the qualifying route it has does not exist — the
false-negative class `_question_25`'s header names as the worst error in the
package, live in an open filing window (Application deadline 10 Nov 2026).

The fifth item, verbatim from the source (its missing "than" is the source's
own):

> **5. HOMEOWNERSHIP COST BURDEN.** Census tracts, as designated in the
> Comprehensive Housing Affordability Strategy (CHAS) data by HUD, where at
> least 20% of owners spend more 30% of their monthly income on
> housing-related costs OR at least 20% of homes are characterized by at
> least one housing problem (i.e. incomplete kitchen facilities, incomplete
> plumbing facilities, more than 1 person per room), to the extent that
> Applicant's projected QLICI activities will finance the development or
> rehabilitation of affordable homeownership units in those tracts.

### What R1 does, and what it deliberately does not

**It corrects a description. It does not add a modelled area type.** No CDE
input field, template column or per-project flag is added;
`Q25_AREA_TYPES_MODELLED` stays 6, and the rendered ratio moves from
"6 of the 14" to "6 of the 15" because the denominator grew. The 40/85 gate,
the section maxima, `CITED_ROUND` and its status and timeline are untouched:
the package still encodes the CY 2024-2025 Review Process thresholds as a
disclosed proxy, and the round-provenance note still says so.

* **`Q25B_AREA_TYPES` gains `"Homeownership Cost Burden"`** as its fifth
  member, bound to a named constant (`Q25B_HOMEOWNERSHIP_COST_BURDEN`) so the
  sentence that states its condition interpolates the tuple's own string.
* **The fifth item renders WITH its conditional limb, in the same sentence as
  its name.** Item 5 qualifies only *"to the extent that"* the QLICI finances
  *affordable* homeownership units *in those tracts*; naming the area type
  without the limb would tell a CDE to count any CHAS-burdened tract —
  replacing an understatement with an overstatement. The note now reads:
  *"The last of these is CONDITIONAL: a Homeownership Cost Burden tract, as
  designated in HUD's CHAS data, qualifies only "to the extent that
  Applicant's projected QLICI activities will finance the development or
  rehabilitation of affordable homeownership units in those tracts", and this
  package determines neither the CHAS designation nor whether a project's
  activity meets that condition."* The limb is `Q25B_HOMEOWNERSHIP_CONDITION`,
  pinned to all four surfaces. **It is not mapped to Question 19(2)(g)**, which
  omits "affordable" and "in those tracts", is a book-wide percentage rather
  than a per-project fact, is gated behind Q19(1)'s innovative-investments
  election, and is not scored in Phase I; reading a blank Q19 as "No" would
  manufacture the very false negative R1 removes.
* **The count is derived, not typed.** The rendered `FIVE` is
  `Q25B_AREA_TYPE_COUNT_WORD`, read off `len(Q25B_AREA_TYPES)`;
  `Q25_DISTINCT_AREA_TYPES` is computed as the size of the union of the three
  item tuples (12 + 5 − 2 = 15: NMTC Native Areas and U.S. Island Areas are
  the only cross-list overlaps; Severe and Deep Distress are distinct
  cut-points and are correctly not merged) and asserted equal to 15 at
  import. Through 1.6.5 it was the literal `14`, and editing the tuple did
  not move it.
* **Every typed "four" that stated Question 25(b)'s count is corrected or
  made round-specific.** Sweep pattern, over `git ls-files` excluding
  `site/`, `build/`, `dist/` and `CHANGELOG.md`, case-insensitive:
  `\bfour\b\W{0,4}(qualifying\W{0,4})?area[ -]types?` | `\bfourteen\b` |
  `\b14\b\W{0,4}(distinct\W{0,4})?area` | `of the\W{0,4}14\b` |
  `(five|six|5|6)\W{0,4}of\W{0,4}(the\W{0,4})?(fourteen|14)\b` |
  `25\(b\)[^\n]{0,60}\bfour\b` | `\bfour\b[^\n]{0,60}25\(b\)` | the
  hand-typed enumeration `Native Areas, High Migration Rural Counties (or|and)
  (U\.S\. )?Island Areas`. The `\W{0,4}` matters: a first pass with `four area`
  missed three sites where markdown bold (`**four** area types`) sat between
  the words, on `docs/reference/methodology.md` and the Streamlit About page.
  **Count at `d1d5eba`, by `git grep -n -i -P`: 47 matching lines across
  15 files**, after excluding two false positives by hand
  (`.github/workflows/release.yml:1344`'s "none of the 14" and
  `MANIFEST.in:26`'s "ZERO of the 14 top-level test" are module counts).
  **The pattern is line-oriented and cannot see two of the sites the audit
  named**: `_question_25.py:325`'s `"… over FOUR "` and `:329-330`'s
  `"Native Areas, High Migration Rural Counties " "or Island Areas"` are
  string literals split across source lines, and reach the sweep only as
  their rendered copies in the baselines. Counted by hand, the corrected
  total is 49. Of the 47: 21 are source, docs, Streamlit, the
  pinned-constants file and `tests/test_qlici_basis.py` (5 in
  `_question_25`, 2 in `benchmark_thresholds`, 1 each in
  `distress_analysis` and `section_b_outcomes`, 4 in
  `docs/reference/methodology.md`, 3 on the About page, 3 in
  `pinned_constants.txt`, 2 in `test_qlici_basis.py` — whose pin now reads
  `"FIVE qualifying area types"` and additionally pins the conditional
  sentence); 26 are the four rendered baselines' and the three registries'
  masked copies of the same sentences, which moved with them. At `HEAD`
  the pattern matches 8 lines outside the registries and baselines, every
  one round-qualified ("four in CY 2024-2025, five in CY 2026"). Prior
  counts of "40 across 16" and "44 across 15" did not state their pattern;
  this one does. **`intelligence/win_probability.py:545`'s `# Check four qualifying
  categories` is a different four** — `pct_native_area`,
  `pct_high_migration_rural`, `pct_persistent_poverty`, `pct_us_territories`,
  the house Special Targeting scorer; persistent poverty is not a Question
  25(b) area type at all. It is not touched.
* **Page citations re-based to the CY 2026 edition** (137 pp.; printed page =
  PDF page − 27, verified on every arabic page): Question 25 spans printed
  pp. 36-40 (PDF 63-67); 25(a) items 1-5 printed p. 37 (PDF 64); items 6-12
  printed pp. 37-38 (PDF 64-65); 25(b) and its five area types printed
  pp. 39-40 (PDF 66-67). Eight sites in `_question_25`, each re-read rather
  than offset: the items 6-12 comment's old value, printed 39-40 / PDF 66-67,
  is exactly where 25(b)'s area types sit in CY 2026, and a blanket sweep
  would have left it pointing at the wrong question. The sentence-splitting
  regex comment in `q25_basis_note_paragraphs()` tracks the new literals;
  `" ".join(q25_basis_note_paragraphs()) == q25_basis_note()` holds (eight
  chunks, longest 723 characters under the 800 ceiling). `_question_22`:
  the NOTE block is CY 2026 printed p. 30 (PDF 57), the question table
  printed p. 31 (PDF 58) continuing to p. 32 (PDF 59).
* **`_question_22`'s off-by-one paragraph is rewritten against CY 2026,
  not re-paged.** The sentence 1.4.0 recorded as inconsistent — the NOTE's
  "22(b) … 22(c)" where the table has 22(c)/22(d) — **is fixed in CY 2026**:
  it now reads *"at or above the minimum indicated in Question 22(c), but not
  more than the maximum percentage indicated in Question 22(d)"*. A different
  sentence on the same page is still off by one: *"An Applicant may receive a
  larger NMTC Allocation … if it: (i) makes a minimum commitment of 20% or
  greater in response to Question 22(b)"*, where 22(b) is the 0-6 count of
  years and the intended reference is 22(c). Every other sentence the module
  quotes is character-identical in the CY 2026 edition.
* **`NON_METRO_MAX_COMMITMENT_FACTOR = 0.90` is deleted.** It cited the
  CY 2024-2025 Review Process p.5 (*"the larger of their 'minimum'
  commitment, or 90% of their 'maximum' commitment"*). The CY 2026 NOAA
  (91 FR 58526, document 2026-18883) states a different rule: §V.D says the
  Fund *"will consider requiring any or all of the Allocatees to direct up to
  the 'maximum' percentage of QLICIs that the Allocatees indicated would be
  targeted to Non-Metropolitan counties"* — no factor, no "larger of".
  Direct string search of the Federal Register full text, re-fetched for this
  release: `90 percent` 0 hits, `90%` 0 hits, `larger of` 0 hits. The
  constant was referenced by exactly one line in the repository — its own
  definition — so it is deleted rather than re-pointed; the deletion is
  recorded in a comment at the site.
* **`RECHECK_ITEMS` item 6 no longer instructs a check against a document
  that does not exist.** It read *"the scoring thresholds in the Review
  Process"*. The NMTC Review Process is an award document, published with
  the award announcement — CY 2024-2025's on 23 Dec 2025, the date this
  package carries as `CITED_ROUND_TIMELINE["awarded"]`; the R1 build prompt
  reports the same same-day pattern for CY 2022 (22 Sep 2023) and CY 2023
  (19 Sep 2024) and a Fund-stated CY 2026 award timing of "Summer 2027",
  **none of which this release re-verified** (the phrase is in neither the
  NOAA's Federal Register text nor `news/741`, both searched 2026-09-18).
  What is verified: the NOAA's Table 1 runs to 14 Jan 2027 and schedules no
  award announcement, and applications are due 10 Nov 2026 — so for the
  whole filing window the item told a CDE to re-check against nothing. It now renders *"the scoring thresholds — as of
  September 17, 2026 this tool had not found a published CY 2026 Review
  Process, and the thresholds this document applies are the CY 2024-2025
  Review Process's"* — a dated positive about this tool's own looking, per
  the 1.6.5 monotone rule, dated through `_us_date(LAST_VERIFIED)` (the one
  date spelling `tests/test_noaa_table_1`'s year-accounting gate admits, and
  the only date it would admit past today: `today` is allowed but would go
  red tomorrow). It survives the Fund publishing a Review Process later.

### F15 — the Outcomes Quality top rung pays what the package declares

`_score_outcomes_quality` returned only 2, 6 or 9, never
`COMMUNITY_OUTCOMES_QUALITY_MAX = 10`. So `co_total` capped at **49** and
`aggregate_base_score` at **99**, while every surface printed `/10`, `/50`,
`/100` and `/110`; the degraded branch's ceiling was 24 of a printed 25. It
was not cosmetic: the section gate is `co_total >= HIGHLY_QUALIFIED_SECTION_MIN`
(40), so a CDE whose other four Community Outcomes sub-scores summed to 30
was shown 39 and classified Not Qualified where the documented maximum
gives 40 and Highly Qualified. **Reproduced on the 1.6.5 tree** (Higher
Distress 15, Deep Distress 10, Special Targeting 5, Outcomes Quality 9,
Accountability 0; Business Strategy 49; aggregate 88 ≥ 85; tier
`Not Qualified` on the section gate alone). On this tree the same inputs
score 40/50, aggregate 89, `Highly Qualified`.

**Every sub-scorer was probed for its reachable maximum against its declared
constant, re-derived on this tree** — the seven attribute-only scorers with
saturating attributes, and the four that read the `PipelineAnalysisResult`
(`_score_pipeline_credibility`, `_score_higher_distress`,
`_score_deep_distress`, `_score_special_targeting`) with a result carrying
`eligibility_pct = 1.0` and every distress share at 1.0:

| Sub-scorer | Reachable | Declared |
|---|---|---|
| `_score_product_flexibility` | 10 | 10 |
| `_score_pipeline_credibility` | 15 | 15 |
| `_score_track_record_strength` | 15 | 15 |
| `_score_track_record_alignment` | 10 | 10 |
| `_score_higher_distress` | 15 | 15 |
| `_score_deep_distress` | 10 | 10 |
| `_score_special_targeting` | 5 | 5 |
| `_score_outcomes_quality` | **9** | **10** |
| `_score_community_accountability` | 10 | 10 |
| `_score_dbc_track_record` | 5 | 5 |
| `_score_unrelated_entities` | 5 | 5 |

One shortfall in eleven, so this was an off-by-one, not a design choice.
**The fix invents no criterion**: the top rung already represents the
strongest state the model recognises (quantified outcomes AND third-party
validation) and now pays the declared maximum, read from the constant so
the rung cannot fall below the denominator printed beside it again. After
the change the full-strength score is 50 + 50 = 100 (110 with priority
points) and the degraded ceiling is 25 of 25. The alternative — lowering
`COMMUNITY_OUTCOMES_QUALITY_MAX` to 9 — would make Community Outcomes sum to
49, falsifying the package's own "50 points per section", which the
two-reviewer reconciliation and the 85-point gate both rest on. The
`KNOWN` row in `tests/pinned_constants.txt` deferring the thirteen
hardcoded sub-score caps is a maintenance hazard with no behavioural error
and is not the same defect; it is not invoked, and the row for this
constant now records that the cap reads the constant while the lower rungs
(2 and 6) are still literals.

**Where the change reaches, measured.** The four generated filing documents
(markdown, Word, PDF, Excel) do not render `score_win_probability()` — no
module under `renderers/`, `sections/` or `tables/` reads it — so
`tests/rendered_baseline/` is byte-identical before and after the rung
change (regenerated; zero diff). The surfaces that move are the API
(`Application.score_win_probability()`), `nmtcapp score`, the Streamlit
Win Alignment Scorer page, the notebooks, and the documented sample: the
README quickstart's `CDEProfile.sample()` + `Pipeline.sample(n=20)` moves
from **90/100, 99/110, Community Outcomes 47/50** to **91/100, 100/110,
48/50**, tier Highly Qualified both before and after (Business Strategy
43/50 keeps it below the 45-point house Top Tier floor). No fixture in the
suite changes tier; the one that changes total is the degraded-mode fixture
in `tests/intelligence/test_dimensional_scores_fixed_maxima.py`, 20/25 →
21/25. `docs/quickstart.md`'s captured summary was already stale against
the 1.6.5 tree (it showed 88/97, Special Targeting 1/5 and Community
Outcomes 45/50 for a build that produced 90/99, 3/5 and 47/50) and is
re-captured from live output (a claim addendum 3 below corrects: the
capture was hand-edited, and is now a real redirect). Which applications
change tier in the wild — swept exhaustively, not reasoned: every
(`bs_total`, `co_total`) pair a top-rung application can produce, `bs_total`
0-50 and 1.6.5 `co_total` 9-49 (the rung contributed 9, so 9 is the floor;
49 was the reachable ceiling), 2,091 pairs classified before and after the
point with the live `_classify_tier`. **17 pairs move, all of them
applications with `has_quantified_outcomes` and
`has_third_party_validation`, in three classes.** (1) Not Qualified → Highly
Qualified across the 40-point Community Outcomes section floor: 1.6.5
`co_total` 39 with `bs_total` 45-50 (6 pairs; `bs_total ≥ 45` because the
aggregate must reach 85 from 84 at the same time). (2) Not Qualified →
Highly Qualified across the 85-point aggregate gate alone, both section
floors already met: 1.6.5 `co_total` 40-44 with `bs_total` = 84 −
`co_total`, i.e. `bs_total` 44-40 (5 pairs). (3) Highly Qualified → Top Tier
across the house 95-point aggregate cut, both sections at or above the house
45-point floor once the point lands: 1.6.5 aggregate 94 with `bs_total`
45-50 and `co_total` 49-44 (6 pairs; the (50, 44) pair crosses the
Community Outcomes 45 floor and the 95 cut together). An earlier draft of
this sentence named only class (1) and called it "exactly"; the audit's
sweep found (2) and (3), and this sweep reproduces all three. No pair moves
in any other direction, no application without both flags moves, the 2 and
6 rungs are the literals they were, and no threshold constant moved —
`HIGHLY_QUALIFIED_AGGREGATE_MIN`, `HIGHLY_QUALIFIED_SECTION_MIN`,
`HOUSE_TOP_TIER_AGGREGATE_MIN` and `HOUSE_TOP_TIER_SECTION_MIN` read 85 /
40 / 95 / 45 on `d1d5eba` and on this tree.

### R1 addendum 2 — the docs surfaces contradicted the generated documents

R1's first commit changed *fourteen → fifteen* on `docs/reference/methodology.md`
and the Streamlit About page and left the sentence's numerator, so a CDE
reading the docs site and the generated Word document got two different
counts of what this tool models: the docs said **"five of the fifteen"**, the
renderer interpolates **6 of the 15**. Verified against the branch, and it
was three discrepancies on both surfaces, not one — the docs also said
*"nothing for Non-Metropolitan Counties"* where the renderer says
TOOL-VERIFIED AND TRI-STATE, and filed High Migration Rural Counties as
*tool-unverified* where the renderer says CDE-DECLARED AND TOOL-VERIFIED.
All three understate the package. **This is the defect 1.4.0 fixed once**:
`_question_25`'s own docstring records that landing
`PipelineProject.is_non_metro` made "It carries NOTHING for Non-Metropolitan
Counties" false on four rendered surfaces; the renderer was corrected then
and the two public surfaces were not, and carried the false sentence for
three releases.

Both paragraphs now say six, list Non-Metropolitan Counties among the
modelled fields as tool-verified and tri-state, and state High Migration
Rural Counties as CDE-declared and tool-verified, using the renderer's own
per-field vocabulary; the Homeownership Cost Burden clause and its limb are
kept. **Why it drifted, and what stops it:** the renderer interpolates
`Q25_AREA_TYPES_MODELLED` and `Q25_DISTINCT_AREA_TYPES`; both surfaces
hand-typed them and nothing compared the two. The About page is Python and
now **imports and interpolates both constants**. `docs/` is mkdocs markdown
with no prose interpolation (the only hook, `docs/hooks/generate_sample_output.py`,
renders the sample package and touches no page text), so the docs paragraph
stays hand-typed and a new gate, **`tests/test_q25_modelled_surfaces.py`**,
holds it: it locates the modelled-fields paragraph on three surfaces — the
renderer's own note (the authority, so the parser is proven against it
rather than assumed), the docs page, and the About page *as rendered
through Streamlit's `AppTest`* (the f-string evaluated, so the interpolated
count is checked as a value) — and asserts the `<n> of the <m>` ratio equals
the constants, that Non-Metropolitan Counties is modelled and tool-verified
and not in the "nothing for" list, that High Migration Rural Counties is
tool-verified and outside the unverified group, and that the "nothing for"
enumeration is the renderer's (Targeted Populations, Homeownership Cost
Burden, items 6-12). Mutating the docs numerator back to "five" fails it;
it also failed on a first draft of this entry's own historical note, which
quoted the old false sentence inside the gated paragraph, so the note now
sits after it. No third surface carries the drift: a sweep for `five of the
(fifteen|fourteen)`, `nothing for Non-Metropolitan` and `unverified flags
for` finds only the two paragraphs and the history that records them.

### R1 addendum 3 — the audit fix round

The hostile audit of `7f2b43b` returned *one correction, then yes*. What it
found, and what moved:

* **F15 broke `summary()`'s column, and the quickstart capture was
  hand-edited to hide it.** Every sub-score label in
  `WinProbabilityScore.summary()` is hand-padded inside its f-string to a
  26-character field, and `"Community Outcomes Quality"` is *exactly* 26
  characters — it received no padding, and the leading space of the 2-wide
  value field (`_pts`, `f"{val:2d} "`) was the only thing separating label
  from value. F15 made that value `10`, and the live line became
  `Community Outcomes Quality10 / 10`. `docs/quickstart.md` showed the line
  *with* a space, which no build produced, so the addendum-1 claim that the
  block was "re-captured from live output, spacing matched" was false — the
  block was edited by hand and the diff-to-live check was not run. **Fix:**
  `_pts` is now a 3-wide value field (`f"{val:3d} "`, `" n/a"` for the
  unscored case), mirroring the `{MAX:3d}` denominator already on the other
  side of the slash; one change site, no label literal touched, and the
  column no longer depends on the digit count of what lands in it. Every
  sub-score line therefore moves one character right on every surface that
  carries the score — the API, `nmtcapp score`, the Streamlit scorer and the
  documented sample. **The capture is now a redirect**: the fenced block
  under "Sample output:" in `docs/quickstart.md` was spliced from
  `summary()`'s live output by script, and the extracted block diffs
  zero against a fresh run outside the `Assessment` line, which the page
  has elided since `ff01fb5` (the one difference the raw diff shows). The
  audit named `docs/reference/methodology.md` and
  `tests/test_recommendation_inputs_not_supplied.py` as further carriers of
  the lines; neither carries a `summary()` capture (the former has the
  sub-score *table*, the latter a label tuple), and
  `tests/cli_baseline/analyze.txt` carries none either — grep for the
  padded labels and `Aggregate Base Score:` finds only the quickstart.
* **Both import-time asserts in `renderers/_question_25` are now
  `raise ImportError`.** `assert Q25B_AREA_TYPES[-1] == …` and
  `assert Q25_DISTINCT_AREA_TYPES == 15` failed as a bare
  `AssertionError: 16` from `import nmtcapp`, taking the CLI and the
  Streamlit app down with no instruction — and **under `python -O` they did
  not fail at all**: a drifted tuple rendered "6 of the 16" silently on four
  filing surfaces (reproduced by the audit; reproduced here on an isolated
  copy of the package with a sixteenth name spliced in, `-O` and not). Each
  now raises an `ImportError` that names what drifted and what to do; both
  drifts raise under `-O` and the clean tree imports under `-O`. The new
  count message names the CY 2026 Application and so entered
  `test_round_status_consistency`'s scan; it is classified `()` (it
  presupposes the Application exists and asserts nothing about its
  publication).
* `tests/test_fund_attribution_source.py`'s registry commentary said "a
  0/5/10/15/20 ladder over four area types", split across two `#:` lines and
  so invisible to the line-oriented sweeps. It is history about the 1.3.0
  ruling, so it is round-qualified ("four in CY 2024-2025, five in CY 2026")
  like the other historical mentions rather than deleted.
* `test_round_status_consistency`'s corpus-floor assertion message said
  "(13,177 measured)", a number from an earlier tree. The floors block and
  its constants are re-measured on *this* tree — 240 / 167 / 79 / 13,454
  (239 / 166 / 79 / 13,443 at `7f2b43b`; the two `ImportError` messages are
  the difference) — floors unchanged.
* The F15 tier-flip sentence above is rewritten from an exhaustive sweep;
  the earlier "exactly" named one of three moving classes.
* The disclosure paragraph at the head of this entry is new: the entry
  described the defect and told a user holding old output nothing about what
  to do. Its page numbers, item name and limb were re-checked against PDF
  p. 67 of the SHA-pinned Application before it went in.
* `tests/rendered_baseline/` is byte-identical to `7f2b43b` (regenerated;
  zero diff) — nothing in this round reaches a generated filing document.
  `LAST_VERIFIED` is not bumped.

### Out of scope, found, and NOT fixed

* `_round_provenance`'s ¶0 still says *"THIS TOOL STILL ENCODES THE CY
  2024-2025 INSTRUMENT"* and item 3 of the re-check list still asks a CDE to
  re-verify Question 25's area-type lists. Both are now conservative rather
  than false — the thresholds ARE still CY 2024-2025's, and a re-check
  instruction does not go false once the tool has performed it — but the
  package now encodes one instrument's area lists and another's thresholds,
  and `CITED_ROUND` cannot express that. Redesigning the provenance
  constants to say so is a later cycle; `CITED_ROUND = "CY 2026"` would make
  the package assert that a round closing 10 Nov 2026 is "closed and
  awarded".
* `tests/test_noaa_table_1.py` builds its allowed-date set from Table 1,
  `LAST_VERIFIED`, `today` and the cited round's timeline, and does not
  include `UPCOMING_APPLICATION_PUBLICATION_DATE` or
  `UPCOMING_APPLICATION_RETRIEVED_DATE` (both 2026-09-17); they pass today
  only because they coincide with `LAST_VERIFIED`. `LAST_VERIFIED` is NOT
  bumped in this release; whoever bumps it must resolve that interaction
  first.
* **`Q25_AREA_TYPES_MODELLED = 6` is a typed literal** not tied to
  `PipelineProject`'s field set. The audit's sharpest finding: addendum 2's
  new gate is a *consistency* gate, not a *correctness* one. The exact 1.4.0
  defect its own docstring describes — a seventh field landing without the
  number moving — would leave all three surfaces agreeing on the wrong count
  and the gate green. Deferred to a 1.7.1 cycle of its own.
* **`RECHECK_ITEMS` item 6's date is bound to `LAST_VERIFIED`**, whose
  meaning is "a human re-checked the Fund". Every future bump re-dates the
  Review-Process positive whether or not anyone looked that day. Item 6
  needs its own typed date; next cycle.
* **`_score_pipeline_credibility` is discontinuous at 0.60** (0.599 → 5.99,
  0.60 → 9.0), and its comment says "<50% → proportional" where the branch
  covers <60%. Pre-dates this branch; deferred.
* **`qualified` in `_score_special_targeting`** is computed and unused.
  Deferred.

### Gates and registries

* `tests/pinned_constants.txt`: the `Q25B_AREA_TYPES` pin now reads all five
  names; two new pins (`Q25B_HOMEOWNERSHIP_COST_BURDEN`, pinned to the
  conditional sentence rather than the bare name, and
  `Q25B_HOMEOWNERSHIP_CONDITION`, the verbatim limb); the Question 25 rows'
  justifications re-cite the CY 2026 pages. **The attribution gates are
  digit-blind** — `_normalise` maps every digit run to `N` — so a green
  registry run is not numeric verification; the page numbers were checked
  against the extracted text of the PDF, not against the gates.
* `tests/invariant_allowlist.txt`: 13 entries dead (the old note's masked
  lines) and 35 ruled, all SOURCED to the CY 2026 Application with the item 5
  text quoted, or to the 1.6.5 provenance ruling with an R1 addendum for item
  6. `tests/fund_attribution_allowlist.txt`: six rows re-keyed and re-ruled
  against the CY 2026 document. `tests/attribution_allowlist.txt`: two rows
  re-ruled. `tests/test_round_status_consistency.py`: 16 registry keys
  deleted, 50 added (47 `()`, three of them argued in `NON_CLAIM_REASONS`;
  three `(('APPLICATION', True),)`, all wraps of the existing ¶1 sentence),
  and the measured floors re-derived (238 / 165 / 79 / 13,426, floors
  unchanged).
* `tests/test_render_frame_geometry.py`'s sensitivity proof asserted the
  literal `"x=-8"` — the x-offset at which ReportLab centres a
  `colWidths`-less table of Section B, which is a function of the basis
  note's LENGTH (the widest cell) and not of the defect. The longer note moves
  it to −10,437 pt. The proof now asserts what it claims: the row labels land
  more than a page width off the left edge.
* The swept-constant census is 282 (was 279: the three new `_question_25`
  names, less the deleted factor); the Review Process corpus count is
  118 / 113. Both restated below where the gates read them.
* Verified on Python 3.14.6 (one interpreter; the 3.9-3.12 matrix is CI's): 1,895 passed, 1 skipped (`network`), after
  `pip install -e ".[output,viz]" streamlit plotly nbformat nbconvert
  ipykernel` — three notebook tests and six Streamlit/chart modules need those
  extras and fail on collection without them, and `nmtcapp.__version__`
  resolves to `0.0.0.dev` without installed metadata.

---

## [1.6.5] — 2026-09-17

**PATCH. THE CY 2026 ALLOCATION APPLICATION PUBLISHED, AND THE NOTE SAID IT
HAD NOT.** No score formula, weight, band, threshold or grade moves, and no
score moves. No renderer, table or section module is touched. The rendered
text that changes is paragraphs 0, 1 and 4 of the round-provenance note and
the closing sentence of the Question 25 basis note, on all four formats —
and every sentence that changed was a **perishable negative** replaced by a
**monotone positive**.

> **41 insertions, 36 deletions** in `tests/rendered_baseline/`, measured
> `f4c7925`..`d1d5eba`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Pinned at 1.7.0 from `HEAD` to the commit that ended this release, the
> PR #39 merge; the figure is unchanged.)*

| Class | Lines | +/− | Surface |
|---|---|---|---|
| The note's ¶0 and ¶1, rewritten — markdown and word render the whole notes block as ONE line each (those two lines carry ¶2–¶4's changes too); excel one row per paragraph (`Round Provenance!A4`, `A5`) | 8 | +4 / −4 | markdown, word, excel |
| The note's ¶2, ¶3 and ¶4 — the `As of` date moves 16 → 17 Sep because `LAST_VERIFIED` did, and ¶4's provenance clause is rewritten; one excel row each (`A6`–`A8`); the markdown and word lines above carry them too | 6 | +3 / −3 | excel (the other two are inside the rows counted above) |
| The Q25 basis note's closing sentence — one line each: markdown line 130, word `T6\|R7`, excel `Q25 Basis Note!A9` | 6 | +3 / −3 | markdown, word, excel |
| ¶0 and ¶1 re-wrapped across the PDF column, page 23 | 31 | +17 / −14 | pdf |
| ¶2, ¶3, ¶4 `As of` dates, one wrapped line each | 6 | +3 / −3 | pdf |
| ¶4's provenance clause, two wrapped lines | 4 | +2 / −2 | pdf |
| Page furniture: the longer ¶0–¶1 push three lines of ¶2 from page 23 onto page 24 and two lines of the DEAL ECONOMICS note from page 24 onto page 25 | 10 | +5 / −5 | pdf |
| The Q25 closing sentence, page 8: one wrapped line becomes three, and the `Long-Term Community Impact Strategy` heading moves from page 8 to page 9 | 6 | +4 / −2 | pdf |
| `Item`/`Value` extraction rows — none; no table gained or lost a row | 0 | +0 / −0 | — |

**77 lines, zero unexplained.**

### What happened

**On 17 September 2026 the CDFI Fund opened the CY 2026 NMTC round and
published the Allocation Application** — `cdfifund.gov/news/741`, *"CDFI
Fund Opens CY 2026 Round of New Markets Tax Credit Program"*, dated
`2026-09-17T12:00:00Z` on the page. The Application, the Application FAQs,
the Application Roadmap Presentation and the AMIS Navigation Guide are all
linked from the program's *Step 2: Apply* page.

Verified by retrieving the document itself, not a page that describes it:
`CY_2026_NMTC_Program_Allocation_Application.pdf`, 1,576,691 bytes, 137
pages, SHA-256 `b5c36c715ddfc5f09c44ddf1fdac2b69182c2212104d06fbb2f63f66b84db07d`.
Page 1: *"NEW MARKETS TAX CREDIT PROGRAM 2026 APPLICATION"*. Page 2: *"OMB
Approval No. 1559-0016"*. Running footer: *"CY 2026 NMTC Allocation
Application"*.

Through 1.6.4 the note said, in capitals and in all four formats:

> *"THE CY 2026 ROUND HAS OPENED, BUT ITS APPLICATION HAS NOT … The CY 2026
> Allocation Application and its Application Materials are NOT YET PUBLISHED
> … must be re-verified against the CY 2026 Application Materials on the day
> the Fund releases them."*

and, in ¶4: *"the absence of CY 2026 Application Materials was confirmed on
September 16, 2026"*; and the Question 25 basis note closed with *"the CY
2026 Allocation Application is not yet published."* A CDE reading any of
that concluded there was nothing yet to prepare against, while the
Application was downloadable and **Application Registration is due
6 October 2026**.

**It went false one day after `LAST_VERIFIED`.** 1.6.4 set that to
2026-09-16 with a 30-day cadence; nothing in the package could have
complained before 16 October, ten days after the Registration deadline the
note exists to protect. And the suite REQUIRED the false sentence:
`tests/test_recommendation_surface_disclosures.py:120` asserted the literal
`"NOT YET PUBLISHED"`, `tests/test_round_provenance.py` pinned it twice, and
`tests/test_round_status_consistency.py` adjudicated fifteen registered
negatives against a constant that was `False`. Correcting the fact meant
editing the gates that guarded it.

### The rule: monotone claims only

**This package may assert that something HAS happened. It may not assert
that something HAS NOT.** *"X is published"* is monotone — once true it
stays true, and a stale copy of it is still correct. *"X is not published"*
decays — true only until it isn't, and nothing inside an installed package,
read months later, can notice the moment it turns. Every round-provenance
defect in this package's history is a perishable claim: 1.6.2's
`UPCOMING_MATERIALS_PUBLISHED = False` (a negative over two facts), 1.6.3's
deadline pinned to a superseded pre-announcement, 1.6.4's
`UPCOMING_APPLICATION_PUBLISHED = False` (the surviving half of the pair).

The second-order trap was avoided on purpose: *"the CY 2026 Application IS
published"* is safe; *"which is the most recent PUBLISHED Application"* —
which ¶0 also said, and which went false on the same day — is a superlative
over a set the world keeps adding to, and it is **deleted**, not re-based.
Nothing in the note says "most recent", "no further materials" or "nothing
has superseded this".

**A test may assert that a disclosure is present. It may not assert a
perishable federal fact as a string literal.** A suite that pins `"NOT YET
PUBLISHED"` converts staleness into a green run.

### R1 — ¶0 states only durable facts

> **WHICH ROUND THIS IS BASED ON.** This tool encodes the CY 2024-2025 NMTC
> Allocation Application, which is closed and awarded (it opened 19 Nov 2024,
> closed 29 Jan 2025, and was awarded 23 Dec 2025 with $10 billion in
> allocation authority). THE CY 2026 ROUND HAS OPENED: the CY 2026 NOAA IS
> PUBLISHED — Federal Register document 2026-18883, publication date
> September 15, 2026 — and it makes $5 billion available, with applications
> due 5:00 p.m. ET on November 10, 2026. THE CY 2026 ALLOCATION APPLICATION
> AND ITS APPLICATION MATERIALS ARE PUBLISHED: the CDFI Fund released them on
> September 17, 2026 (https://www.cdfifund.gov/news/741), and this tool
> confirmed the Application itself on September 17, 2026. THIS TOOL STILL
> ENCODES THE CY 2024-2025 INSTRUMENT, which is now a proxy for a document
> that exists and can be read.

The NOAA citation is unchanged. The last sentence is the one that matters to
a CDE, and it got stronger: the warning moved from "re-check when they
appear" to "re-check against a document that is available now".

### R2 — ¶1 points at a live source, and it is the program page

> **USE THIS, AND THEN RE-CHECK IT.** The CY 2024-2025 Application is a real
> federal instrument and nothing here is unreliable. But it is a PROXY for the
> CY 2026 instrument, not that instrument, and that instrument is AVAILABLE
> NOW: every round-specific figure in this document must be re-verified
> against the CY 2026 Application Materials, which the CDFI Fund publishes at
> https://www.cdfifund.gov/programs-training/programs/new-markets-tax-credit/apply-step
> — specifically: the allocation authority and the number of awards
> available; the CDE certification deadline for eligibility; Question 25's
> QLICI-denominated commitment levels, its area-type lists and its ladder;
> Question 22's QLICI-denominated Non-Metropolitan minimum and maximum;
> Question 15's product-flexibility ladder; the scoring thresholds in the
> Review Process.

`RECHECK_ITEMS` is unchanged — the six items are still owed. *"is the right
basis to prepare against today"* is gone from ¶1: with the real instrument
published it is no longer the claim to make, and "nothing here is
unreliable" — the overstating-uncertainty guard — stays.

**The URL is the program page, not the `system/files/2026-09/…` PDF path.**
A `system/files` path is a versioned upload location; this portfolio has
already lost a cycle to one moving (nmtc-mapper 0.6.1). The PDF path is
carried as `UPCOMING_APPLICATION_PDF_URL`, secondary provenance of what was
retrieved on 2026-09-17, and **no gate depends on it resolving**. The PDF
renderer hard-splits the 82-character URL across two lines
(`…cdfifund.gov/pro` / `grams-training/…`); the reader still has it, one line
down, and `tests/test_round_provenance` checks the PDF for it
whitespace-insensitively rather than touching the renderer.

### R3(a) — the constant now governs the sentence, both ways

`UPCOMING_APPLICATION_PUBLISHED` was declared at `_round_provenance.py:270`
and **read by nothing in the module**. Flipping it to `True` on 17 September
would have changed no rendered word — a declaration shaped like a gate,
governing nothing, beside a sentence saying the opposite.

**Option (a) was taken.** The constant is `True`, and ¶0's Application
sentence, ¶1's re-check framing and ¶4's provenance clause are all derived
from it through one function, `_application_publication_clauses()`, so the
three cannot disagree with the constant or with each other. The `False`
branch exists because a constant governs something only if both of its
values render differently — and it is written the only way a negative may be
written here: as a dated fact about **this tool's own looking** (*"As of
September 17, 2026 this tool had not confirmed publication of …"*), which
stays true after the world moves, where "NOT YET PUBLISHED" did not.

`tests/test_round_provenance.test_flipping_the_application_constant_flips_the_note`
is the **two-sided mutation**: it renders the note under both values,
asserts ¶0, ¶1 and ¶4 each differ, that ¶2 and ¶3 do not, that `True`
renders the published fact and the program URL, that `False` renders the
dated as-of sentence, and that **neither branch** renders any of six
perishable negatives this package has shipped and retracted. Run against a
copy of the tree with the derivation removed it fails on "paragraph 0
renders the same text whether … True or False".

**Flipping the constant changed no threshold.** The package still encodes
CY 2024-2025; see *What this release deliberately does not change*.

### R4 — the tests that pinned the false sentences

Enumerated by `grep`, not from the runbook, which named nine files and was
short by two:

* `nmtcapp/renderers/_round_provenance.py` — ¶0, ¶1, and ¶4's provenance
  clause (the runbook did not list ¶4, which rendered *"the absence of CY
  2026 Application Materials was confirmed on …"* in all four formats).
* `nmtcapp/renderers/_question_25.py` — **not in the runbook**: the rendered
  basis note closed with *"the CY 2026 Allocation Application is not yet
  published"* on all four surfaces and was registered as an
  `("APPLICATION", False)` claim. Now: *"(Those area lists are the CY
  2024-2025 Application's; the CY 2026 Allocation Application's own lists
  must be read from that document — see the round-provenance note for where
  it is.)"* — whose lists these are and where the other document is, and
  nothing about what it contains.
* Docstrings and comments in `_question_22.py`, `sections/base.py`,
  `core/application_round.py` and `_round_provenance.py` that stated the
  negative, each reworded to the published fact or to a dated historical
  statement; `_methodology.py`'s past-tense record of 1.5.0 is unchanged and
  stays in `QUOTED_HISTORY`.
* `tests/test_recommendation_surface_disclosures.py:120` — **the sharpest
  one.** It required `"NOT YET PUBLISHED"`. Re-pointed at the durable halves
  of ¶0 — `STILL ENCODES THE CY 2024-2025 INSTRUMENT`, `ARE PUBLISHED`,
  `proxy` — read off the note the surface must carry verbatim, plus an
  assertion that the literal is **absent**. The runbook asked for "must be
  re-verified" too; that is ¶1's sentence and the recommendations surface
  renders ¶0 alone by a documented decision (`RecommendationEngine.summary`),
  so it is not pinned there rather than widening that surface in a patch.
* `tests/test_round_provenance.py` — `_PROVENANCE_FACTS` and
  `test_the_disclosure_states_both_directions` re-pointed at durable phrases
  (`ROUND HAS OPENED`, `ARE PUBLISHED`, `STILL ENCODES THE … INSTRUMENT`,
  the program URL, `real federal instrument`); `test_the_round_state_is_pinned`
  asserts `True` and names the open reconciliation work; the expiry's
  failure message asks "has the Fund posted anything newer?" instead of "have
  the materials appeared?"; a new gate checks the Application's present
  perfect against **its** date the way the NOAA's has been checked since
  1.6.2; and `test_the_note_renders_no_perishable_negative` is acceptance
  criterion 2 as a gate. `test_live_cdfi_fund_check` asserted the materials'
  absence — the one assertion that could have told the truth on the 17th,
  and did not run — and is re-pointed at the positive: the *Step 2: Apply*
  page is reachable and links a CY 2026 Allocation Application. Still a
  tool, not a gate.
* `tests/test_round_status_consistency.py` — 24 dead keys removed (every
  registered `("APPLICATION", False)` claim among them), 40 added, 3 non-claim
  reasons removed and 10 added. `test_both_subjects_and_both_polarities_are_
  represented` asserted both polarities on the premise that "the two
  constants disagree with each other right now"; it is
  `test_both_subjects_are_represented_and_no_claim_is_a_negative` — the
  monotone rule as a gate. Re-derived: 130 distinct selected segments, 27
  with claims, 103 asserting nothing; 202 occurrences; 13,367 corpus
  segments. Floors unchanged.
* `tests/invariant_allowlist.txt` — the runbook said four rows; the 1.6.2
  and 1.6.4 provenance groups held 62, and their justification read *"That
  CY 2026 Allocation Application materials had not been released was
  confirmed 2026-09-16"*. All 62 re-ruled under one 1.6.5 justification that
  records what the note now claims and what sourced it; 18 dead rows removed
  (the 1.6.2 group's PDF fragments of ¶0/¶1/¶4 and the whole-line carriers of
  the note and the Q25 basis note); 8 whole-line rows re-added; the 41 new
  PDF fragments are absorbed by N-WRAP, as the gate's own design intends,
  rather than filed.
* `tests/attribution_allowlist.txt` — two CITED rows for the clauses that
  name the CDFI Fund as the publisher of the Application (¶0) and of the
  Application Materials at the program page (¶1). `tests/fund_attribution_
  allowlist.txt` — four docstring rows re-keyed; the `_round_provenance` row's
  citation re-ruled from "had NOT been released as of 2026-09-14" to the
  published fact.
* `tests/test_streamlit_markdown_survival.py:366` — **left as is.** It is the
  anchor fixture for the markdown-math model: the exact 1.6.1-era text that
  rendered *"10 billion in allocation authority"* in Chrome on 2026-08-22,
  which the model must call broken or it proves nothing. It is the test's
  input, not a claim about current output, and rewording it would detach the
  fixture from the observation it records.

`grep -rn "NOT YET PUBLISHED\|APPLICATION HAS NOT"` over the tree now returns
CHANGELOG entries, module-history docstrings and quotations of the retracted
wording, and that fixture. No rendered output and no live assertion.

### R5 — `LAST_VERIFIED`, and the cadence ruling

`LAST_VERIFIED = "2026-09-17"`, the day the Application was retrieved and
read; `RECHECK_AFTER` follows it to 2026-10-17.

**`RECHECK_CADENCE_DAYS` stays at 30, and it stays a judgement.** The 1.6.4
runbook recorded *"the 30-day cadence is a judgement, not a derivation"*;
then the fact changed one day after `LAST_VERIFIED`. The obvious repair —
shrink the number and call it derived — was considered against the one
piece of evidence the repository holds, the intervals between this issuer's
own CY 2026 announcements:

| From | To | Days |
|---|---|---|
| 2026-08-12 pre-announcement (`news/738`) | 2026-09-15 NOAA (FR 2026-18883) | 34 |
| 2026-09-15 NOAA | 2026-09-17 Allocation Application (`news/741`) | 2 |
| 2026-09-17 Application | 2026-10-06 Application Registration deadline | 19 |
| 2026-10-06 Registration | 2026-11-10 Application deadline | 35 |

No cadence derivable from 34, 2, 19 and 35 is both short enough to have
caught the 2-day gap and long enough not to fire as ritual across the 35-day
ones. A cadence catches "nobody has looked in a while"; it cannot catch "the
world moved yesterday", and no value of this constant would have. What does
catch that is the event table the note already carries — every Table 1 date
is a scheduled moment at which a human is already looking at this module,
and the next is 6 October — and the rule above: ship only monotone claims,
so that a missed re-check leaves the note **understated** rather than
**false**. An undefended number relabelled as defended is worse than an
undefended number; this one is undefended and says so, in
`_round_provenance.py` beside the constant.

### What this release deliberately does not change

**Reconciling the package's encoded content against the CY 2026
Application.** `RECHECK_ITEMS` names six things — the allocation authority
and award count, the certification deadline, Question 25's commitment ladder
and area-type lists, Question 22's non-metro bounds, Question 15's
product-flexibility ladder, the Review Process thresholds — and every one of
them is the package's substantive underwriting content. That is a
methodology cycle with its own hostile audit, not a patch. Reading the CY
2026 Application to confirm it exists is this release. Reading it to change
a threshold is not, and it was not read for that: the retrieval opened its
title page, page ii and the running footer.

**One thing was seen without looking for it, and is reported here rather
than acted on.** `cdfifund.gov/news/741` highlights, under *Program Updates*,
two revisions to the CY 2026 Application Instructions: a homeownership QLICI
commitment added as an Innovative Investment in **Q19**, and **"Homeownership
Cost Burden added in Q25(b)"**, targeting areas with high housing costs.
Q25(b)'s area-type list is a `RECHECK_ITEMS` entry and the package's basis
note already says its lists are the CY 2024-2025 Application's; this is a
difference the disclosure covers, not a contradiction of a claim the package
makes, and it is the first concrete item for the reconciliation cycle. Not
verified against the Application text here — the announcement is the source
of the sentence.

Everything the 1.6.4 entry listed under this heading is still real and still
not this release.

### Timing

`LAST_VERIFIED` is 2026-09-17, five days before the 22 September CDE
certification deadline. `tests/conftest.provenance_note_as_verified` freezes
the fixtures to that date, so ¶2 still reads *"the AMIS route is STILL
AHEAD"* and ¶4 still counts 10 of 10 ahead; this is one change, not two. The
first re-check that lands on or after the 23rd re-rules ¶2 and ¶4 and their
allowlist rows on top of whatever it finds.

### Bookkeeping

* `pyproject.toml` — `version = "1.6.5"`; `CITATION.cff` 1.6.5, released
  2026-09-17; `streamlit_app/requirements.txt` pin 1.6.5.
* The suite collects **1,881** (was 1,880): +3 in
  `tests/test_round_provenance.py` (the mutation test, the no-perishable-
  negative gate, the Application-date gate) and −2 in
  `tests/test_round_status_consistency.py` (stage 2 parametrises over 29
  registered claims, was 31). README, CONTRIBUTING and the landing page state
  1,881; `tests/test_test_count_claims` derives it. `CLAIMED_NEW_TEST_MODULES`
  unchanged at 34 — no module added.
* `tests/pinned_constants.txt`: `CITED_ROUND` re-pinned on *"which is closed
  and awarded"* (the superlative is gone); `RECHECK_ITEMS` re-sourced; three
  rows added (`UPCOMING_APPLICATION_PAGE_URL`, `…_ANNOUNCEMENT_URL`,
  `…_PUBLICATION_DATE`, the last pinned by hand on its `_us_date` spelling);
  four waived (`PROGRAM_PAGE_URL`, a prefix of the rendered page URL and
  itself unrendered; `UPCOMING_APPLICATION_PDF_URL`, `…_OMB_NUMBER`,
  `…_SHA256`, retrieval evidence that reaches no surface). 279 constants are
  swept (was 270: the nine `UPCOMING_APPLICATION_*` pins, including
  `…_RETRIEVED_DATE`, below).
* **Audit F5 — paragraph 0's retrieval date is its own constant.**
  `UPCOMING_APPLICATION_RETRIEVED_DATE = "2026-09-17"` now feeds the clause
  *"this tool confirmed the Application itself on …"*; through the audit tip
  it read `LAST_VERIFIED`, and the expiry runbook bumps `LAST_VERIFIED` after
  reading the program page without re-retrieving the PDF, so the next cadence
  bump would have re-dated a retrieval that did not happen. Paragraph 4's
  *"confirmed published on …"* still follows `LAST_VERIFIED` — that clause is
  about the looking. Both dates are 2026-09-17, so the baselines are
  byte-identical: `tests.regen_rendered_baseline` on the change, zero diff.
  One registry key and one hand pin added for the new constant.
* The 1.6.4 entry's baseline-delta claim is pinned from `HEAD` to `f4c7925`,
  the way 1.6.3's and 1.6.2's were; re-derived at the pin, 56/26, unchanged.
  The three historical "constants are swept" sentences read 279, as that
  gate requires.
* Verified on Python 3.9.x and 3.12.13, `pytest -m "not wheel"`: 1,879
  passed, 1 skipped (`network`), 1 deselected (`wheel`).

---

## [1.6.4] — 2026-09-16

**PATCH. ONE FALSE FEDERAL DATE, THE TABLE IT CAME FROM, AND THE GATE THAT
COULD NOT SEE IT.** No score formula, weight, band, threshold or grade moves,
and no score moves. No renderer, table or section module is touched. The only
rendered text that changes is paragraphs 2, 3 and 4 of the round-provenance
note, on all four formats — and those three paragraphs are now COMPUTED
against the Eastern date rather than typed.

> **56 insertions, 26 deletions** in `tests/rendered_baseline/`, measured
> `7ab6d9b`..`f4c7925`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Pinned at 1.6.5 from `HEAD` to the commit that ended this release, the
> v1.6.4 merge; the figure is unchanged.)*

| Class | Lines | +/− | Surface |
|---|---|---|---|
| The note's paragraphs 2–4 — markdown and word render the whole notes block as ONE line each, so the change lands on one line per surface | 4 | +2 / −2 | markdown, word |
| `Round Provenance` sheet — `A6`, `A7`, `A8` are the three rewritten paragraphs, one row each. No row added | 6 | +3 / −3 | excel |
| The note itself, re-wrapped across the PDF column — three paragraphs of 616, 635 and 480 characters become three of 858, 1,018 and 1,958, all on pages 24–25 | 68 | +47 / −21 | pdf |
| The new page's furniture — the longer note pushes the notes that follow it onto a page 25: one `@@PAGE` marker, one CONFIDENTIAL footer band, one `Page 25` line, one blank line | 4 | +4 / −0 | pdf |
| `Item`/`Value` extraction rows — none; no table gained or lost a row | 0 | +0 / −0 | — |

**82 lines, zero unexplained.**

### What happened

Through 1.6.3 `renderers/_round_provenance` carried the CY 2026 CDE
certification deadline as **`2026-08-31`**, and the note said, in capitals
and in all four formats:

> *"Neither route is still open: the AMIS window closed on August 31, 2026
> … An organization that did neither CANNOT APPLY IN CY 2026."*

**The NOAA says September 22.** Federal Register document **2026-18883** —
the document the package already cited by number, for the $5 billion and for
the 10 Nov application deadline — sets the CDE Certification Application
deadline at **11:59 p.m. ET on September 22, 2026** in its Table 1. From
16 Sep, the day 1.6.3 shipped, until 22 Sep, the package told eligible
applicants they were excluded from a window that was still open.

**Where the date came from, confirmed rather than guessed.** The CDFI Fund's
12 Aug 2026 pre-announcement, `cdfifund.gov/news/738` — the page this project
cites for the $5 billion — says *"by 11:59 p.m. Eastern Time on August 31,
2026"*. The NOAA superseded it on publication. The 1.6.2 and 1.6.3 cycles
opened the NOAA three times and each time read exactly the field they went
in for: that it exists, that it is $5 billion, that applications close 10 Nov.
Nobody re-read Table 1.

**Why every gate was green.** `tests/test_round_provenance.py` asserted the
literal `"August 31, 2026"` against a note that rendered the same literal from
the same constant — a check that shares its source's error confirms the error.
And `HARD_EXTERNAL_DEADLINES` carried two of Table 1's ten rows, so the gate
that binds the tuple to the note could only ever ask about those two: the
Application Registration deadline of **6 Oct 2026** — miss it and AMIS will
not accept the application at all — was in no part of the rendered note, and
nothing could say so.

### Table 1, re-retrieved

Retrieved 2026-09-16 with `curl` from the Federal Register's raw-text endpoint
(the `raw_text_url` field of
`https://www.federalregister.gov/api/v1/documents/2026-18883.json`), SHA-256
`72b89b421cbc9bbbfaf6be00e8ffcb98ae310d5c3bdca871627876dc3c2aabdd` over the
73,488-byte file; lines 33–69 are carried byte for byte in
`tests/noaa_2026_18883_table_1.txt`.

| Table 1 row (the instrument's words) | Date | Time (ET) | Method |
|---|---|---|---|
| Community Development Entity (CDE) Certification Application deadline | September 22, 2026 | 11:59 p.m. | Electronically via AMIS |
| Request to modify CDE certification service area | September 22, 2026 | 11:59 p.m. | Electronically via AMIS |
| Subsidiary CDE Certification Application for meeting Qualified Equity Investment (QEI) issuance thresholds | September 22, 2026 | 11:59 p.m. | Electronically via AMIS |
| CY 2026 Allocation Application Registration | October 6, 2026 | 5:00 p.m. | Electronically via AMIS |
| Amendment request to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance thresholds | November 3, 2026 | 11:59 p.m. | Electronically via AMIS |
| Amendment request to remove a Controlling Entity from Allocation Agreement(s) | November 3, 2026 | 11:59 p.m. | Electronically via AMIS |
| Last day to contact CDFI Fund staff | November 6, 2026 | 5:00 p.m. | Electronically via AMIS |
| CY 2026 Allocation Application deadline (including required Attachments) | November 10, 2026 | 5:00 p.m. | Electronically via AMIS |
| QEI Issuance and Qualified Low Income Community Investments (QLICIs) requirements deadline | January 7, 2027 | 11:59 p.m. | Not Applicable |
| Report QEIs and certify QLICIs deadline | January 14, 2027 | 11:59 p.m. | Electronically via AMIS |

The eligibility rule, section III.A.1, verbatim: *"the CDFI Fund will only
consider an Applicant as eligible for an NMTC Allocation in this round if (a)
the Applicant is certified as a CDE as of the Federal Register publication
date of the NOAA; or (b) the Applicant submits an application for
certification as a CDE through AMIS by the deadline in Table 1."*

**The two January 2027 rows are not post-award obligations.** Section
III.A.6(a) makes them ELIGIBILITY conditions on a CY 2026 applicant that is a
prior Allocatee (CY 2020 through CY 2024-2025 rounds): finalize the Table 2
share of prior-round QEIs and make the QLICIs by 7 Jan 2027, report and
certify them in AMIS by 14 Jan 2027, or the CY 2026 application is
ineligible. `NOAA_TABLE_1.audience` records this as `"prior allocatee"` for
those two rows and for the three Subsidiary-CDE / Allocation-Agreement rows;
the other five are `"applicant"`.

**No deadline lives outside Table 1.** The body text carries three other
dates, none of them a deadline: *December 28, 2004* (the IRS's final
regulations at 26 CFR 1.45D-1), *January 4, 2020* (Internal Revenue Bulletin
2020-1), and *January 30, 2025* (the start of a look-back window for a
reporting-deadline scoring penalty). This sentence said "one other date"
until the hostile audit re-read the document; re-verified in the fix round
against the same 73,488-byte raw text, SHA-256 `72b89b42…2aabdd`.

### F1 — Table 1 is CARRIED, not cited

`NOAA_TABLE_1` holds every row as a `NoaaDeadline(iso, time_text,
description, submission_method, audience)`, in the instrument's order, with
the instrument's own descriptions. The two deadlines the note names by role
are now LOOKUPS into it (`APPLICATION_DEADLINE = APPLICATION_DEADLINE_ROW.iso`,
`AMIS_CDE_CERTIFICATION_DEADLINE = CDE_CERTIFICATION_ROW.iso`), not second
copies of a date.

`HARD_EXTERNAL_DEADLINES` is **derived** by filtering the table to the filing
window — every row on or before the application deadline, eight rows. Its
docstring's reasoning survives (it holds deadlines a CDE can still miss, and
`next_hard_deadline` schedules the re-check against it) and gains one
paragraph on the derivation. The `(iso, text, what)` shape is unchanged.
**`next_hard_deadline` is not unchanged, and this entry said it was** until
the hostile audit refuted it: with two rows it answered 10 Nov on every day
from 1 Sep; with eight it answers 22 Sep, then 6 Oct, 3 Nov and 6 Nov — a
different answer on **52 of the 56 days** from 16 Sep to 10 Nov 2026,
measured in the fix round. That divergence *is* the fix: the function now
sees the deadlines a CDE can actually miss. What is unchanged is the `None`
case — the day after 10 Nov both versions return `None`, which is what
`test_the_deadline_lookup_is_eastern_time_too` requires. The January rows are
deadlines a prior Allocatee can miss, but not by anything it does while
applying — after 10 Nov nothing in this package can help — so they do not
extend the filing window.

### F2 — paragraphs 2, 3 and 4 are COMPUTED, and here they are

`round_provenance_paragraphs(today=None)` and `round_provenance_note(today=
None)` take the Eastern date, defaulting to `_eastern_today()` — the same
clock `next_hard_deadline` reads, for the same reason. Whether a Table 1 row
is still ahead is decided per row, day-level, the deadline day itself
counting as ahead, which is the rule `next_hard_deadline` already applied.

**¶2, as 1.6.3 rendered it:**

> THE CY 2026 CDE CERTIFICATION CUTOFFS ARE SETTLED AND ONE OF THEM HAS
> ALREADY CLOSED. To be eligible to apply in CY 2026 an organization had
> EITHER to already be a certified CDE as of the NOAA's Federal Register
> publication date, September 15, 2026, OR to have submitted its CDE
> Certification Application through AMIS by 11:59 p.m. ET on August 31, 2026.
> Neither route is still open: the AMIS window closed on August 31, 2026, and
> the as-of date the NOAA sets, September 15, 2026, has arrived. An
> organization that did neither CANNOT APPLY IN CY 2026. There is no late
> filing; its next opportunity is a future round.

**¶2, as 1.6.4 renders it on 16 Sep 2026** (on 23 Sep the middle sentence
reads *"the AMIS route has CLOSED: the window shut at 11:59 p.m. ET on
September 22, 2026, and the as-of date, September 15, 2026, has passed"*):

> THE CY 2026 CDE CERTIFICATION RULE HAS TWO ROUTES, AND THE SECOND HAS A DATE
> IN TABLE 1 OF THE NOAA. To be eligible to apply in CY 2026 an organization
> must EITHER already be a certified CDE as of the NOAA's Federal Register
> publication date, September 15, 2026, OR submit its CDE Certification
> Application through AMIS by 11:59 p.m. ET on September 22, 2026. As of
> September 16, 2026 the AMIS route is STILL AHEAD: an organization that is
> not yet a certified CDE can still meet the rule by submitting its CDE
> Certification Application through AMIS by 11:59 p.m. ET on September 22,
> 2026. The NOAA adds that the CDFI Fund will not provide allocation authority
> to an Applicant that is not certified as a CDE. An organization that does
> neither CANNOT APPLY IN CY 2026. There is no late filing; its next
> opportunity is a future round.

**¶3, as 1.6.3 rendered it** — two Table 1 actions with two dates, put on one
date that was neither:

> AND IF YOU ARE A PRIOR ALLOCATEE, A THIRD OBLIGATION FELL ON THE SAME
> CLOSED DATE: any prior Allocatee that required action by the CDFI Fund —
> certifying a Subsidiary entity as a CDE, or adding a Subsidiary CDE to an
> Allocation Agreement — in order to meet the Qualified Equity Investment
> (QEI) issuance thresholds published in the CY 2026 NOAA had to submit a CDE
> Certification Application for its Subsidiary CDE(s) through AMIS by 11:59
> p.m. ET on August 31, 2026. That date has passed. The QEI issuance
> thresholds themselves are in the NOAA, Federal Register document
> 2026-18883; this tool neither computes them nor reproduces them.

**¶3, as 1.6.4 renders it on 16 Sep 2026:**

> AND IF YOU ARE A PRIOR ALLOCATEE, TABLE 1 BINDS YOU ON DATES OF ITS OWN: any
> prior Allocatee that requires action by the CDFI Fund in order to meet the
> Qualified Equity Investment (QEI) issuance thresholds published in the CY
> 2026 NOAA must submit a CDE Certification Application for its Subsidiary
> CDE(s) through AMIS by 11:59 p.m. ET on September 22, 2026, and any
> Allocation Agreement amendment request to add Subsidiary CDEs by 11:59 p.m.
> ET on November 3, 2026. As of September 16, 2026 both of those dates are
> still ahead. The thresholds are eligibility conditions with their own
> deadlines, both after the application deadline: the Table 2 share of prior-
> round QEIs must be finalized, and the required share of them used to make
> QLICIs, by 11:59 p.m. ET on January 7, 2027, and those QEIs reported and
> QLICIs certified in AMIS by 11:59 p.m. ET on January 14, 2027. The QEI
> issuance thresholds themselves are in Table 2 of the NOAA, Federal Register
> document 2026-18883; this tool neither computes them nor reproduces them.

**¶4, as 1.6.3 rendered it** — a typed sentence that was true on no day; on
the day it shipped, eight of Table 1's ten rows were still ahead:

> THE ONLY CY 2026 DEADLINE YOU CAN STILL MISS IS THE APPLICATION DEADLINE:
> 5:00 p.m. ET on November 10, 2026. Every other CY 2026 date named above is
> already determined. It is set by the NOAA, it is not a figure this tool
> computes, and nothing in this document moves it. Provenance: the CY 2026
> NOAA is Federal Register document 2026-18883, filed September 14, 2026 and
> published September 15, 2026; the absence of CY 2026 Application Materials
> was confirmed on September 14, 2026.

**¶4, as 1.6.4 renders it on 16 Sep 2026** — the whole table, in the
instrument's order; a row that passes moves to the *Already passed* list
rather than disappearing:

> THE CY 2026 DEADLINES STILL AHEAD, COMPUTED FROM TABLE 1 OF THE NOAA AGAINST
> THE EASTERN DATE THIS DOCUMENT WAS GENERATED, September 16, 2026: 10 of the
> 10 deadlines in Table 1 are still ahead — Community Development Entity (CDE)
> Certification Application deadline — 11:59 p.m. ET on September 22, 2026
> (Electronically via AMIS); Request to modify CDE certification service area
> — 11:59 p.m. ET on September 22, 2026 (Electronically via AMIS); Subsidiary
> CDE Certification Application for meeting Qualified Equity Investment (QEI)
> issuance thresholds — 11:59 p.m. ET on September 22, 2026 (Electronically
> via AMIS) [prior Allocatees]; CY 2026 Allocation Application Registration —
> 5:00 p.m. ET on October 6, 2026 (Electronically via AMIS); Amendment request
> to add Subsidiary CDEs to Allocation Agreements for meeting QEI issuance
> thresholds — 11:59 p.m. ET on November 3, 2026 (Electronically via AMIS)
> [prior Allocatees]; Amendment request to remove a Controlling Entity from
> Allocation Agreement(s) — 11:59 p.m. ET on November 3, 2026 (Electronically
> via AMIS) [prior Allocatees]; Last day to contact CDFI Fund staff — 5:00
> p.m. ET on November 6, 2026 (Electronically via AMIS); CY 2026 Allocation
> Application deadline (including required Attachments) — 5:00 p.m. ET on
> November 10, 2026 (Electronically via AMIS); QEI Issuance and Qualified Low
> Income Community Investments (QLICIs) requirements deadline — 11:59 p.m. ET
> on January 7, 2027 (Not Applicable) [prior Allocatees]; Report QEIs and
> certify QLICIs deadline — 11:59 p.m. ET on January 14, 2027 (Electronically
> via AMIS) [prior Allocatees]. Already passed: none. Every one of these dates
> is set by the NOAA, none is a figure this tool computes, and nothing in this
> document moves them. Provenance: the CY 2026 NOAA is Federal Register
> document 2026-18883, filed September 14, 2026 and published September 15,
> 2026; the absence of CY 2026 Application Materials was confirmed on
> September 16, 2026.

Two sentences a reader might expect are deliberately absent. "The only
deadline you can still miss" is gone rather than re-derived: on most days of
the round more than one is ahead, and a sentence that is true on one day a
year is worse than none. And the 1.6.2 sentence *"the as-of date the NOAA
sets has arrived"* survives only in the CLOSED branch, where it is doing
work; while the AMIS route is ahead the rule is stated as a rule.

### F3 — the gate, and what it was seen to fail on

`tests/test_noaa_table_1.py` (17 tests, new module) asserts, as a pure
function of `today` so it can be run at frozen dates:

1. `NOAA_TABLE_1` equals Table 1 **as the Federal Register prints it** — the
   carried excerpt is parsed and compared row by row, all four fields.
2. Every `Month D, YYYY` date the note renders is a Table 1 date or one of
   the note's own as-of dates (publication, filing, verification,
   generation); no ISO date reaches the prose.
3. Every Table 1 row still ahead of `today` is named — description, time and
   date — in the part of ¶4 that says it is still ahead, and no passed row is
   named there. **This is the direction the 1.6.3 suite was blind to.**
4. **Fails closed**: when no filing deadline is ahead, the gate reports a
   closed round rather than passing on an empty list.
5. The note **moves** across the certification boundary, with the generation
   date masked before comparing — and, since the fix round, **in the right
   direction**: STILL AHEAD on 21 Sep, CLOSED on 23 Sep.
6. **(Fix round, R1.)** ¶2's status words, ¶3's three-way status, ¶4's "N of
   the M" count and every row's prior-Allocatee tag are asserted against the
   predicate — computed in the test from the row's date — on the live Eastern
   date and at the five frozen dates. See *The hostile audit* below for why.
7. **(Fix round, R5.)** Direction 2 selects on the **year**: every year the
   note mentions must be a round label, the document number, or a date in a
   spelling the gate can parse that normalises to an allowed date; an
   unparseable spelling fails closed. As first written it read `Month D,
   YYYY` only, and *" Also due 31 Aug 2026."* walked past it.

The live gate runs on the real Eastern date and at five frozen dates on
either side of every boundary. Each mutation below was run against the tree
and then reverted; the counts are what `pytest tests/test_noaa_table_1.py
tests/test_round_provenance.py tests/test_pinned_constants.py::
test_pinned_constants_render_verbatim tests/test_rendered_output_baseline.py::
test_the_rendered_output_matches_the_reviewed_baseline` reported (38
selected; 37 passed, 1 skipped on the unmutated tree):

| Mutation | What was changed | Result | What reddened |
|---|---|---|---|
| M1 | `CDE_CERTIFICATION_ROW` back to `2026-08-31` | **8 failed** | the Federal Register comparison; the boundary-move test (with the row on 31 Aug, ¶2 reads the same on 21 and 23 Sep); the typed-date control (the mutated date is now *in* the table, so the control's foreign date is no longer foreign — the control's own premise failing, which is the correct red); the `AMIS_CDE_CERTIFICATION_DEADLINE_TEXT` and `CDE_CERTIFICATION_ROW` pins; all four rendered baselines. **This row first said the ascending-order check reddened. It did not** — the row is first in the tuple, so 31 Aug before 22 Sep is still ascending; `test_table_1_dates_are_iso_and_ascending` PASSED under M1. The eight was right and one of the names was wrong; re-run against `406d17f` in the fix round and corrected |
| M2 | the 6 Oct Application Registration row deleted from `NOAA_TABLE_1` | **7 failed** | the Federal Register comparison (nine rows against ten); the filing-window derivation; the `APPLICATION_REGISTRATION_ROW` and `NOAA_TABLE_1` pins; all four baselines |
| M3 | `" Also due August 31, 2026."` typed into ¶4 with the table correct | **10 failed** | the live gate and all five frozen-date gates, each reporting *"the note renders 'August 31, 2026', which is not a Table 1 date and not one of the note's own as-of dates. A typed date."*; all four baselines |
| M4 | `_eastern_today()` frozen to `2026-11-11` (plugin, whole module) | **1 failed, 16 passed** | the live gate alone, with *"every filing deadline in Table 1 is behind 2026-11-11: the note describes a CLOSED round and must be rewritten, not rendered"* — the two January rows are still ahead on that day and are named, so a gate that only asked "is everything ahead named?" would have passed |
| M5 | `_is_ahead` forced to return `True` — ¶2–¶4 typed again, dates correct | **6 failed** (of 17 in the new module) | the three frozen-date gates past 22 Sep; the boundary test; the per-row ahead/passed test; the default-clock test |

**M5 found a weakness in this release's own first cut.** With the generation
date rendered into the prose, "21 Sep and 23 Sep differ" was satisfied by the
date stamp alone: the unmasked boundary test stayed green under M5 and only
the per-row gates caught it. The boundary test now masks `As of <today>`
before comparing, and the table above is from the run after that change.

### F4 — the horizon is a cadence, and the gate that coupled it to the calendar is deleted

As first cut, this section read *"`RECHECK_AFTER` is `2026-09-21` … a
five-day horizon, and the suite goes red on 22 Sep by design. That is the rule
working, not a defect."* **It was a defect.** The hostile audit enumerated the
four horizon rules — `today ≤ RECHECK_AFTER`, `RECHECK_AFTER > LAST_VERIFIED`,
`RECHECK_AFTER − LAST_VERIFIED ≤ 180`, and
`test_the_horizon_lands_before_the_deadline_it_watches`'s
`RECHECK_AFTER < next_hard_deadline(today)` — and found them **mutually
unsatisfiable on five days**:

```
2026-09-22  IMPOSSIBLE (RA must be >= today and < next deadline = today)
2026-10-06  IMPOSSIBLE
2026-11-03  IMPOSSIBLE
2026-11-06  IMPOSSIBLE
2026-11-10  IMPOSSIBLE
2026-11-11  FAILS CLOSED (None)
```

Reproduced in the fix round with the same enumeration. On each of those days
no assignment of the two constants made the suite green, and every green
window between them ended in a bump that moved `LAST_VERIFIED` across a
boundary — which changes the frozen note, which regenerates four baselines,
`invariant_allowlist.txt` and the `ROUND_STATUS_CLAIMS` registry. Five
routine regens before 10 November is a regen nobody reads. And the question
the expiry exists to ask — has the CY 2026 Application published? — has
nothing to do with any of those five days.

The gate had fused two questions. **"Has a human re-checked recently?"** is a
cadence and belongs in CI: `RECHECK_AFTER` is now **derived**,
`LAST_VERIFIED + RECHECK_CADENCE_DAYS`, with `RECHECK_CADENCE_DAYS = 30` — a
judgement, the order of magnitude at which "nobody has looked" becomes the
defect `tests/test_round_provenance.py`'s header describes; the repo records
no other basis, and the 180-day ceiling still bounds it. It does not read
`NOAA_TABLE_1`. **"Has a deadline passed?"** is content: ¶2–¶4 compute and
render it on every generation and `tests/test_noaa_table_1` binds the words
to the table, live. `test_the_horizon_lands_before_the_deadline_it_watches`
is **deleted, not replaced with a warning**. Its `None` half — every filing
deadline behind the Eastern date means the note describes a closed round and
must be rewritten — is kept exactly as built, as `test_the_round_is_not_over`.

Re-enumerated after the change, 16 Sep – 12 Nov 2026: **zero IMPOSSIBLE
days**; 11 Nov and after fail closed on `None`, by design.

Consumers of `RECHECK_AFTER` enumerated before the change: the three horizon
gates in `test_round_provenance.py`, one docstring in
`test_round_status_consistency.py` (which named a stale date, `2026-10-05`,
and now names the derivation), and the module's own prose. Nothing renders
it. **F8 folded in:** `test_the_round_claim_has_not_expired` read the runner's
local `date.today()` while every sibling read Eastern, so on a UTC runner it
fired at 20:00 ET the evening before; it reads `_eastern_date()` now, and
`test_the_expiry_gate_reads_the_eastern_date_and_not_the_local_one` forces
the two clocks apart and proves which one it obeys.

### F5 — the fixtures render the note as of `LAST_VERIFIED`

A computed note is a note that changes on the morning after every deadline.
Three gates compare rendered documents to reviewed fixtures and would have
gone red on 23 Sep, 7 Oct, 4 Nov, 7 Nov and 11 Nov with nothing in the
package having changed: the rendered baseline, the invariant-output allowlist
and the attribution allowlist. They ask questions about the document, not the
calendar, so `tests/conftest.provenance_note_as_verified()` renders the note
inside them as of `LAST_VERIFIED` — the one day its facts are known true —
and `tests/regen_rendered_baseline.py` now goes through the same
`_render_projections` the gate uses, so a regen cannot write a baseline the
gate could never match. `test_the_round_provenance_note_is_projected_as_of_
its_verification_date` proves the freeze holds against an outer patch to
either side of 22 Sep and is not a normalisation that erased the claim.

**Fix round, R4.** That test's date assertion read `f"GENERATED, {verified}"
in … or verified in before[fmt]`, and the second disjunct was satisfied by
¶4's *"was confirmed on September 16, 2026"* — the verification date, which
renders whatever the freeze points at. With `provenance_note_as_verified`
frozen to `2026-01-01` (mutation MC) the test passed; with the disjunct
removed it fails. The disjunct is out; the stamp is matched with whitespace
collapsed because the PDF re-wraps the note across its column. Its docstring
also said the projection *"as of a day past the last filing deadline must
differ from the projected one"*; the assertion compares two direct renders of
`round_provenance_note()` and never touches the projection, and the docstring
now says that.

**The live gates do not use it.** `tests/test_noaa_table_1` and
`tests/test_round_provenance` read the real Eastern date on purpose.

The same reason puts one sentence in BOTH branches of ¶2 word for word —
*"The NOAA adds that the CDFI Fund will not provide allocation authority to
an Applicant that is not certified as a CDE."* It is true on both sides of
the deadline, and `test_attributed_claims` rules attributions by exact clause,
so a sentence rendered only while the route is ahead would leave a dead
allowlist entry behind on 23 Sep.

### The hostile audit, and the fix round

The 1.6.4 tip (`406d17f`) went to a hostile audit before tagging and came back
NO-GO. **The rendered note was correct on every date tested.** What was
missing was the gate that keeps it that way, and what was broken was the
schedule the horizon gate imposed. Everything in this section was fixed on
the same branch before the tag; nothing above this line in the entry
describes a state that shipped.

**F1 — the status words had no live gate.** Four renderer mutations, each
run against `tests/test_noaa_table_1.py`, `tests/test_round_provenance.py`
and `tests/test_round_status_consistency.py` with every fixture-backed module
deselected:

| Mutation | What was changed | Before the fix round | After |
|---|---|---|---|
| MA | `if _is_ahead` → `if not _is_ahead` in `_certification_paragraph` — the 1.6.2 blocker verbatim in shape, date corrected: *"As of September 16, 2026 the AMIS route has CLOSED"* | **90 passed, 1 skipped** | **7 failed** (`test_noaa_table_1`: the live gate, the five frozen dates, the boundary-move test) |
| MB | `len(ahead) - 1` in ¶4 — *"9 of the 10 … are still ahead"* above a list of ten | 90 passed | **6 failed** |
| MD | ¶3's branch inverted | 90 passed | **6 failed** |
| MG | the `[prior Allocatees]` tag dropped from `_row_item` | 90 passed | **6 failed** |
| MI | `" Also due 31 Aug 2026."` appended to ¶4 | 90 passed | **6 failed** |

Before the fix round every one of those reddened only the rendered baselines
and the invariant allowlist — fixtures that a routine regen rewrites.
`_note_problems` checked ¶4's *lists* and never ¶2, never ¶3, never the
count; `test_the_note_moves_across_the_certification_deadline` asserted the
two sides *differ*, and an inverted branch differs. Now `_note_problems`
holds the predicate — computed in the test from the row's ISO date, not read
back from `_is_ahead` — and a fixture of the status wording, and asserts
their agreement on the live Eastern date and at five frozen dates
(directions 3–6 in the module's header). The boundary test asserts which way
the paragraph moved. Five controls, one per direction, show each fire inside
the suite. The gate does not re-implement the paragraph; a gate that did
would share its blind spot.

**F3 — the horizon rules were unsatisfiable.** See F4 above, rewritten.
Mutations that prove the replacement: MH, `RECHECK_AFTER` typed back to a
literal — `test_the_horizon_is_the_verification_plus_the_cadence` **1
failed**; MJ, `RECHECK_CADENCE_DAYS = 200` — that test and the 180-day
ceiling, **2 failed**; MK, the expiry gate's `_eastern_date()` reverted to
`_dt.date.today()` —
`test_the_expiry_gate_reads_the_eastern_date_and_not_the_local_one` **1
failed**.

**F2 — three false statements about gates**, each corrected in place above:
the M1 row's *"ascending-order check"* (it passed; the eighth red was the
boundary-move test); *"one other date"* (three); the projection test's
docstring (*"must differ from the projected one"* — it compares two direct
renders). And the refuted *"`next_hard_deadline` is unchanged"* (52 of 56
days differ; the `None` case is what is unchanged).

**F4 — `assert A or B`.** The projection test's second disjunct is out; see
F5 above. Mutation MC (the freeze pointed at `2026-01-01`): **1 passed**
before, **1 failed** after.

**F6 — the one-spelling gate.** Direction 1 now selects on the year; see
F3's list above. Seven spellings are parametrised in
`test_a_typed_date_in_any_spelling_is_caught`: five normalise to 31 Aug 2026
and are refused for that; *"August 31st, 2026"* and *"in 2026"* are refused
because the gate cannot parse them and says so. To make the whole note
accountable, ¶0's three typed history dates — *19 Nov 2024, 29 Jan 2025,
23 Dec 2025* — are `CITED_ROUND_TIMELINE` now, ISO, rendered through
`_short_date` byte-for-byte as before, and pinned by hand (the sweep cannot
see a derived spelling).

**Cleared, and closed:** `ACS_VINTAGE`. The auditor downloaded
`NMTC_LIC_Eligibility_Dataset_9_3_2026.xlsx` (10,290,864 bytes, SHA-256
`e99f5114…d2ae0`); its NOTES sheet says *"based on 2016-2020 ACS data"* and
its distress columns are O and P. Both constants hold. The "vintage question
is open" sentence below is superseded by this one.

**Hunted for and not found — the unknown unknown.** The audit's framing was
"gates on a note"; the question it did not ask was whether any *other*
surface carries a status claim guarded only by regenerating fixtures. Swept:
every clock read in `nmtcapp/` and `streamlit_app/` outside
`_round_provenance` is a *Prepared/Generated* stamp or `impact_adapter`'s
loan-maturity input (`today.year + 7`); nothing else renders a claim computed
against the date. Every typed round-status sentence — the Q25 basis note's,
the two question modules' docstrings, `streamlit_app/utils.py`'s — is
selected on its subject by `test_round_status_consistency` over the four
projections, the package source and `streamlit_app/`, and bound to the two
booleans, whose staleness the cadence bounds. The readiness banner and the
distress labels are claims about documents, not dates, pinned by hand in
`pinned_constants.txt` (a fixture nobody regenerates by script). F1's shape
is confined to the provenance note. One stale citation noticed and left:
the `ACS_VINTAGE` and `_ELIGIBILITY_SOURCE` pin rows name the old `.xlsb`
filename; the claim they pin is true.

**Carried, with dates:**

* **The two-path seam, due before 2026-11-11.** From 11 Nov 2026 to 14 Jan
  2027 ¶4 will say *"2 of the 10 deadlines in Table 1 are still ahead"* (the
  January prior-Allocatee rows) while `next_hard_deadline()` returns `None`
  and both fail-closed gates report a closed round. Not wrong today; the
  note must be rewritten for that window before it arrives. Recorded in
  `_note_problems` beside the fail-closed check.
* **`release.yml`'s `test-wheel` job — F7 — checked and not reproduced.**
  The audit read it as testing the checkout rather than the wheel. Probed
  with the job's exact shape: `import nmtcapp` resolves to site-packages.
  The record is in `release.yml` beside `FLOOR`.
* **The Streamlit app is behind a sign-in.** `curl` → 303 →
  `share.streamlit.io/-/auth/app` → `/-/login`; `/healthz` 200. A CDE
  following the README link today gets a Streamlit sign-in. Whether by
  setting or by outage needs a browser session; not this release.

### What this release deliberately does not change

Everything below is real, recorded in the 1.6.3 settle-read finding, and
**not this release**: a scoped patch that corrects a false federal fact does
not widen. Appendix D's `Cost per Job` TOTALS denominator
(`tables/impact_table.py:81`); the four undisclosed Excel rate assumptions;
the deal-economics basis shift; the alphabetical "primary geographic
targets"; the persistent-poverty `None`-as-No aggregate; the Q25(b)(i)
additivity gap; the literal `**` leaks; the dead markdown TOC anchors; the
"33-column" claim; the Excel autofilter ranges; the docs-site defects.
`RECHECK_ITEMS` still names CY 2024-2025 figures and the note still says so;
the CY 2026 Application Materials remain unpublished as of 2026-09-16.

`ACS_VINTAGE` was checked against this release's own scope and left alone:
the file the package downloads is `NMTC_LIC_Eligibility_Dataset_9_3_2026
.xlsx`. The vintage question was open in the finding; the hostile audit
closed it (see above).

### Bookkeeping

* `pyproject.toml` — `version = "1.6.4"`; `CITATION.cff` 1.6.4, released
  2026-09-16; `streamlit_app/requirements.txt` pin 1.6.4.
* The suite collects **1,880** (was 1,848): 29 in `tests/test_noaa_table_1.py`
  (17 at the build round, 12 in the fix round), 1 in
  `tests/test_rendered_output_baseline.py`, and a net 2 in
  `tests/test_round_provenance.py` (one gate deleted, three added). README,
  CONTRIBUTING and the landing page state 1,880;
  `tests/test_test_count_claims` derives it.
* `CLAIMED_NEW_TEST_MODULES` 33 → 34.
* `tests/pinned_constants.txt`: the three round-provenance rows re-sourced to
  Table 1 (the AMIS row records that it pinned 31 Aug through 1.6.3); eleven
  rows added — `NOAA_TABLE_1` pinned on the 6 Oct row the 1.6.3 note lacked,
  and each of the ten row constants pinned on its rendered item; `_AMIS`
  waived. Fix round: `CITED_ROUND_TIMELINE` pinned by hand on its derived
  spelling. 279 constants are swept.
* `tests/test_round_status_consistency.py`: 19 dead keys removed, 29 added
  (114 keys; 4 non-claim reasons removed, 7 added). Re-derived: 114 distinct
  selected segments, 26 with claims, 88 asserting nothing; 187 occurrences;
  13,285 corpus segments. Floors unchanged. Fix round: the ¶0 source-template
  key re-spelled for the three `{}` the timeline constants put in it; its
  docstring no longer names a horizon date.
* `tests/fund_attribution_allowlist.txt`: the `_round_provenance` module
  docstring row re-keyed (fix round) for the rewritten horizon section.
* `tests/invariant_allowlist.txt`: 20 dead 1.6.2 lines removed, 52 added
  under one 1.6.4 justification. `tests/attribution_allowlist.txt`: the 1.6.2
  ¶3 entry replaced by three cited to Table 1 and section III.A.
  `tests/fund_attribution_allowlist.txt`: the `_round_provenance` docstring
  entry re-keyed.
* `release.yml` — `FLOOR` re-derived from a real sdist build at the build
  round (900) and again in the fix round (**910**: 1,879 collected under
  `-m "not wheel"`, 57 skipped, 1,822 executed, run from a directory with no
  `nmtcapp/` with `import nmtcapp` resolving to site-packages); see the
  block above it.

---

## [1.6.3] — 2026-09-15

**PATCH. ONE FALSE SENTENCE AND ONE GATE.** No score formula, weight, band,
threshold or grade moves, and no score moves. The only rendered text that
changes is the last sentence of the Question 25 basis note, on all four
formats.

> **6 insertions, 5 deletions** in `tests/rendered_baseline/`, measured
> `e4a415e`..`8dcb008`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Pinned at 1.6.4 from `HEAD` to the commit that ended this release's
> movement, the way 1.6.2's claim was pinned to `e4a415e` when 1.6.3 moved the
> baselines after it. Re-derived at the pin:
> `git diff --numstat e4a415e 8dcb008 -- tests/rendered_baseline/` gives 6
> insertions and 5 deletions, unchanged.)*

### What happened

1.6.2 was the release that corrected this package's round provenance. It
rewrote `renderers/_round_provenance` to say the CY 2026 **NOAA is published**
— Federal Register document **2026-18883**, publication date **15 Sep 2026** —
while the CY 2026 **Allocation Application is not**.

It left the opposite sentence live in a **different module**. The last sentence
of `renderers/_question_25.Q25_BASIS_TEXT` still read:

> *"(The **CY 2026 NOAA** is not yet published.)"*

and in every format that sentence reaches the reader **before** the note that
corrects it. Measured against the published 1.6.2 wheel:

| format | the stale sentence | its own correction |
|---|---|---|
| PDF | page 8 of 27 | page 26 of 27 |
| Excel | `Q25 Basis Note`!A9 | `Round Provenance`!A4 |
| Word | table 7 of 17, row 8 | paragraph 149 of 149 |
| Markdown | line 130 of 445 | line 443 of 445 |

And `Round Provenance`!A2 claimed jurisdiction over exactly the sheet that
contradicted it — *"This applies to every round-specific citation in this
workbook, including the 'Q25 Basis Note' sheet."* It did not.

A CDE working Section B, which is where the basis note lives and where it is
meant to be read, reached the stale sentence 18 pages, 3 sheets or 313 lines
before its correction and had no reason to keep going. The only conclusion
available to that reader is *no round is open, there is no deadline yet*. The
CY 2026 deadline is **5:00 p.m. ET on 10 Nov 2026** — 56 days after that
document's own `Prepared:` date.

Every gate stayed green. `tests/test_round_provenance.py` reads the note
`_round_provenance` renders and nothing else, so a round-status sentence in
another module was outside every scanner in the package. **A fact with copies,
one copy updated, and nothing looking at the rest** — the enumeration failure
of nmtc-mapper 0.6.0, in a new package.

### F1 — the sentence is REPLACED, not deleted

`renderers/_question_25.py:377-379`, the last sentence of `Q25_BASIS_TEXT`:

| | |
|---|---|
| **before** | `(The CY 2026 NOAA is not yet published.)` |
| **after** | `(Those area lists are the CY 2024-2025 Application's; the CY 2026 Allocation Application is not yet published.)` |

The parenthetical was doing real work. The sentence before it tells the CDE to
compute both shares *"against the Application's own area lists"*, and the
parenthetical says **which Application's**. That intent is still valid; what
changed on 15 Sep 2026 is that the **NOAA** published while the **Application**
did not. So the replacement keeps the intent, agrees with
`UPCOMING_APPLICATION_PUBLISHED` (`False`), and makes **no claim at all** about
the NOAA, whose status belongs to `_round_provenance` and to nothing else.

`_question_25.py`'s module docstring is deliberately untouched. Its *"the CY
2026 **Application** is not yet published"* is TRUE and stays — which is why
the gate below keys on **NOAA vs Application** rather than on the phrase "not
yet published", which would flag both.

### F2 — the gate: `tests/test_round_status_consistency.py`

`UPCOMING_NOAA_PUBLISHED` and `UPCOMING_APPLICATION_PUBLISHED` are a fact with
copies. This binds every copy to them, in two stages over one corpus.

**The build round shipped this gate with the defect it was written to remove,
and the fix round removed it.** The first selector was:

```python
_STATUS_TOKEN = re.compile(r"\b(?:published|publishes|publication)\b")
```

and a segment had to match it before it could be required to be classified.
`\bpublished\b` **cannot match inside `unpublished`** — `n` and `p` are both
word characters, so there is no boundary between them:

| matched | sentence |
|---|---|
| **False** | The CY 2026 NOAA remains **un**published. |
| True | (The CY 2026 NOAA is not yet published.) |

Same claim, same falsity, same surface; one word of spelling decided whether
the gate existed. **And the blind spot was occupied on the day it was written**
— four round-status sentences in shipped source said "unpublished" and the gate
reported nothing about any of them while reporting "32 selected".

**Selection is now on the SUBJECT, not on how the claim is spelled.** The
subject of the two constants is the upcoming round, the round has one name, and
that name is read from `rp.UPCOMING_ROUND` rather than typed. A segment that
names the round must be classified whatever it says about it. Widening a word
list would have bought one round; `released`, `issued`, `available` and `live`
are all next, and every version of the list fails **silently**, which is the
one property this gate exists to remove.

**Stage 1 — completeness, and it is the stage that catches the next one.**
Whitespace is normalised within each projection's own records (the corpus is
hard-wrapped; a raw-line scan misses most of the note, and a flat collapse
welds unrelated cells together), the text is segmented into sentences, and
every selected segment must appear in a module-level registry keyed on its
**exact text**. An unregistered segment FAILS, quoting itself. There are three
ways in:

1. the segment names `UPCOMING_ROUND` — the primary net, which consults nothing
   about the claim;
2. it names an instrument (NOAA / Allocation Application / Application
   Materials) and the corpus item containing it names the round — a docstring
   that says "CY 2026" in its first paragraph and "the NOAA" in its fourth is
   talking about the same round in both;
3. it names an instrument and carries status vocabulary, wherever it is — the
   context-free net, and the only one a spelling list feeds.

**Most registry entries are `()` — 79 of 104 — and that is the design.** They
name the round and assert nothing about publication. Every key is a sentence
about the live round that a human has read once, which is the price of
completeness and is the whole difference between this gate and the one it
replaces.

**The status vocabulary is not consulted for a segment that NAMES THE ROUND,
and it is the only thing that selects 20 of the 104.** Both halves matter and
the first fix round shipped only the first.

For a segment that names `UPCOMING_ROUND`, nothing about the wording is
consulted: it is selected by net 1, it has to be registered, and deleting a
word cannot turn a red into a green. Proved rather than asserted — mutation
**M9** deletes `unpublished` from the vocabulary, by restoring the build
round's exact word list, while a false sentence is live in a renderer, and the
gate **stays red**.

But **net 3 is a spelling net, and it is load-bearing.** A segment that names
an *instrument* but not the round, inside a corpus item that does not name the
round either, is selected **by spelling alone**. Measured on this tree by
partitioning `selected()` by the net that admitted each segment:

| | distinct segments |
|---|---|
| selected in total | **104** |
| reachable through net 1 — names the round | 63 |
| reachable **only** through net 2 — instrument, containing item names the round | 21 |
| reachable **only** through net 3 — **instrument + spelling** | **20** |

**And the 20 include this package's own authority module.** 13 of them are in
`renderers/_round_provenance`, 9 of those are f-string templates: that module
**derives** the round name from `UPCOMING_ROUND` instead of typing it — this
package's own mandated pattern — so `_python_literals` renders the
interpolation as `{}` and the round token is **gone** from the source segment.
Nets 1 and 2 are structurally blind to the module that defines the constants.

**What is true, and is the property to rely on: the list cannot be NARROWED
silently.** Deleting a word that carries a net-3-only segment kills that
segment's registry key and `test_every_registry_key_is_found_in_the_corpus`
goes red. Measured one alternative at a time: `publish\w*` kills 9 keys,
`\bopen\w*` 4, `publicat\w*` 2, `releas\w*` 1, `issu\w*` 1 — and
`\bavailab\w*` kills **none**, so that one can still be deleted today with
nothing going red. **The exposure is to NEW text**, and it is real: the
re-audit added *"The NOAA has not dropped."* and *"The Allocation Application
went out last week."* to this tree as a comment run, neither naming the round
and neither carrying vocabulary. **Re-run here on this tip rather than relayed,
and after F4 widened the backstop: 58 passed in the module and 1,846 in the
full suite, with both false sentences live in `renderers/_methodology`.** `out`
and `dropped` are two of the six words the module's own docstring names as the
next spellings.

**The corpus is wider, and nothing is excluded from it.**

* `_round_provenance.py` is **scanned**. The build round excluded it as "the
  authority", on the stated grounds that "its text still reaches this gate
  through all four rendered baselines" — false for the module's **docstring**,
  which renders nowhere and carried round-status prose.
* `streamlit_app/**/*.py` is **in**. It ships in the sdist and it carried a
  comment saying the round was *"not yet open"* on the day the round opened.
* `#` **comments are in**. A false comment is a false claim in shipped source.
  All five stale sentences F3 fixes are comments or docstrings, and three of
  the five are `#` comments — a syntactic class no scanner in this suite had
  ever read.

**Stage 2 — correctness.** Each registered claim's polarity is asserted against
the constant it is about. `("NOAA", False)` fails while `UPCOMING_NOAA_PUBLISHED`
is `True`. This is the assertion that would have gone red on 1.6.2's tree.

Anti-vacuity is asserted rather than assumed, because a scan that selects
nothing and a scan that finds no violations are the same green: the selection
floor, the corpus floor and the source-walk floor are all measured and written
down (**179 occurrences, 104 distinct segments, 79 modules, 13,177 corpus
sentences** on 15 Sep 2026); every registry key must still be found in the
corpus, so a dead entry fails; each of the four rendered formats must
contribute at least one **claim**, and the baselines, `nmtcapp/`,
`streamlit_app/` and `#` comments must each contribute at least one segment;
both subjects and both polarities must be represented; and the escape hatch
costs a written reason and may not match `_ASSERTION_SHAPE`, the sentence shape
of the defect itself — which was **also fixed**, because the build round's
version required the round word to touch the instrument word and so let
*"The CY 2026 **Application** is not yet published"* through, a spelling this
repository already uses.

**Eleven mutations were run against it and each one's command and red count is
in the 1.6.3 commit messages,** including four that the build round's gate
would have passed and two that fix round 2 added for the gates it added. A gate
never seen to fail is not evidence.

**It has been run on 3.9, 3.11 and 3.12, not reasoned about.** The module uses
`ast` and `tokenize` over string literals and comments, and PEP 701 changed
`JoinedStr` constant runs in 3.12; the build round had executed it on 3.10
only. **58 passed on each**, re-run after fix round 2's two new tests, and each
interpreter was confirmed to read the repository tree rather than an installed
copy — `SOURCE_ROOT` printed, and 179 selected / 104 distinct / 79 modules /
13,177 corpus sentences measured identically on all four. With the dead-entry
test, that means the selected set is byte-identical to the registry on every
interpreter.

What the gate cannot see is written into its docstring rather than left to be
discovered: it reads sentences, so a round-status claim expressed as a table
cell, a bare date or a number is invisible to it; a sentence assembled at run
time from pieces that individually name nothing is not in the corpus; the
baselines are a fresh render on every run but of **one fixture**; a segment
naming neither the round nor an instrument is outside all three nets, which is
the **subject** half of the residual hole, while the other half is a
**spelling** hole — the 20 net-3-only segments above, and any new sentence of
that shape whose status word nobody listed; this gate's selector and this
package's *"derive the round name, never type it"* rule are **mutually
hostile**, because consolidating a typed round name into `UPCOMING_ROUND`
moves that sentence out of net 1 and nothing goes red when it does; and it
proves the package agrees with itself, not that the package is right about the
world. That second thing is `test_the_round_claim_has_not_expired`, and
`RECHECK_AFTER` is still **2026-10-05**.

### F3 — four more false sentences, and one that was already true

The gate above, run for the first time over the wider corpus, selected five
stale round-status sentences that no scanner in this package had ever read.
Four are fixed; the fifth is history and is registered as such.

| file | before | after |
|---|---|---|
| `nmtcapp/renderers/_question_22.py` | *"a proxy for the **unpublished CY 2026 instrument**"* | *"a proxy for the CY 2026 **Allocation Application**, which is not yet published"* |
| `nmtcapp/renderers/excel_builder.py` | *"markdown, Word and PDF each stated that CY 2024-2025 is closed and awarded and that **CY 2026 is unpublished**"* | *"…each carried the round-provenance disclosure, whose wording is owned by `_round_provenance` and stated nowhere else"* |
| `streamlit_app/utils.py` | *"CY 2026 — announced 12 Aug 2026, **not yet open**"* | *"CY 2026 — its **NOAA published 15 Sep 2026**, applications due 10 Nov 2026"* |
| `streamlit_app/pages/2_Win_Alignment_Scorer.py` | *"about CY 2026 being announced on 12 Aug 2026 at $5 billion **and not open**"* | *"about CY 2026 **at all**"* |
| `nmtcapp/intelligence/recommendations.py` | *"about CY 2026 being announced **and not open**"* | *"about CY 2026 **at all**"* |

The last two were **not** in the audit's list. They are past-tense records of a
1.5.4 defect whose subordinate clause states the round's status as fact, and
that clause went false on 15 Sep 2026 when the round opened.

`_round_provenance.py:19`'s *"the CY 2026 Application is unpublished"* **was
already true** and is not rewritten — it agrees with
`UPCOMING_APPLICATION_PUBLISHED` (`False`). It was invisible, not wrong, and it
is now a registered claim that stage 2 adjudicates.

`_methodology.py:96`'s *"It said only that the CY 2026 NOAA was unpublished"*
is **true as history** — it reports what 1.5.0's one-sentence disclosure said —
and is registered `()` with that reason. Two more quotations of superseded
rendered text, in `_word_helpers.py` and `_round_provenance.py`, are registered
the same way. All three match `_ASSERTION_SHAPE`, so they are listed in a
capped, separately-tested `QUOTED_HISTORY`: the alternative was rewording a
historical record so it no longer quotes what it is a record of, which would
have made the suite green by making the documentation worse.

### F4 — one word list, two hand-typed copies, already diverged

`_STATUS_VOCABULARY` decides what gets selected; `_ASSERTION_SHAPE` is the hard
backstop on the `()` classification. Both need the same status words, both had
their own typed copy of them, and the copies had already come apart:

```
_STATUS_VOCABULARY : publish\w*|publicat\w*|releas\w*|issu\w*|\bopen\w*|\bavailab\w*
_ASSERTION_SHAPE   : publish\w*|publicat\w*|releas\w*|issu\w*|\bavailab\w*   <- no \bopen\w*
```

Measured: *"The CY 2026 Allocation Application is not yet open."* carries
vocabulary (**True**) and did **not** match the shape (**False**). It is
selected, so a human has to classify it — but it could be waved through as `()`
on a 60-character reason with **nothing behind it**. And *"not yet open"* is one
of the five false sentences F3 above removed from shipped source. (The five
are in five different modules, one each, as F3's own table above shows; only
one of them is in `streamlit_app/utils.py`, which is what this paragraph used
to say about all five.)

**Two hand-typed copies of one word list, in a repository whose doctrine is one
copy derived, is the finding; the missing word is the symptom.**
`_ASSERTION_SHAPE` now splices `_STATUS_VOCABULARY.pattern` in rather than
retyping it. That pattern is a top-level alternation, so it keeps its meaning
inside a `(?: )` group — which is why the direct derivation is enough and a
third named constant both regexes consume is not needed. The new
`test_the_assertion_shape_does_not_retype_the_status_vocabulary` asserts the
vocabulary's pattern is *in* the shape's, then walks every alternative in it,
builds a probe sentence from the stem and requires the shape to complete on it.

**Both of those assertions run on the COMPILED patterns, so what they detect is
that two copies have DIVERGED — not that two copies exist.** Seen to fail —
mutation **M10** puts the old literal back: **2 failed, 56 passed** (the
agreement gate, and the new `not yet open` shape case). Mutation **M11** deletes
`\bopen\w*` from the one remaining copy: **2 failed, 56 passed**
(`test_every_registry_key_is_found_in_the_corpus`, reporting 4 dead keys, and
the same shape case). Both were restored byte-identically afterwards.

**A BYTE-IDENTICAL RETYPE IS INVISIBLE TO A CONTAINMENT TEST, AND THIS ENTRY
CLAIMED OTHERWISE UNTIL FIX ROUND 3.** The sentence that stood above —
*"it reddens the moment somebody retypes the list"* — was false, and the
identical sentence in the test's own docstring was false with it. The final
audit replaced the splice with a hand-typed copy of exactly the same
alternation — same bytes, same meaning, two copies again — and the module
reported **58 passed**. The stem walk could not help: it iterates
`_STATUS_VOCABULARY.pattern.split("|")`, so it probes whatever the vocabulary
currently says, which a byte-identical copy agrees with entirely.

**Fix round 3 makes the claim true by strengthening the test, not by softening
the sentence.** The same test now parses its own module with `ast`, requires
exactly one top-level `_ASSERTION_SHAPE` assignment, and requires that
assignment's own expression to contain `_STATUS_VOCABULARY.pattern` as an
attribute access. Mutation **M12**, the byte-identical retype: **1 failed, 57
passed**, restored byte-identically afterwards.

**What the source check cannot see is written into the docstring rather than
left to be discovered**, because a source-level gate hunting for one spelling
is the same shape as the word list it guards. It cannot see an alias
(`_V = _STATUS_VOCABULARY` and then `_V.pattern`), any expression that merely
*evaluates* to the same alternation (a `"|".join(...)`, a helper, a second
`re.compile` whose `.pattern` is spliced in), or a third copy in any other
file. It reads the AST rather than the bytes, so whitespace and line breaks
between the name and the attribute are immaterial — that part is deliberate.
The runtime containment assertion is kept beside it: it is the one that fires
when the two copies diverge, which is how they came apart the first time.

**And two hand-typed counts in the same module are now bound.**
`test_the_assertion_shape_catches_the_restatements_it_missed`'s docstring said
*"Three of the seven sentences below"* while `_SHAPE_MUST_MATCH` had grown to
**eight** — fix round 2 added the `not yet open` entry and left the count
behind. The *"three"* was still correct. Both numbers are now re-derived in the
test body — the eight from `_SHAPE_MUST_MATCH`, the three from the build
round's own pattern — so neither can go stale silently again. **No new test
function was added: the collected count does not move in this round.**

**What the wider shape costs, measured rather than assumed.** It matches
**zero** additional registry segments; every `()` entry outside `QUOTED_HISTORY`
still fails to match it; all four `_SHAPE_MUST_NOT_MATCH` sentences still do not
match. The cost that is real and is accepted, and is written into the pattern's
own note: `\bopen\w*` also matches the non-publication sense of "open", so a
future *"…is open to interpretation"* would have to be argued rather than
classified `()` for free.

### F5 — a false number in the release workflow's own comment

`.github/workflows/release.yml` carried `# The resulting band is [890, 924].`
The rule the gate implements is `upper = collected // 2`, and that block's own
recorded input is **1,845** collected under `-m "not wheel"`, so the band was
**[890, 922]**. `FLOOR=890` was inside the real band, so CI was green and said
nothing. A hand-typed number that is wrong, in the one file whose entire subject
is hand-typed numbers going stale.

**The re-audit also reported the PREVIOUS entry wrong the same way. It is
not.** That block records **1,809** collected under `-m "not wheel"` — not the
1,810 the whole suite collected — and `1809 // 2 = 904`, which is what it says.
Every band in the file was checked against its own recorded input in the same
pass — 1,590/795, 1,606/803, 1,608/804, 1,617/808, 1,782/891, 1,809/904 — and
`[890, 924]` is the only wrong one. **Correcting a correct number would have
been another instance of this defect, not a fix for it.**

The block now records fix round 2's rebuild — 1,847 collected, 57 skipped,
1,790 executed, half 895, rounded down **890**, band **[890, 923]** — and states
plainly that `FLOOR=890` **sits exactly on the lower bound again**, as 870 and
860 did before it: it goes red at 1,857 collected, ten tests from here.

### F6 — three ragged rewraps

`nmtcapp/intelligence/recommendations.py`, `nmtcapp/renderers/excel_builder.py`
and `streamlit_app/pages/2_Win_Alignment_Scorer.py` were left short-lined by
F3's rewordings. **Whitespace only, no word changes** — and the gate's corpus is
whitespace-normalised, so nothing it measures moves. Re-measured to confirm
rather than argued: 179 selected / 104 distinct / 79 modules / 13,177 corpus
sentences, identical before and after, on 3.9, 3.10, 3.11 and 3.12.

### What else moved, and why

Every file in `git diff --name-status e4a415e..HEAD` is named here.

* `nmtcapp/renderers/_question_25.py` — F1. `tests/test_round_status_consistency.py` — F2.
  `_question_22.py`, `excel_builder.py`, `intelligence/recommendations.py`,
  `streamlit_app/utils.py`, `streamlit_app/pages/2_Win_Alignment_Scorer.py` — F3.
* `tests/invariant_allowlist.txt` — the Q25 basis note is an invariant line, so
  the sentence is pinned there **three times** in masked form. All three are
  re-derived with the allowlist's own `_mask`; none is hand-typed.
* `tests/fund_attribution_allowlist.txt` — one CITED row keys on the whole
  normalised `_question_22` docstring, so F3's rewording moved it. The claim
  side is re-derived from the new text and the citation records the rewording
  and why; the **ruling and the source are unchanged**.
* `tests/rendered_baseline/` — regenerated in the build round. The diff is the
  Q25 sentence and nothing else, in all four files; the PDF gains a line
  because the longer sentence rewraps from two lines to three. **Nothing in the
  fix round moves rendered text**: all five F3 sentences are docstrings and
  comments.
* `pyproject.toml` — `version = "1.6.3"`.
* `CITATION.cff`, `streamlit_app/requirements.txt` — version, which the
  1.5.1 audit put a gate on.
* `.github/workflows/release.yml` — **`FLOOR` 860 → 870 → 890**, the constant
  this repo has now been burned on eleven consecutive cycles. Re-derived from a
  **real sdist build** on 3.10.12, the job's exact invocation, the breakdown
  read off the junit report, and **rebuilt again in fix round 2** rather than
  adjusted on paper: 1,847 collected under `-m "not wheel"`, 57 skipped, 1,790
  executed, half 895, rounded down **890**. `FLOOR` itself does not move.
  `MAX_SDIST_SKIPS` is untouched at 57 — the rewritten gate still skips nothing
  in the tarball, verified from the per-module skip breakdown and not from the
  total. The band comment beside it was wrong and is corrected; see F5.
* `tests/test_release_floor.py` — `CLAIMED_NEW_TEST_MODULES` 32 → 33 in the
  build round, and **unchanged in the fix round**: the rewrite adds tests, not
  modules. Its comment is corrected, because it said the new module finds its
  source through `nmtcapp.__file__`, which is now only half true — the
  `streamlit_app/` half is resolved as `../streamlit_app`, which is what the
  sdist job copies out of the tarball.
* `README.md`, `CONTRIBUTING.md`, `streamlit_app/app.py` — the published test
  count, 1,790 → 1,810 → 1,846 → **1,848**, re-derived from
  `pytest tests/ --collect-only -q`. The gate module goes from 20 collected
  tests to 58, and 58 − 20 = 38 is exactly the movement in the suite total.
* `CHANGELOG.md` — this entry.
* The **1.6.2** entry's baseline-delta blockquote was `268ab26`..`HEAD`. `HEAD`
  is not a fixed point: the moment any later commit touches
  `tests/rendered_baseline/`, that claim silently becomes a claim about a
  different diff and
  `test_the_changelogs_rendered_baseline_delta_matches_the_tree` goes red for a
  release that is already tagged. It is pinned to `e4a415e`, the 1.6.2 merge
  commit, which is the value it was measured at. **Pin the previous entry's
  `HEAD` as part of cutting the next release.**

### Deliberately NOT in this release

Carried, each verified in the 1.6.2 settle read and recorded for 1.7.0: Excel's
four derived money columns and the undisclosed `0.83` / `0.025` assumptions;
the round note printing after everything it qualifies and `## Methodology Note`
missing from the markdown TOC; the Executive Summary's uncaveated **87%**
headline; literal `**` leaking into Word (3 paragraphs) and PDF (page 14); and
adding 3.13/3.14 to the CI matrix, which touches branch-protection settings and
is its own change.

**And five more, found by the 1.6.3 re-audit and fix rounds 2 and 3, all in the
new gate, all recorded for 1.7.0:**

1. **`QUOTED_HISTORY` cannot tell a quotation from a false claim somebody
   labelled historical.** Proven by the re-audit: the exact 1.6.2 defect
   sentence `(The CY 2026 NOAA is not yet published.)`, injected as a comment
   in `renderers/_methodology` and parked in `QUOTED_HISTORY` with a
   64-character reason → **58 passed**, re-run here rather than relayed. It is
   carried rather than fixed because the **cap is enforced independently**:
   `_MAX_QUOTED_HISTORY = 6`, so a **7th** entry reddens
   `test_quoted_history_is_small_and_live` while the hiding test stays green,
   and CI still goes red on abuse at scale. **The pressure is real
   and arrives when `UPCOMING_APPLICATION_PUBLISHED` flips**: `_ASSERTION_SHAPE`
   false-positives on legitimate conditional and future-tense sentences
   (*"When the CY 2026 Allocation Application is published, re-check Question
   25"*), which have nowhere else to go, and 3 of the 6 slots are used.
2. **The gate's two corpus halves are resolved differently and nothing checks
   they are the same build.** `nmtcapp/` comes through `nmtcapp.__file__` — the
   **installed** package, in the sdist job — while `streamlit_app/` comes
   through `../streamlit_app`, the **tarball tree** that job copies out. One
   tree locally, two artifacts in CI. **This is not theoretical; it fired during
   this fix round.** Calling `selected()` from a plain interpreter instead of
   under pytest resolved `nmtcapp` to a stale `site-packages` copy and measured
   **105 distinct segments with 3 unregistered**, against this tree's 104 with
   0 — the gate would have been red against an installed build that is not this
   one. Under pytest the repository tree wins, verified by printing
   `SOURCE_ROOT` on all four interpreters rather than assumed; but **nothing in
   the suite asserts it**. A fact with copies, one copy read — the shape this
   release exists to fix.
3. **`\bavailab\w*` is the one alternative in `_STATUS_VOCABULARY` that is not
   load-bearing.** Deleting it kills no registry key, so it is the one word in
   that list that can be removed with nothing going red; the other five kill 9,
   4, 2, 1 and 1. A gate asserting every alternative is load-bearing would be
   **red on arrival**, which is why this is recorded here rather than added.
4. `_round_provenance` paragraph 2's heading *"ONE OF THEM HAS ALREADY CLOSED"*
   against its body's *"Neither route is still open"*.
5. **Widening `_STATUS_VOCABULARY` now widens the `()` backstop as a side
   effect, and nobody wrote that down.** Splicing the vocabulary into
   `_ASSERTION_SHAPE` (F4 above) created the coupling. Before it, adding a
   spelling widened **selection** only — strictly more failures, which is the
   design. Now it also widens the **hard bar on the `()` classification**,
   which *removes* legitimate classifications. Measured: adding
   `\bout\w*|\bdropped\b|\blive\w*` — three of the six words the gate's own
   module docstring names as the next spellings — newly forbids *"The CY 2026
   Allocation Application is outlined in Section B"*, *"…is outside the scope
   of this tool"*, *"…is out of scope for Question 25"* and *"The CY 2026
   NOAA is a live document"*, none of which assert anything about
   publication. **Nothing in the tree is affected today** — **0** `()` registry
   entries are newly forbidden and none of the four `_SHAPE_MUST_NOT_MATCH`
   sentences newly match — which is why this is a carry and not a defect.
   **The next spelling added must be checked against `_SHAPE_MUST_NOT_MATCH`
   and the `QUOTED_HISTORY` budget, not only against the corpus.** It
   interacts with carry 1: a shape false-positive has nowhere to go but
   `QUOTED_HISTORY`, capped at **6** with **3** used.

---

## [1.6.2] — 2026-09-15

**PATCH. A CORRECTNESS RELEASE WITH A FEDERAL DEADLINE BEHIND IT. No score
formula, weight, band, threshold or grade moves, and no score moves.** The only
rendered text that changes is the round-provenance note, on all four formats and
the recommendations surface. `APPLICATION_SHA256` is untouched and still
correct; `RECHECK_ITEMS` is untouched and every round-specific figure in this
package remains sourced from the **CY 2024-2025** Application, which the note
still says.

> **45 insertions, 31 deletions** in `tests/rendered_baseline/`, measured
> `268ab26`..`e4a415e`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.

### What happened

The CY 2026 **NOAA published** — Federal Register document **2026-18883**, filed
14 Sep 2026 08:45 ET, publication date **15 Sep 2026**. The CY 2026 **Allocation
Application materials did not**. Through 1.6.1 this package rendered both facts
through a single boolean, in a single sentence:

> *"The **CY 2026** Allocation Application and NOAA are **NOT YET PUBLISHED**…"*

That is a **conjunction**. One half went false on 15 Sep 2026 and the other
stayed true, and `UPCOMING_MATERIALS_PUBLISHED` had no state that could say so.

`tests/test_round_provenance.py` predicted this in writing, in its own module
header: *"When CY 2026 publishes, the hash still matches, the suite is still
green, and every citation in the package is stale."* It was right about the
class and it did not prevent the instance, **because it scheduled the check past
the event**. That is what this release fixes.

### T1 — the conjunction is split

`UPCOMING_MATERIALS_PUBLISHED = False` becomes two constants, each with its own
verified date:

| | 1.6.1 | 1.6.2 |
|---|---|---|
| CY 2026 NOAA | *(no constant — folded into the pair below)* | `UPCOMING_NOAA_PUBLISHED = True` |
| CY 2026 Allocation Application | `UPCOMING_MATERIALS_PUBLISHED = False` | `UPCOMING_APPLICATION_PUBLISHED = False` |

The note now says the round has **OPENED** and that what has not arrived is the
**instrument this package encodes** — a distinction a CDE cannot make from one
boolean and could not make from the old sentence.

### T2 — the CDE-certification paragraph no longer offers a closed route

1.6.1 told a reader, in the future conditional, that it must *"either already be
a certified CDE as of the NOAA's Federal Register publication date, or have
submitted its CDE Certification Application through AMIS by 11:59 p.m. ET on
August 31, 2026."* Both variables are now settled: the publication date is
**15 Sep 2026** and the AMIS window closed on **31 Aug 2026**. A CDE reading the
1.6.1 document today was handed two options it could no longer take.

It now states them as closed and determinate, and says the consequence plainly:
an organization that did neither **CANNOT APPLY IN CY 2026**. Not "may not be
eligible" — `test_the_disclosure_states_both_directions` asserts the phrase
`CANNOT APPLY` is in the note, because the softening is what costs a reader the
decision.

### T3 — the only deadline a CDE can still miss is now IN the note

**5:00 p.m. ET on 10 Nov 2026** appeared nowhere in the rendered note through
1.6.1, while three dates nobody could act on did. It is now a paragraph of its
own and is pinned in `tests/pinned_constants.txt` on all four formats.

`test_the_disclosure_states_both_directions` asserted `"August 31, 2026"` with
the stated rationale that it was *"the only CY 2026 date a CDE can miss TODAY"*.
That rationale went false on 1 Sep 2026 and the test went on asserting it. **The
docstring is corrected along with the assertion** — a test whose reasoning argues
for something untrue is the next person's wrong premise, and correcting only the
assertion leaves the false sentence in the file.

### T4 — the expiry no longer fires after the deadline it protects

```
                    1.6.1          1.6.2
LAST_VERIFIED    2026-08-20     2026-09-14
RECHECK_AFTER    2026-11-20     2026-10-05
```

`RECHECK_AFTER` was **ten days after** the 10 Nov 2026 application deadline. The
expiry would have fired for the first time on a day when the one thing a CDE
could still have done was already impossible.

**21 days, and the shortness is the justification.** The round is OPEN and the
Application Materials can drop on any business day inside an eight-week window;
a horizon in months cannot catch that. 2026-10-05 leaves **36 days** of runway
before the deadline — enough for a CDE to act on what a re-check finds, which is
the only reason to look.

`test_the_horizon_is_not_pushed_out_of_reach` (≤ 180 days) **stays, and it was
not what failed**: 92 days sat comfortably inside its ceiling. A ceiling bounds
how far out a horizon goes and has no opinion on whether it lands before the
thing it watches.

### T5 — the premise pin inverts instead of being deleted

`test_upcoming_materials_are_still_unpublished` is rewritten as
`test_the_round_state_is_pinned`. **Renamed, not deleted**: the old name asserts
something now false — the CY 2026 materials are not "still unpublished", the
NOAA published — and a test name is read more often than its body. Its honest
docstring survives (*"DELIBERATELY WEAK… It is NOT evidence about the world"*).
It now breaks when **either** constant moves, which splitting the boolean is what
made possible.

### T6 — the live check was right to go red, and is re-pointed

`test_live_cdfi_fund_check` asserted `still_prior_round and not names_new_round`.
It is **the only test in the module that could ever have told the truth**, and on
2026-09-14 it fails — the instrument working, not a test to relax. It is
re-pointed at the **next** transition: CY 2026 being named is now the expected
state, and the alarm is the **Allocation Application materials** appearing. It
stays `-m network`, skipped by default, and the header's reasoning for why that
is a tool and not a gate is unchanged — that reasoning is correct and is not what
failed.

**It was not executed for this release.** `cdfifund.gov` is not reachable from
the environment this branch was built in, and `federalregister.gov` is not
either, so the CY 2026 facts above are the ones established by the repo owner
and the Federal Register document number rather than re-fetched here. Run it
before the next release:

    pytest -m network tests/test_round_provenance.py

### The new gate, and why it is derived

`test_the_horizon_lands_before_the_deadline_it_watches` requires `RECHECK_AFTER`
to precede `_round_provenance.next_hard_deadline()` — the earliest deadline the
note's own constants carry that has not yet passed.

**The date is not written into the test.** A test that learned `2026-11-10`
would pass into CY 2027 while guarding a CY 2026 date, which is the same failure
one level up. `next_hard_deadline()` also **fails closed on `None`**: when every
deadline in the note has passed, the note describes a closed round, and that is a
finding rather than a quiet green.

`test_every_hard_deadline_the_constants_carry_reaches_the_note` is its anti-dodge
half — the cheapest way to make a red horizon green is to drop an entry from
`HARD_EXTERNAL_DEADLINES`, so anything the gate schedules against must be
something a CDE can actually read.

### Mutation results — measured, one run each, not predicted

Every gate added or changed was mutation-tested by breaking the behaviour in
the source and running the suite. "Reddens" below is what the run actually
printed. Two rows did **not** match what was predicted before running, and both
are recorded as measured rather than as intended.

| mutation | what reddens (measured) |
|---|---|
| **`RECHECK_AFTER = "2026-11-20"` — the exact 1.6.1 value. FULL SUITE.** | `test_the_horizon_lands_before_the_deadline_it_watches`, **and nothing else**: 17 failed against 16 on the identical tree without the mutation. This is the headline evidence. |
| add a deadline to `HARD_EXTERNAL_DEADLINES` the note never states | `test_every_hard_deadline_the_constants_carry_reaches_the_note` — alone |
| **DROP** the application deadline from `HARD_EXTERNAL_DEADLINES` | `test_the_horizon_lands_before_the_deadline_it_watches` — alone, through its fail-closed `None` branch. **Not what was predicted**: the reaches-the-note gate stays green, because a deadline removed from the tuple is no longer a deadline that tuple carries. The dodge is still caught, by the other gate. |
| `UPCOMING_NOAA_PUBLISHED = False` | `test_the_round_state_is_pinned` — alone |
| `UPCOMING_APPLICATION_PUBLISHED = True` | `test_the_round_state_is_pinned` — alone |
| `APPLICATION_DEADLINE = "2026-09-20"` (moved before `RECHECK_AFTER`) | 10 tests: the horizon gate, `test_the_round_provenance_reaches_all_four_formats`, `test_the_disclosure_states_both_directions`, all four rendered baselines, both invariant-allowlist gates, `test_pinned_constants_render_verbatim`. The horizon gate re-derives against the moved date **with no test edit**. |
| `APPLICATION_DEADLINE_TEXT` stops carrying the date | 9 tests, including the four-format gate and both-directions |
| soften `CANNOT APPLY` to "may not be eligible to apply" | 8 tests, including `test_the_disclosure_states_both_directions` |
| revert paragraph 0 to the 1.6.1 conjunction | 8 tests, including the four-format gate and both-directions |
| **DELETE the Nov-10 paragraph outright** | only the four rendered baselines and the two invariant-allowlist gates. **Not what was predicted, and recorded as a limitation:** the four-format gate stays green because **paragraph 0 states the deadline too**, so it is still in the note. The redundancy is deliberate — the recommendations surface renders paragraph 0 only, and the Streamlit About page renders `[:2]` — but it does mean no single gate fails on "the deadline paragraph was deleted". The gate that fails on the deadline being *lost* is the one above it. |

### What date would the new gate have fired on

`next_hard_deadline()` was evaluated at five frozen dates against **1.6.1's
`RECHECK_AFTER` (2026-11-20) and 1.6.2's deadline tuple** — which is the only
form the counterfactual can take, and the first version of this sentence said
"against the **1.6.1 constants**", which is impossible: 1.6.1 has no
`APPLICATION_DEADLINE`, no `HARD_EXTERNAL_DEADLINES` and no
`next_hard_deadline`, so the gate could not have run on that tree at all. The
question it answers is "would this gate have caught 1.6.1's horizon?", and
answering it needs 1.6.1's horizon and this release's deadlines. Corrected in
the 1.6.2 fix round.

| today | next hard deadline | gate fires |
|---|---|---|
| 2026-08-26 *(the day 1.6.1 shipped)* | 2026-08-31 | **yes** |
| 2026-09-01 | 2026-11-10 | **yes** |
| 2026-09-14 | 2026-11-10 | **yes** |
| 2026-10-05 | 2026-11-10 | **yes** |
| 2026-11-09 | 2026-11-10 | **yes** |

**It would have fired on the day 1.6.1 was cut, and every day after.** It is a
comparison between two of the note's own constants, so it does not wait for a
calendar date to arrive — which is the whole difference between it and the
expiry it sits beside.

Shipped 1.6.2 values, measured: span `LAST_VERIFIED`→`RECHECK_AFTER` **21 days**
(ceiling 180), runway `RECHECK_AFTER`→application deadline **36 days**.

### Fix round — the hostile audit returned NO-GO, and this is what moved

Three blockers. Two survived; B3 self-cleared with the calendar and got its gate
anyway.

**B1 — `half the prior round` was a false comparison, and this repo's own source
said so.** The note read *"it makes $5 billion available, **half the prior
round**"*. The arithmetic is right; the implication is not.
`data/historical_awards` carries `"double_round": True` on CY 2024-2025 and the
comment above it records why: *"The announcement states the awards are 'a double
round, covering 2024 and 2025'. Filing a double round under a single year beside
four single rounds is what made $10 billion look like an error against its
$5 billion neighbours."* **$10 billion over two allocation years against
$5 billion for one is the same annual rate.** A CDE reading the clause concludes
the program was cut in half and competition has doubled — decision-relevant and
false, in all four formats.

**Four words are deleted and nothing replaces them.** An annual-rate comparison
would be a new inference and this package does not make those; the NOAA states
an amount and compares it to nothing, so the note states the amount.

The clause had been live since 1.5.0, but this release rewrote the sentence
around it and **two gate-scope regressions rode along**:

* `tests/invariant_allowlist.txt` ruled the whole clause **SOURCED against the
  NOAA**. The NOAA states $5 billion; it makes no comparison. The 36 rows of
  that block are re-ruled with a justification that says what the NOAA states
  and what it therefore does not cover. Measured: 14 of those rows went dead
  when the text changed and 8 replace them (36 → 30).
* The 1.6.1 sentence named *"the CDFI Fund"* and was therefore in
  `tests/attribution_allowlist.txt`; the 1.6.2 wording dropped the Fund, and the
  row went with it while the claim went on rendering. Measured:
  `grep -c "half the prior" tests/attribution_allowlist.txt` is **1** at
  `268ab26` and **0** at `f5a8f24`.

  Every other row that left that file between `268ab26` and this commit is
  accounted for: **20 rows → 18**. Three dropped, one added. The added row is
  the prior-allocatee sentence re-worded from *"falls on the same date"* to
  *"fell on the same closed date"* — still ruled. Two of the three dropped are
  the 1.6.1 *"the CDFI Fund has announced that CY 2026 will make $5 billion
  available — half the prior round"* sentence and its PDF wrap fragment, both of
  which no longer render at all. The third is the pre-reword prior-allocatee
  row, replaced by the added one. Nothing else left a scanner's scope.

**B2 — CI could not go green, so the tag gate could not be satisfied.** Not
caused by this branch; identical at `268ab26`. `nmtc-mapper` **0.6.1** published
2026-09-14 and added three OZ 2.0 fields to `EligibilityResult`.
`tests/mapper_doubles.py` **failed closed, correctly** — `_defaults()` raises a
`TypeError` naming any upstream field it has no neutral value for, which is the
mechanism working. `pyproject.toml`'s `nmtc-mapper>=0.5.0` is open and
`ci.yml` installs `".[dev]"` unpinned, so CI resolves 0.6.1 and hits the same
wall.

**Fixed the way the error message instructs**: three neutral values added, and
**read off the installed library rather than guessed**. All three are declared
`Optional[bool] = None`, and `nmtcmapper/mapper.py` returns `None` for all three
on both indeterminate branches. `False` would have been a **fabricated
negative**: the library's own docstring records that
`is_oz2_nomination_eligible`'s `False` *"is a real published fact about 60,197
tracts"* — the opposite of `is_opportunity_zone`, whose `False` never occurs —
and `oz2_inputs_missing` is provenance qualifying that `False`, not a verdict.

**Mutation found a hole and it is now closed.** Flipping
`is_oz2_nomination_eligible`'s neutral to `False` and running the whole suite
reddened **nothing**: `_defaults()` fails loud on a MISSING neutral and says
nothing about whether the value chosen is neutral. `test_every_double_neutral_
matches_the_librarys_own_default` compares every `_NEUTRAL` entry against the
installed dataclass's own `field.default`, so the answer is read off the library
rather than restated here.

**The floor is deliberately NOT raised.** `nmtc-mapper>=0.6.1` is a separate
decision with its own reasoning and is not in this release's scope.

**B3 — a future-dated federal event stated in the present perfect.** On
2026-09-14 the note asserted *"THE CY 2026 ROUND HAS OPENED"* and *"the CY 2026
NOAA IS PUBLISHED"* while naming a publication date of 15 Sep 2026 and stamping
itself `LAST_VERIFIED = 2026-09-14`. **The calendar cleared it** — 15 Sep 2026
arrived and the sentences are now true — **and the calendar is not a gate.**
`test_no_federal_event_is_stated_as_having_happened_before_it_has` reads the
rendered note for the present-perfect phrases and compares them against
`NOAA_PUBLICATION_DATE`. The date is derived from the constant, not typed into
the test.

### Fix-round housekeeping, same class as the release

* **`CITATION.cff`** shipped `version: "1.6.2"` with `date-released:
  "2026-08-26"` — 1.6.1's date, carried forward by the bump, so a 1.6.2 whose
  metadata claimed release three weeks *before* the NOAA it describes. Now
  `2026-09-15`.
* **"There is no late filing and no cure"** is narrowed to **"There is no late
  filing."** The NOAA's cure language carries *"except, if necessary and at the
  request of the CDFI Fund"* and governs missing materials inside a **submitted
  application**; this paragraph is about **certification eligibility**, so the
  clause was unattributed rather than contradicted, and it errs safe. It is cut
  rather than attributed because attributing it means quoting a Federal Register
  sentence that could not be retrieved from the environment this fix was built
  in — asserting less is the cheaper of the two corrections and the only one
  with no unverified federal quote in it.
* **"it was the only way to become certified in time"** and **"which
  organizations meet the … as-of date is already fixed"** are gone. The NOAA
  states two eligibility routes; it does not state that AMIS is the only
  certification channel, nor that the qualifying set is closed. What is left is
  arithmetic on two dates the NOAA does state: the AMIS window closed, and the
  as-of date has arrived.
* **`test_every_hard_deadline_the_constants_carry_reaches_the_note` was vacuous
  on an empty tuple.** `missing` is `[]` over `()` and `assert not missing`
  passes on nothing — in the gate whose entire job is to catch a deadline being
  dropped from `HARD_EXTERNAL_DEADLINES`. One `assert HARD_EXTERNAL_DEADLINES`
  line. Executed both ways: the `f5a8f24` body returns `missing = []` and passes
  against `HARD_EXTERNAL_DEADLINES = ()`; the fixed body fails.
* **`_to_delete/` is in `.gitignore`.** It was protected by
  `.git/info/exclude` alone, which is machine-local and does not travel with a
  clone.
* **The `f5a8f24` commit message's suite figures did not reproduce.** It claimed
  branch `1,785/1,760/16/1/8`. This commit's figures are re-measured on the tree
  it describes and are stated with the interpreter and the environment they were
  measured on, because the count is environment-dependent by design
  (`test_test_count_claims` says so).

### Fix-round mutation results — measured, full suite, one run each

| mutation | what reddens (measured) |
|---|---|
| `NOAA_PUBLICATION_DATE = "2026-12-01"` (a FUTURE date) | 8: `test_no_federal_event_is_stated_as_having_happened_before_it_has`, the four rendered baselines, both invariant-allowlist gates, and the CHANGELOG baseline-delta gate |
| `NOAA_PUBLICATION_DATE = "2026-09-10"` (a PAST date) | the four rendered baselines — **and NOT the new gate**. Run separately to prove the gate is sensitive to the DIRECTION of the date, not merely to the bytes moving |
| `HARD_EXTERNAL_DEADLINES = ()` | `test_every_hard_deadline_the_constants_carry_reaches_the_note` **(the new line — it passed vacuously before)** and `test_the_horizon_lands_before_the_deadline_it_watches` through its fail-closed `None` branch |
| restore `, half the prior round` | the four rendered baselines and both invariant-allowlist gates. **No gate fails on the claim being FALSE** — and none can: an allowlist rules a clause, it does not adjudicate arithmetic. The gate that caught this was a human reading the rendered note against the package's own `historical_awards` comment, and that is recorded rather than dressed up |
| `_NEUTRAL["is_oz2_nomination_eligible"] = False` | `test_every_double_neutral_matches_the_librarys_own_default` — alone. **Before that gate existed the same mutation reddened NOTHING**, which is why it exists |

### Not in this release, stated as a decision

* **`RECHECK_ITEMS` is not re-worked against CY 2026.** The Application
  Materials do not exist; there is nothing to verify against and re-working them
  now would be invention. Every round-specific figure stays sourced from
  CY 2024-2025 and the note keeps saying so. That is the **next** release, and
  T6's re-pointed check is its trigger.
* **`APPLICATION_SHA256`, `APPLICATION_BYTES`, `APPLICATION_PAGES` and
  `APPLICATION_URL` are untouched.** The hash was never the defect.
* **No new formats, no renderer changes beyond the note text, no schema
  changes.**
* **The `$5 billion` authority is stated from the NOAA but no figure is computed
  from it.** It reaches prose only, and it is now stated WITHOUT a comparison to
  the prior round — see the fix round above.

Added by the fix round, same rule:

* **The `nmtc-mapper` floor stays `>=0.5.0`.** Raising it to `>=0.6.1` is a
  separate decision with its own reasoning: `>=0.5.0` is a floor with a stated
  cause (`test_the_floor_field_is_tri_state_not_a_bool`, RED against 0.4.3 and
  GREEN against 0.5.0), and nothing in 0.6.1 is yet depended on. The doubles are
  fixed here; the floor is a later cycle's call.
* **`test_live_cdfi_fund_check` still hardcodes `2026`** in three regexes where
  `rp.UPCOMING_ROUND` exists, and the 1.6.2 rewrite dropped its
  `still_prior_round` condition. It is `-m network`, opt-in, and never runs in
  CI. It is worth fixing and it is not one line — deriving the round from the
  constant means re-deriving three patterns and re-reasoning what the alarm
  condition now is, which is exactly the work T6 already did once. Next round.
* **`RECHECK_ITEMS` is still not re-worked against CY 2026** — unchanged from
  the release decision above; the Application Materials still do not exist.
* **`_PROVENANCE_FACTS` still hardcodes the deadline strings** where constants
  exist. Measured as NOT vacuous — it reddens when the constants move — so it is
  a duplication, not a hole, and de-duplicating it is a refactor this release
  has no reason to carry.
* **No gate is added on `CITATION.cff`'s `date-released`.** The field is only
  correct at the moment of the tag, and the CHANGELOG entry for this version is
  deliberately `UNRELEASED`, so there is nothing in the tree to derive it from.
  A gate that compared it to anything available today would either be trivially
  satisfiable or would fight the UNRELEASED discipline. If the tag slips past
  2026-09-15, bump the field with the tag.
* **`LAST_VERIFIED` is NOT gated against `NOAA_PUBLICATION_DATE`.** It is
  2026-09-14, a day before publication, and that is legitimate: a Federal
  Register document is on public inspection from its FILING, which the note
  itself states as 14 Sep 2026. A gate there would red-flag the correct practice
  of reading the filed document.

### Housekeeping, and why two historical figures moved

Three CHANGELOG figures are gate-asserted against the **current** tree rather
than frozen at what shipped, so they are maintained forward:

* swept constants **238 → 251** (`test_the_changelogs_sweep_figures_match_the_tree`).
  Thirteen net new constants: thirteen added in `_round_provenance` and one
  removed in the first fix round (250), plus `DEADLINE_TIMEZONE` in the second
  (251).
* Review Process sweep **111/107 → 112/108**
  (`test_the_changelogs_review_process_sweep_matches_the_tree`), one mention
  added in `_round_provenance`'s module docstring.
* Published test count **1,783 → 1,790** in `README.md`, `CONTRIBUTING.md` and
  `streamlit_app/app.py` (`test_test_count_claims`). Seven new gates: the two
  above, the two added in the first fix round below, and the three added in the
  second. All figures measured with `pytest tests/ --collect-only -q`.

`historical_awards.NMTC_AWARD_ROUNDS` and `APPLICATION_VOLUME_TRENDS` are newly
**waived** in `tests/pinned_constants.txt`. The only string in either dict long
enough for the rendered-string sweep to see is the KEY `"applications"`, which
is never printed; it became a match only because the note now renders the
ordinary English word in the CY 2026 deadline sentence.

### Second fix round — two gates were wrong, and neither was about this package

**No rendered text changes. Not one word of the round-provenance note, and no
constant in it, moves in this round.** Both defects are in the *gates*, and both
are the same defect wearing different clothes: **an assertion that reads the
machine instead of the fact.**

**R1 — `test_the_floor_field_is_tri_state_not_a_bool` asserted a SPELLING, and
Python 3.14 spells it differently.** The gate matched the substring
`"Optional[bool]"` against `dataclasses.fields(...)[i].type`. `nmtc-mapper`
0.6.1 declares `is_non_metro: Optional[bool]` with no
`from __future__ import annotations`, and the *identical* declaration renders:

| interpreter | `field.type` renders as | old gate |
|---|---|---|
| Python 3.10.12 | `typing.Optional[bool]` | passes |
| Python 3.14.7 | `bool \| None` | **FAILS** |

Both measured, both against the same installed 0.6.1 — PEP 649 builds the
annotation lazily on 3.14 and normalises the union to its `|` form. A correct
dependency went red on the maintainer's machine while CI, on an older
interpreter, stayed green. **This is the eighth instance of this shape in the
portfolio: a gate asserting a spelling where the property is what matters.**

The property is *does this field admit `None`* — can the mapper say "I could
not determine this" instead of being forced to say "no". The gate now resolves
the annotation with `typing.get_type_hints` and inspects the union's arguments
for `bool` and `NoneType`. Measured on 3.10.12 and 3.14.7: `Optional[bool]`,
`bool | None` and the stringised `"Optional[bool]"` a PEP 563 module produces
all resolve to a union over `bool` and `NoneType`; a plain `bool` resolves to a
bare class with **no** arguments. The docstring's 0.4.2/0.4.3-vs-0.5.0 table and
the reasoning about the emptied non-metropolitan bucket are unchanged — that is
still why the floor exists.

**The gate still goes RED against 0.4.3, which is the only reason it exists.**
Measured, not asserted: 0.4.3 installed from its published wheel gives
`field.type` `<class 'bool'>`, `get_args` `()`, and the gate fails. 0.6.1
reinstalled gives 18 passed.

**R1b — the failure message was confidently wrong, and that was its own
defect.** It read *"This is almost certainly a mapper older than 0.5.0"* while
printing *"installed nmtc-mapper 0.6.1"*, and ended *"Raise the installed
version"* — sending a reader to upgrade a package already above the floor. The
message now names the condition it actually found, and the two conditions have
different remedies:

* **installed below the floor** — "something installed it over the declared
  floor; `pip install --upgrade 'nmtc-mapper>=0.5.0'`". Measured against 0.4.3.
* **installed at or above the floor** — "upgrading will not fix it; upstream has
  REGRESSED the field", the same class of event as 0.5.0 dropping
  `is_nmtc_native_area`. Measured by mutating the installed 0.6.1's
  `checker.py` to `is_non_metro: bool`.

It **never** instructs raising a version that is already at or above the floor.
A third branch reports a `get_type_hints` **resolution failure** as itself —
"this gate cannot tell you whether the field admits `None`, so it is not telling
you" — rather than as evidence about the field.

**R2 — `test_no_federal_event_is_stated_as_having_happened_before_it_has`
compared against the runner's local date.** The gate was **right** and it caught
a real thing: at 2026-09-15 00:53 UTC the note stated `ROUND HAS OPENED` and
`NOAA IS PUBLISHED` while it was 20:53 EDT on 14 Sep and `NOAA_PUBLICATION_DATE`
had not arrived. **The gate is not weakened and the note is not changed.** The
defect is narrower: `datetime.date.today()` made the verdict a property of the
machine. Measured at that one instant:

| runner | local date | old gate |
|---|---|---|
| maintainer's Mac | 2026-09-14 | **red** |
| CI / bridge (UTC) | 2026-09-15 | green |

**One repository, one moment, two answers — and the release would have been cut
from the green one.** A Federal Register publication date is an **Eastern Time**
fact: the document bears the ET date the Register assigns it. The comparison now
runs in `America/New_York` via `zoneinfo`. **UTC would not have been a fix** —
it agrees with ET for nineteen hours a day and disagrees for five, and those five
are the evening hours in which a release gets cut.

Measured after the change, same instant, real `pytest`, four runner timezones
(`UTC`, `America/Los_Angeles`, `Asia/Tokyo`, `Pacific/Kiritimati`): **red in all
four.** The same four against the old implementation: **red in one, green in
three.** The gate goes green by itself at ET midnight on 2026-09-15 and needs no
edit to do so.

**R3 — the sweep found the same exposure in `next_hard_deadline()`, and that one
is shipped code.** It decided whether a deadline had passed with
`date.today()`, and the deadline it decides about is written into the note as
**5:00 p.m. ET on November 10, 2026**. At 2026-11-11 04:59 UTC it is 23:59 EST
on the 10th: a caller east of ET reads 2026-11-11, drops the entry and returns
`None`, and `test_the_horizon_lands_before_the_deadline_it_watches` fails closed
reporting a **CLOSED CY 2026 round while a CDE still has hours left to file.**
Wrong by a day, in the expensive direction, on the one day anybody is looking.
The default is now the Eastern date; `today=` is still accepted, so only the
default changed, and there are **no production callers** — the exposure was to
test verdicts.

### Second-fix-round mutation results — measured, one run each

| mutation | what reddens (measured) |
|---|---|
| installed `nmtc-mapper` 0.4.3 (published wheel) | `test_the_floor_field_is_tri_state_not_a_bool`, with the **below-the-floor** remedy |
| installed 0.6.1's `is_non_metro: Optional[bool]` → `bool` | the same gate, with the **upstream-regressed** remedy — proving both branches |
| gate predicate → `admits_none = True` (drop the `NoneType` clause) | **nothing**, against a `bool`-typed library: 18 passed. The clause is load-bearing and this is what proves it. |
| `today = _eastern_date()` → `_dt.date.today()` in the gate | `test_the_gate_reads_the_eastern_date_and_not_the_local_one` — alone, and the real gate goes **green**, which is the dangerous swap the new test exists to catch |
| `_eastern_date()` returns the local date | `test_the_future_event_gate_is_the_same_on_every_machine` |
| `next_hard_deadline()` default → `date.today()` | `test_the_deadline_lookup_is_eastern_time_too` |
| `_eastern_today()` returns the local date | `test_the_deadline_lookup_is_eastern_time_too` |

**Two holes were found in the new tests by mutation and closed before commit,
and both were the same hole.** The first versions of
`test_the_future_event_gate_is_the_same_on_every_machine` and
`test_the_deadline_lookup_is_eastern_time_too` exercised the ET helpers but not
the **call sites**, so reverting the one line that calls them left both green —
measured. A helper nobody is required to call is not a fix. Both now stub the
helper and require the no-argument call to have obeyed it.

### The same-shape sweep (R1c), and what was deliberately NOT changed

Every assertion in the tree on an annotation repr, `str()` of a type, or
`field.type` string matching:

| site | judgement |
|---|---|
| `tests/integrations/test_mapper_contract.py` — the tri-state gate | **broken on 3.14. Fixed above.** |
| `nmtcapp/integrations/_mapper_capabilities._renders_as_optional` | **spelling-based, but NOT broken.** It already accepts all four renderings including `bool \| None`. Measured: `tests/integrations/test_mapper_capabilities.py` is **9 passed on Python 3.14.7**. **Left alone** — it is production runtime behaviour and rewriting it is not this round's scope. Flagged: it is a *substring* match, so a composite annotation containing `Optional[bool]` would pass while not itself being tri-state, and it is a **second implementation of the one property** — the weaker copy is precisely what broke. Worth one narrow round. |
| `tests/integrations/test_mapper_capabilities.test_the_optional_detector_accepts_every_spelling` | enumerates spellings **on purpose** — it is the test *of* that detector, and enumeration is the right shape there. Not broken on 3.14. Left alone. |
| `type(exc).__name__` in `test_render_frame_geometry`, `test_small_claims`, `test_streamlit_deployment_pin`, `test_rendered_output_baseline`, `test_upload_derived_pct_types` | **exception and value class names, not annotations.** A class `__name__` is stable across interpreters and is the property being asserted. Not the same shape. Left alone. |

Date comparisons, judged individually:

| site | judgement |
|---|---|
| `next_hard_deadline()` vs `HARD_EXTERNAL_DEADLINES` | **federal deadlines. Wrong. Fixed (R3).** |
| `test_no_federal_event_...` vs `NOAA_PUBLICATION_DATE` | **a federal publication date. Wrong. Fixed (R2).** |
| `test_the_round_claim_has_not_expired` vs `RECHECK_AFTER` | **left on the local date, deliberately.** A re-check horizon is not a federal fact — it asks whether the *maintainer* has looked lately, and the maintainer looks on their own calendar day. The worst a boundary disagreement does is fire the re-check a few hours early or late. |
| `LAST_VERIFIED` | **no exposure.** It is never compared against a clock — only against `RECHECK_AFTER`, constant against constant. |
| `test_the_recheck_horizon_is_after_the_verification`, `test_the_horizon_is_not_pushed_out_of_reach`, and the `RECHECK_AFTER < next deadline` assertion | **no exposure.** Constant against constant; no clock is read. |
| `_dt.date.today()` inside two failure **messages** | **not comparisons.** In the R2 message it is deliberate: showing the reader their local date is what explains why an ET gate is red on a machine whose calendar has already turned over. |

---

## [1.6.1] — 2026-08-26

**PATCH. No score formula, weight, band, threshold or grade moves, and no score
moves.** A/B against `fc34af5` over 345 measured values — every win sub-score,
both aggregates, the tier, the composite, its grade and all six readiness
components — differed in **nothing but the two wall-clock `analyzed_at`
stamps**. The rendered baselines did not move either, and that is measured, not
assumed: `git status tests/rendered_baseline/` is empty, because every shipped
fixture declares `prior_award_count: 3` against three detailed awards, so both
sections take the agreeing branch whose text is byte-identical to 1.6.0.

### T1 — Sections C and E now implement ONE ruling on the prior-award count

**1.6.0 put a contradiction about a named CDE's federal award history inside
one document.** A CDE's prior allocations reach the draft from two inputs that
can disagree: `cde.prior_awards`, the detailed list, and
`cde.extra["prior_award_count"]`, a SCORED attribute which on the xlsx path is
the only one of the two a CDE can supply — the CDE Profile sheet has a
**Prior Award Count** cell and no award list.

1.6.0 taught **one** of the two sections that narrate it to compare them.
`section_c_management` compared in every case. `section_e_prior_awards:64` read
the count **inside its `if not awards:` branch**, so a non-empty list fell
through to `total_prior = cde.total_prior_allocation()` and narrated the list
with no comparison at all. Executed at `fc34af5`, one detailed award against a
declared count of four:

| | at `fc34af5` |
|---|---|
| Section C | *"This CDE's profile declares **4** prior NMTC allocation awards, and **1** is detailed… `[CDE TO COMPLETE: …]`"* — **discloses** |
| Section E | *"…has **1** prior NMTC allocation awards totaling **$45,000,000**, of which 1 are recorded as fully deployed."* — **asserts it as the whole history** |

At `9a2d584` neither section looked, so they agreed by not looking. Reachable
on the YAML/library path only: the xlsx sheet carries a count and no list, so
it always takes the empty-list branch.

**THE FIX IS ONE PREDICATE, NOT A THIRD POSITION.** Both files carried
near-identical ~20-line comment blocks arguing the same case in slightly
different words — the two-hand-maintained-copies shape `REQUIRED_CDE_FIELDS`'
own docstring records the cost of, where deleting `governance` from the third
copy passed the entire suite. `sections/base` already solves exactly this for
exactly these two sections: `_compliance_statement` exists because *"Sections C
and E … both previously asserted a clean record unconditionally."*
`_declared_prior_award_count` and `_prior_awards_disagree` now live beside it,
the reasoning is stated once, and both sections read it.

**The ruling is Section C's, unchanged: THE LIST STILL GOVERNS WHERE IT
EXISTS.** The count is not adopted — it carries no year, no amount and no
deployment status, so nothing can narrate it. Section E's figures are still the
list's; what changes is that they are **scoped to the awards they were computed
from** instead of standing for the whole history, and the missing input is
named. Withholding the total the way Section C does would be theatre in Section
E: every award's amount prints in the table immediately below.

**`[]` IS STILL AN ANSWER.** `core/cde.py` documents at length that an empty
list is a CDE affirmatively stating it has no prior allocation, and that 1.3.0
B3 fixed a validator that pressured a user toward a false statement about its
own history. A genuine first-time applicant — no declared count, a declared
`0`, or a blank cell — reaches *"This is our first allocation application"*
unchanged, and that is asserted **positively** rather than left alone, because
over-hedging is a defect in the other direction.

**Eight count/list pairs, executed.** Seven render byte-identically to
`fc34af5`; `1 award + 4` is the one that moves.

| pair | disagree? | at `fc34af5` | at 1.6.1 |
|---|---|---|---|
| `[] + absent` · `[] + 0` · `[] + blank` | no | first application | **unchanged** |
| `[] + 1` · `[] + 3` | yes | both disclose | **unchanged** |
| `1 award + absent` · `1 award + 1` | no | both narrate the list | **unchanged** |
| `1 award + 4` | **yes** | **C discloses, E asserts** | **both disclose** |

`tests/test_one_ruling_on_prior_awards.py` is the gate, and its load-bearing
assertion is the **cross-section** one — that C and E reach the same verdict on
the same input — because a per-section assertion is exactly what 1.6.0 already
had and it passed while the two disagreed. Proved RED at `fc34af5`: the module
fails to import there (the predicate does not exist), and with the new symbols
stripped out the behavioural half runs **4 failed, 18 passed**, failing on
exactly the `1 award + 4` pair. The audit found Section E's tests covered only
empty-list cases and Section C's non-empty test used a count that AGREES, so
the disagreement path was untested on both sides.

### T2 — the merge-to-publish window is now loud

**Three merges before their audits: #30, #31, #32. #32 took the public app down**
because main pinned `==1.6.0` against a PyPI that had 1.5.7.

**RULED, with the argument.** Streamlit Community Cloud deploys the app's
SOURCE from main and installs its LIBRARY from PyPI. One commit therefore does
two things — bumps the version and redeploys — and the outage is what those two
effects do in that order. Nothing in this repository can separate them.

* **Option 2 (let the pin lag by design) is REJECTED**, and not only for the
  stale-constant reason. It needs a source of truth for "last published", and
  both candidates are bad: a hand-maintained constant is the exact shape that
  has gone stale five times here (`FLOOR`, `MAX_SDIST_SKIPS`, the three
  required-field copies), and a git tag is invisible inside an sdist. The
  deeper objection is that a lagging pin **dissolves a guarantee that currently
  holds**: the equality pin is what makes the deployed library provably the
  audited artifact matching the deployed source, which is what makes
  `test_streamlit_deployment_pin`'s gate 2 scope true rather than approximate.
  It also trades a loud total outage for silent, per-page half-working — on a
  tool whose numbers inform a federal filing.
* **Option 3's real form already exists in this repository, written down
  twice** (`streamlit_app/requirements.txt` and `scripts/release.sh`): point
  Streamlit Cloud at a `deploy` branch fast-forwarded to the tag **after**
  publish. Source and library then advance together and both are the published
  artifact. That is an **app-settings change, not a code change**. Automating
  the fast-forward from `release.yml` is possible and was **deliberately not
  done here**: it would ship an untested `contents: write` push into the
  release path of a package that has just had three merge-before-audit
  incidents, and it only runs on a tag — which this round is forbidden to
  create, so it could not be exercised before shipping.
* **Option 1 is what code can do, and it is what shipped.** A new
  `deployment-pin` job in `ci.yml`, on **push to main only**, resolves the pin
  in `streamlit_app/requirements.txt` against PyPI's public JSON API. Green
  means the deployed app can install its library. Red means one thing and says
  it: *the public Streamlit app is down right now*, with the tag to push to fix
  it. **It does not prevent the outage. It makes it impossible to miss**, and
  it goes green by itself when the upload lands.

It runs on `push` and not on `pull_request` deliberately: on a release PR the
pin naming an unpublished version is CORRECT, so running it there would be red
on every release PR and would teach everyone to ignore it. **It needs network,
and that is the point** — PyPI's state is the fact being asserted and nothing
in the tree can answer it; one unauthenticated GET, no secrets, `contents:
read`. **A PyPI outage is not a release defect**: if the index cannot be
reached the job prints `COULD NOT ANSWER` and exits 0, because a gate that
cannot tell "the version is missing" from "I could not look" is a gate that
gets muted. Both branches were executed before shipping — green against the
published `1.6.0`, red against this release's unpublished `1.6.1`.

**`streamlit_app/requirements.txt` bumps to `==1.6.1` and the pin stays an
equality.** The 1.5.0 S6 ruling is re-affirmed above rather than re-opened, so
the outage window returns on merge — now with a named, timestamped red instead
of silence. **The window closes with the `deploy`-branch settings change, not
with this PR.**

### T3 — four claims that were true when written and are not now

1. **`streamlit_app/utils.py`** asserted `_scoring_attrs_only` and
   `_IDENTITY_KEYS` were *"unchanged"*. **Both changed in the same commit that
   added the paragraph**: the filter went `v not in ("", [], {}, None)` →
   `not _is_blank(v)` (1.6.0 T0), and the frozenset gained `contact_name`,
   `contact_email`, `governance_board_members` and
   `governance_community_representatives` (1.6.0 T3). Both changes are safe and
   both WIDEN the strip; the sentence claiming they had not happened was not.
   **Corrected in both places it appears** — the `UploadedIdentity` docstring
   and the neighbouring comment 340 lines below — because fixing one instance
   of a statement and leaving the other is the shape this release is about.
2. **`tests/pinned_constants.txt`'s 1.6.0 WAIVE row contradicted itself**:
   *"Filed WAIVE and not KNOWN"* followed by *"Filed KNOWN rather than
   pinned"*. The second now reads WAIVE, which is what the row is.
3. **`CHANGELOG.md:130` read `9a2d584..HEAD`.** A `HEAD` endpoint in a shipped
   release note silently re-targets on every subsequent commit — 1.5.1's did
   exactly that. Pinned to **`fc34af5`** (tag `v1.6.0`), and a hash rather than
   the tag because `test_the_changelogs_rendered_baseline_delta_matches_the_
   tree` matches `[0-9a-fA-F]{7,40}`: a tag name would stop being parsed, and a
   claim that stops being parsed stops being checked. Re-derived at the pin —
   53 insertions, 68 deletions, unchanged.
4. **A v1.1 upload reported two missing fields with no way to act on them.**
   1.6.0 T3 added four CDE Profile columns and bumped the sheet to v1.2; a v1.1
   workbook still loads and simply supplies neither `contact` nor `governance`.
   Measured: those two are then the **only** completeness issues reported, and
   the message is the same one a YAML profile gets — which sends a CDE looking
   for a cell that is not in the file it is holding. **The validation is not
   changed**: the fields ARE missing and the check is telling the truth. Page 1
   now adds the one fact the check cannot know, beside the existing disclosure,
   read off the issues actually emitted so it cannot fire for a YAML profile or
   for a v1.2 upload that left the cells blank.

### T4 — the membership shape, in the two places it survived

`core/cde.py:180` (`data.get(key) in ("", [], {}, None)`) and `:221`
(`v == blank for blank in (…)`) carried the identical shape that crashed page 1
in 1.6.0's T0. **Executed against production numpy 2.5.2: both raise the same
`ValueError: The truth value of an empty array is ambiguous`.**

**Currently unreachable** — their only input is `yaml.safe_load` output, which
is plain Python — and **fixed anyway**, because T0's version was latent in
exactly the same way right up until the template told a CDE to leave four cells
blank.

**RULED: `_is_blank` MOVES; it is not copied.** It lived in
`streamlit_app/utils.py`, which the library cannot import. It now lives in
`nmtcapp/core/cde.py`, where both call sites are, and `streamlit_app/utils.py`
imports it from there under the same name — that module already imported from
`core.cde`, so this adds no new coupling. **One definition, two input paths**,
and "absent" and "blank" can no longer come to mean different things on the two
paths a CDE can take. `False`, `0` and `0.0` still survive on both; verified by
execution, along with the loader's end-to-end behaviour on plain-Python input.

### Release bookkeeping

`FLOOR` **840 → 860**, and the freshness gate announced it before this file was
opened — the ninth consecutive cycle in which that number was caught by a check
rather than by somebody re-reading the comment beside it. 840 sat exactly on
its band's lower bound, so T1's new gate pushed the bound past it.

**Re-derived from a real sdist**, not typed: pristine clone with no egg-info,
`python -m build --sdist`, the tarball installed with `[dev]` into a fresh
venv, only `tests/`, `streamlit_app/`, `README.md` and `pyproject.toml` copied
out of it into a directory with **no `nmtcapp/`**, `import nmtcapp` confirmed
to resolve to site-packages, and the breakdown read off the junit report rather
than off the terminal:

```
collected under -m "not wheel"   1,782
skipped in the sdist               -57
EXECUTED                         1,725
half                               862.5
rounded down                       860
```

The tarball ran **clean**: 1,725 passed, 57 skipped, 1 deselected, zero
failures. Band `[860, 891]`.

**SKIP HEADROOM IS STILL EXACTLY ZERO AND WAS NOT BOUGHT.** The same run
skipped exactly **57**, the value `MAX_SDIST_SKIPS` already carries and the
same 57 the 1.5.4, 1.5.5, 1.5.6 and 1.6.0 derivations measured. The one test
module this release adds **skips nothing, by design**: its five cases with
nothing to assert are a filtered parametrize and not a `pytest.skip`. Verified
by reading the per-module breakdown rather than trusting the total —
`test_one_ruling_on_prior_awards` appears nowhere in it. The ceiling was not
raised, and the fact that nothing machine-enforces the measured skip count
against the constant is recorded open for the fifth time.

Published test count **1,743 → 1,783** in `README.md`, `CONTRIBUTING.md` and
`streamlit_app/app.py`. `CLAIMED_NEW_TEST_MODULES` 31 → 32.

---

## [1.6.0] — 2026-08-25

**MINOR. It changes what the generated document CONTAINS.** No score formula,
weight, band or grade threshold moves; scores move because inputs the tool was
throwing away now reach it, and every movement is named below with its cause.

### T0 — a live crash on the recommended path, found while reproducing T1

The shipped blank template's CDE Profile sheet says, in its own row 5, that the
four starred cells *"can be left blank — they will be computed automatically
from the per-project flags"*. Doing that ran `upload_handler`'s derivation,
which returns `np.float64`. `_scoring_attrs_only` filtered blanks with
`v not in ("", [], {}, None)`; `in` compares by equality, and
`np.float64(0.79) == []` is an **empty array**, not `False`. Page 1 caught the
`ValueError` in its `except Exception` and called `st.stop()`, so a CDE that
followed the template's own instruction saw

    Failed to read file: The truth value of an empty array is ambiguous.

and nothing else. **Fixed at the source** (`float()` where the scalar is
produced) and the filter is hardened independently (`_is_blank`), because a
filter a value can crash is a filter the next value will crash. No existing
fixture reached it: every one either hand-wrote Python literals or uploaded
`pipeline_sample.xlsx`, whose starred cells are all filled.

### T1 — one root cause behind four symptoms: identity never reached `CDEProfile`

1.5.7 routed the round and the allocation past the identity strip. It routed
nothing else. A CDE that typed its name into the template's own **CDE Name**
cell got a federal filing draft that said `(your CDE)` **eight times**, written
to `user-upload_application.md`, with `certification_date`, `mission` and
`target_markets` reported missing by a completeness check that was telling the
truth about a strip that had discarded them.

`UploadedIdentity` is the third destination, alongside the scoring bag and
`Application`. **The strip is unchanged and `_IDENTITY_KEYS` is unchanged.**
Identity lands on `CDEProfile`'s own attributes and never in `.extra`, so the
1.1.5 defence — Riverbend's `has_prior_reporting_issues` reaching
`sections/base._compliance_statement` — is intact, and is now asserted
directly rather than implied.

**T1b, both seams the 1.5.7 audit named on this code, ruled:**

* `is_demo` was supplied twice and nothing checked the two agreed, so
  `assert_not_sample_identity` was bypassable. `UploadedCDEProfile` now carries
  the `is_demo` it was read with and `get_or_create_app` asserts the match.
* **Dual-shape acceptance is removed.** After T1 the function cannot redo the
  read safely — doing so needs an `is_demo` it receives separately, which *is*
  the first seam — and a dict caller would silently lose identity, the 1.5.6
  defect one field wider. `streamlit_app` is not shipped (`pyproject` packages
  `nmtcapp*`), so this is an app-internal signature, not a public API break.

Removing the dict shape surfaced a defect it had been masking: `_has_extra`
read `bool(scoring_attrs)`, so a sheet stating **only** a round stripped to an
empty bag and the re-supply branch dropped the fact entirely.

**T1c — an absent value is disclosed, never rendered blank.** `"certified …
by the CDFI Fund on ."` and `'stated mission is: ""'` are fixed on their own
terms rather than declared solved by T1. A fourth candidate was **checked, not
assumed**: `Primary geographic targets` reads the pipeline's states and was
never a symptom. And T1 *escalates* one — `"has received 0 NMTC allocation
awards totaling $0"` was a sentence about a placeholder and is now a sentence
about a named CDE that may have declared a count two cells away, in Sections C
and E; both now disclose the disagreement instead of asserting either side.

### T2 — the readiness disclosure, ruled on PLACEMENT

**The round's leading option — remove the grade from the documents — is
rejected, on a measurement.** Only `markdown_builder` ever rendered
`narrative_withdrawal_note()`. `word_builder`, `pdf_builder` and
`excel_builder` render the grade and `readiness_weights_note()` and nothing
else. So the four "same" documents **already disagreed by ~700 words** about
the same number, and three of the four were already at the fallback.

The 700 words are not the grade's disclosure. `readiness_weights_note()`
discloses the **grade** — whose weighting, uncalibrated, no Fund referent,
predicts nothing — and stays, beside the claim, on all four surfaces.
`narrative_withdrawal_note()` discloses a **different** claim: *this tool
declines to advise you, and here is what it deducted anyway.* A CDE asks that
while deciding what to change; a Fund reviewer scoring a filing does not. It is
already answered where it is asked — `1_Pipeline_Analyzer.py` renders the full
table through `wrap_note`, and `nmtcapp analyze` prints it. **Nothing moved;
one surface stopped repeating it.**

**Withdrawn, not silently emptied** (this package's own precedent, 1.5.1 and
1.5.2). `readiness_narrative_pointer()` is the one statement, read by all four
renderers, never restated. It carries **no release number and no Python call**:
those, with the recital of what earlier releases withdrew, are roughly half the
block they replace, and they are changelog and developer documentation.
`Application.recommendations()` no longer appears in a federal filing draft.

Out of scope and untouched: what the composite **computes**.

### T3 — the two input paths now agree, and the template says so: **v1.1 → v1.2**

YAML collected all eight `REQUIRED_CDE_FIELDS`; the xlsx CDE Profile sheet
collected six — `contact` and `governance` had **no columns at all**, so the
recommended path guaranteed its own incompleteness. **Ruled add, not
stop-requiring:** dropping them would make the paths agree by weakening the
definition and turn `REQUIRED_CDE_FIELDS` into "the one list, except on the
recommended path" — the drift the constant's own comment exists to prevent.
Four columns (`Contact Name`, `Contact Email`, `Board Members`, `Community
Representatives`) under a new **Contact & Governance** banner.
`CDE_PROFILE_COLUMNS_FOR_REQUIRED_FIELD` is derived from the one list and gated
against both shipped workbooks. **v1.1 files still load**, supplying neither.

### The A/B, and every score that moved

One filled scaffold, the same file both sides, `9a2d584` vs this tree:

| | `9a2d584` | 1.6.0 | why |
|---|---|---|---|
| `(your CDE)` in the document | **8** | **0** | T1 |
| `completeness` | 0.0 | **100.0** | 3 fields T1 restored + 2 T3 added; `check_completeness` finds 0 issues, 0 warnings |
| `validation_pass_rate` | 0.0 | **56.7** | the same 5 issues left the penalty: `2/3×100 − min(50, 1×10)` |
| readiness composite | 58.2 | **68.9** | `+100.0×0.05` and `+56.7×0.10` — no formula changed |
| readiness grade | C | C | both inside the same band |
| `eligibility_quality` · `distress_concentration` · `geographic_diversity` · `impact_metrics` | 60.0 · 75.6 · 100.0 · 46.6 | **unchanged** | identity feeds no scorer |
| win aggregate base / with priority / tier | 73 / 81 / Not Qualified | **unchanged** | **this is the proof identity did not reach the scoring bag** |
| all three win sections and every sub-score | — | **unchanged** | as above |

> **53 insertions, 68 deletions** in `tests/rendered_baseline/`, measured
> `9a2d584`..`fc34af5`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(markdown −28/+1 is the withdrawal block becoming the pointer; word +1 and
> excel +1 are the pointer arriving on surfaces that never carried the block;
> pdf +50/−40 is the pointer's six lines plus repagination, 23 pages to 24,
> with no content line removed — verified by diffing the two projections with
> page markers stripped.)*
>
> *Endpoint pinned in 1.6.1 (T3). This read `9a2d584`..`HEAD`, and a `HEAD`
> endpoint in a shipped release note is a claim that silently re-targets on
> every subsequent commit — 1.5.1's did exactly that and turned its own
> paragraph false without anyone editing it, which is why that one now names
> `fde3eca`. `fc34af5` is the commit this was measured at — tag `v1.6.0`,
> which did not exist when the claim was written and does now. A hash and not
> the tag because `test_the_changelogs_rendered_baseline_delta_matches_the_
> tree` matches `[0-9a-fA-F]{7,40}`: a tag name here would stop matching, and
> a claim that stops being parsed stops being checked. Re-derived at the pin:
> `git diff --numstat 9a2d584 fc34af5 -- tests/rendered_baseline/` gives 53
> insertions and 68 deletions, unchanged.*

The rendered-string sweep is unchanged in shape, and 293 constants are swept
(279 as this entry shipped, restated at 1.7.0 for the R1 constants, again at 1.7.1 and at 1.7.2 — at 1.7.1 first for
`PIPELINE_COLUMN_COUNT` and the five `pdf_builder` layout constants, then for R11's
`_disclosure.LOWER_BOUND_CLAUSE`; 237 at 1.5.7; this release adds
`upload_handler.CDE_PROFILE_COLUMNS_FOR_REQUIRED_FIELD`, waived, for 238 as
shipped — restated to 250 at 1.6.2, which splits the round-provenance
published-status boolean into twelve net new constants, to 268 at 1.6.4,
which carries the NOAA's Table 1 as seventeen net new constants, and to 270
in the 1.6.4 fix round, which adds `CITED_ROUND_TIMELINE` and
`RECHECK_CADENCE_DAYS`. The count is
gate-asserted against the CURRENT tree by
`test_the_changelogs_sweep_figures_match_the_tree`, so it is maintained
forward rather than frozen at what shipped).

---

## [1.5.7] — 2026-08-24

**PATCH. No public names change, no score moves, no new methodology.** Verified
by A/B against `a9c9f23` on the same upload: every readiness component, both
win-probability aggregates, all three section sub-scores, the tier, the
composite, the competitive tier, the optimizer's objective and alignment
scores and every validation count are **byte-identical**. Exactly three fields
differ, and all three ARE the fix:

| field | `a9c9f23` | 1.5.7 |
|---|---|---|
| `application_round` | `None` | `CY2026` |
| `requested_allocation` | `65000000` | `48000000.0` |
| `allocation_is_stated` | `False` | `True` |

**THE DEFECT. A CDE filled in the template's own "Requested Allocation ($M)"
and "Application Round" cells. The page told it that it had supplied neither —
and then used `$65,000,000` in its own arithmetic.** Three statements from one
upload supplying `CY2026` and `48`:

```
Application round:    not specified — CDE to state
Requested allocation: not supplied [CDE TO COMPLETE]
⚠ Total pipeline QEI (30,200,000) is below the requested allocation
  (65,000,000) — pipeline undersized
```

The first two were false. The third used a number the CDE never typed.

**THE MECHANISM WAS AN ORDER OF TWO CALLS, AND NOTHING ENFORCED IT.**
`load_uploaded_pipeline` returns ONE dict serving TWO destinations: a
scoring-attribute bag that merges into `CDEProfile.extra`, and two facts —
the round and the requested allocation — whose destination is `Application`.
`get_or_create_app` read both BEFORE its own `_scoring_attrs_only` strip, and
its comment said so. `pages/1_Pipeline_Analyzer.py:237` called that same strip
ONE LINE EARLIER and **rebound the name**, so line 276 handed over a dict
already emptied. `Application` then fell back to
`_UNSTATED_ALLOCATION_PLACEHOLDER`.

**WHY EVERY GATE MISSED IT — AND WHY IT IS A NEW SHAPE ON THE LEDGER.**
`tests/test_streamlit_upload_profile.py` has EIGHTEEN tests over exactly this
behaviour, including `test_an_upload_that_states_its_round_has_it_honoured`
and `test_an_upload_that_states_its_allocation_has_it_honoured`. They pass.
They have always passed. **They are correct.** Every one of them hands the
function a dict that STILL CONTAINS THE KEYS, because the test author wrote
the dict by hand. The page hands it a dict already emptied.

**The tests construct the input the function wants. The page constructs the
input the function gets.** This is not a dead assertion and not a detector
wired to its own subject: it is a correct unit with a correct test, called in
an order that makes both irrelevant. No unit test over `utils` can see it.

**THE FIX IS A TYPE, NOT "READ EARLIER".** Reading earlier repairs this caller
and leaves the trap armed for the next one. `UploadedCDEProfile` (frozen
dataclass) and `read_uploaded_cde_profile()` perform the strip and the two
reads together, in the only correct order, in one place; the facts then travel
on their own fields where no caller's strip can reach them.
`get_or_create_app` accepts either shape, so the eighteen existing tests keep
passing unchanged and a raw dict is still read-then-stripped internally.

**THE BLAST RADIUS WAS ALL THREE PAGES, VERIFIED BY DRIVING THEM.**
`2_Win_Alignment_Scorer.py:65` and `3_Pipeline_Optimizer.py:99` call
`get_or_create_app()` with no arguments and reuse the `Application` page 1
stored in `st.session_state` — measured as the IDENTICAL object (same `id()`),
not inferred from the two lines. Both therefore scored against `$65,000,000`
and a `None` round. The single fix on page 1 repairs all three.

### Also fixed

- **The `$` delimiter, live again in the validation warnings.**
  `completeness_check.py:101` and `consistency_check.py:148` each carry TWO
  `$` in ONE body, and `pages/1_Pipeline_Analyzer.py` rendered them raw, so
  micromark's `singleDollarTextMath` paired the delimiters, ate both and
  re-typeset the run between: `(30,200,000)isbelowtherequestedallocation
  (65,000,000)`. Routed through `md()`. `consistency_check.py:95` (QLICI >
  QEI) shares that render line and is covered by the same change.
  `3_Pipeline_Optimizer.py:154` renders `infeasibility_reason`, whose producer
  emits two `$` — routed through `md()` too, and recorded as **latent rather
  than live**: the page exposes no `min_total_qei` widget, so that branch is
  not currently reachable from the UI. **Measured, not assumed.**
- **Both shipped workbooks offered `CY2025`, a round the CDFI Fund has never
  run** — in `Valid Values`, in a data-validation dropdown, and (in
  `pipeline_sample.xlsx`) in the stated round cell. A text `grep` cannot see
  any of it: `.xlsx` is zipped XML, and every sweep this package runs reads
  its trees as TEXT. The dropdown is invisible to `openpyxl`'s cell iteration
  as well, so the new gate reads the RAW XML of every zip member.
- **The Excel template's row-2 "Identity" banner spanned columns 1–11**,
  including `Requested Allocation ($M)` and `Application Round`. Neither is
  identity. This is the ORIGIN of the mirrored `_IDENTITY_KEYS` that produced
  both this release's defect and 1.5.5's; the banner now stops at column 9 and
  the two request columns carry an `Application Request` banner of their own.

### Gates added

- `tests/test_streamlit_page_drive.py` — the first test in this package to
  drive the REAL Streamlit pages through `AppTest`, upload a workbook and
  assert on RENDERED text. **Proved RED against `a9c9f23`: 7 of its 15 tests
  fail there.** It stubs only `st.file_uploader`'s return value, because
  `pip install ".[dev]"` on PYTHON 3.9 — in this repository's CI matrix —
  resolves `streamlit==1.50.0`, whose `AppTest` has no `FileUploader` class at
  all. Measured on 3.9.25. Using the widget accessor would have required a
  `skipif` on a quarter of the matrix; **this gate skips nowhere.**
- `tests/test_shipped_workbook_xml.py` — reads both shipped workbooks as
  zipped XML. **Proved RED against `a9c9f23`: 6 of its 8 tests fail there.**

### Recorded, not fixed

- **`completeness` is pinned at 0.0 for every upload, and its ceiling through
  the xlsx path is 60.0.** `_completeness_score` is `100 − 20 × issues`; the
  neutral profile an upload builds fails five required fields, so it floors.
  Three of them (`certification_date`, `mission`, `target_markets`) are on the
  CDE Profile sheet but stripped as identity; **`contact` and `governance` the
  template never collects at all**, so no xlsx upload can ever clear them. It
  is NOT structurally unreachable — a library caller supplying all eight
  fields scores 80.0 — so this is a finding about the composite and the
  template, not a quiet patch. A component weighted 5% is unreachable through
  the path the app calls recommended.
- **~~The xlsx path can never supply `qlici_amount`.~~ RETRACTED in the audit
  close below — the claim was false and it shipped to users.** What is true is
  narrower: `_XLSX_PIPELINE_COL_MAP` has 28 entries and none maps to
  `qlici_amount`, so a column headed `QLICI ($M)` is never renamed and every
  *template-as-shipped* upload takes the substitution branch. It does NOT
  follow that the path can never supply the figure. See below.

### Audit close — a false paragraph shipped, and is deleted

**`streamlit_app/pages/1_Pipeline_Analyzer.py` shipped a user-facing paragraph
that is false as executed.** The `if _no_qlici:` warning told the CDE that
**"The Excel v1.1 template cannot carry this column"**, that "no .xlsx built
from it can supply the figure", and that the remedy was to **upload a CSV
instead**. All of it is removed. The closing instruction is **1.5.6's,
restored verbatim** — *"Add a `qlici_amount` column and re-upload before
filing"* — which is followable on **both** paths. **Reverted, not rewritten.**

**The premise was generalised from one header spelling.** The 1.5.7 build
prompt offered as proof: *"adding a `QLICI ($M)` column: the supplied flags
stayed `False`."* That experiment is real and it proves nothing about the
general claim. `QLICI ($M)` is not in `_XLSX_PIPELINE_COL_MAP`, so nothing
renames it — but `_read_pipeline_sheet_from_wb` reads `ws.max_column` with
dynamic headers and renames **only** mapped display labels, so an *unmapped*
column passes through untouched. Measured on a workbook built from the shipped
`pipeline_template.xlsx`:

```
header 'QLICI ($M)'     -> supplied=False  qlici=8500000.0
header 'qlici_amount'   -> supplied=True   qlici=7500000.0
```

**There is no 28-column restriction anywhere.** The sheet does define 28
columns and none is QLICI — both true, and neither implies the conclusion
drawn from them.

**The advice compounded the error.** `CDE Profile` is an xlsx *sheet*; CSV
cannot carry it. So the banner's own recommendation discards the two facts
**this release exists to preserve**. Measured on the CSV path:

```
qlici supplied      = True
application_round   = None      -> disclosed as not specified
requested_allocation= None      -> $65,000,000 placeholder
```

A release whose subject is *"the uploaded round and allocation survive the
identity strip"* shipped a banner routing CDEs onto the one path that drops
both — and it fired on **every** template-built xlsx upload, because the
template has no QLICI column and `_no_qlici` is therefore always non-empty.

**No gate asserted the deleted claim.** Verified by grepping all of `tests/`
for its distinctive phrases before and after deletion: zero hits. `FLOOR`
stays **790**, `MAX_SDIST_SKIPS` stays **57**, collection unchanged at 1641.
`git diff 72f0008 -- nmtcapp/` is empty — this round is text only.

### Recorded, not fixed — the units trap that makes this a revert

- **A hand-added `qlici_amount` column in an `.xlsx` is not unit-converted,
  and that is why the banner was reverted rather than rewritten.**
  `_XLSX_MILLIONS_COLS` is `{"qei_request", "total_project_cost"}` only. A CDE
  who adds `qlici_amount` beside the template's `QEI ($M)` column, follows
  that column's visible convention, and writes `1.5` gets **`$1.50`** —
  silently, in a federal filing. Measured: `qlici_amount=1.5` → `qlici=1.5`.
  **This is PRE-EXISTING and latent: nothing currently tells anyone to add
  that column.** A banner that taught the xlsx column would create the
  exposure, which is the coupling — a rewrite could not be written safely
  without also gating the units, and this round is not scoped to touch code.
  **Deferred to 1.6.0.**

---

## [1.5.6] — 2026-08-23

**PATCH. No public names change, no score moves, no new methodology.** Verified
by A/B against `111541f`: every sub-score of both scored sections, both
priority-point sub-scores, both aggregates, the tier, the readiness composite,
its grade and all six component scores are **byte-identical**, with the
application round both set and unset. `git diff 111541f -- nmtcapp/` is
**empty** — this release changes `streamlit_app/` and `tests/` only.

**THE DEFECT. `nmtc-application-builder.streamlit.app/Pipeline_Analyzer` raised
`AttributeError` and the entire readiness section did not render.** Validation
results, the round and the allocation rendered fine; the chart below them was
gone. The traceback ended at `readiness_chart.py` line 84:

```
renderer = fig.canvas.get_renderer()
```

**`get_renderer` IS NOT PART OF MATPLOTLIB'S PUBLIC `FigureCanvasBase` API.**
It is supplied by particular backends. `FigureCanvasAgg` has it;
`FigureCanvasBase`, `FigureCanvasSVG`, `FigureCanvasPdf`, `FigureCanvasPS` and
`FigureCanvasTemplate` do not — measured in this repository, not read off a
changelog. Asking for it was never safe, whatever the runtime happened to
supply on any given day.

**BOTH LINES HAD TO GO, AND THE FIRST IS THE EASY ONE TO MISS.**
`FigureCanvasBase.draw()` is a **no-op**. On a canvas without `get_renderer` it
succeeds *silently* while drawing nothing, so replacing only the renderer
lookup would have left the measurement loop reading text that had never been
laid out — a green suite over a chart with the annotation back on top of a bar.
The fix is `fig.draw_without_rendering()` followed by
`annotation.get_window_extent()` with no renderer argument, which is the form
matplotlib's own docstring prescribes and which routes through matplotlib's
backend-agnostic `_get_renderer` helper.

**THE MEASUREMENT LOOP SURVIVES UNCHANGED.** Its docstring is right that the
annotation's height in data units is a function of the y-limit being chosen and
that solving it by measurement beats assuming it. Only how it obtains the
renderer changed. **The numbers did not move:** on Agg the boxes the new form
returns are **bit-identical** to the old, the solved y-limit is the same
`6.598315` to six places, and the gate's recorded 10.26 px minimum clearance is
unchanged. No rendered baseline was regenerated.

### The gate was green the entire time, and why

`tests/test_readiness_chart_geometry.py` measures real bounding boxes across 38
component shapes and **passed through this**, because its second line of setup
is `matplotlib.use("Agg")` — **the one canvas on which this defect is
invisible**. It then measured that canvas very carefully. Six of its own call
sites asked for a renderer exactly the way line 84 did.

**That is this cycle's recurring shape for the eighth time across 1.5.4 and
1.5.5: the gate and the surface looking at different objects.** 1.5.5's version
was a page gate measuring a module the page had stopped importing. This one is
a canvas gate measuring a canvas the runtime does not necessarily hand over.

The gate now:

- builds the chart through the real entry point on **every canvas matplotlib
  ships** (`svg`, `pdf`, `ps`, `template`) and asserts it does not raise, with
  the premise — that these canvases really lack `get_renderer` — asserted
  rather than assumed, so the test cannot go quietly vacuous;
- asserts the reserved headroom still **solves** on every canvas with real text
  metrics, not merely that nothing crashes;
- forbids the assumption structurally: an AST walk of `readiness_chart.py` for
  any attribute access named `get_renderer`, which survives a rename of the
  local variable and a change of call style;
- measures through the same renderer-free public API the module now uses.

**None of the new parametrisations can skip** — all five backends ship inside
matplotlib and need no optional dependency. The sdist skip count is unchanged
at **57**.

### What this release does NOT establish

**The crash was NOT reproduced outside Streamlit Cloud, and this entry does not
claim it was.** A Python 3.12 environment built from `streamlit_app/
requirements.txt` — resolving matplotlib 3.11.1, streamlit 1.62.0, the same
versions Cloud reports — renders the chart **cleanly** under Agg, under the
default backend, inside a worker thread, and under the real Streamlit
`ScriptRunner` via `AppTest`. Every one of those is green.

**So WHY Cloud supplied a canvas without `get_renderer` is unestablished.** The
fix removes the *assumption*, not the unknown. The new gate asserts "does not
depend on backend-private API on any canvas" and deliberately **not** "Cloud is
fixed" — nothing in CI can assert the second, because there is no Streamlit
Cloud in CI and this repository has no way to put one there.

### Recorded, not fixed

- **`streamlit_app/requirements.txt` is the deployment manifest and almost
  nothing governs it.** Streamlit Cloud installs from this file, not
  `pyproject.toml` — the deploy log says so explicitly, having detected both
  and chosen. It floors `streamlit>=1.28.0`, **below `st.pyplot(...,
  width="stretch")` which the pages call**, and `matplotlib>=3.5`, looser than
  `pyproject.toml`'s `>=3.7`. 62 packages resolve from it unbounded, including
  `pandas 3.0.5`, `numpy 2.5.2` and `altair 6.2.2`, and Streamlit itself
  overrode `pyarrow 25.0.1` → `24.0.0` citing a known segfault.
  `test_streamlit_deployment_pin.py` governs exactly one line of it. **The
  bound decision is its own round.**
- **`findfont: Failed to find font weight 500` and `600`.** `chart_style.py`
  sets `axes.labelweight: "500"` and `axes.titleweight: "600"`; matplotlib
  falls back to 400 and 700. The chart's typography silently degrades. **This
  reproduces locally, so it is not Cloud-specific** — and it is not the crash.

---

## [1.5.5] — 2026-08-23

**PATCH. No public names change, no score moves, no new methodology.** Verified
by A/B against `81c03d5`: every sub-score of both scored sections, both
priority-point sub-scores, both aggregates, the tier, the readiness composite,
its grade and all six component scores are **byte-identical**, with the
application round both set and unset.

**THE THESIS. 1.5.4 shipped with 1,422 tests collected and 1,421 green, through
a hostile audit and an audit close. Then someone opened the running app and
found five defects in twenty minutes.** Every one of them is a defect in what
the tool **RENDERS**, and every one was invisible to a test that reads the
**SOURCE**. The gates verify that a statement is *made*. Nothing verified what a
person actually sees. T6 is this release's actual deliverable; T1–T5 are the
five sites that proved it was needed.

Every finding below was **reproduced against the running 1.5.4 app in a browser
before it was fixed**, and each reproduction is stated with the fix.

### T1 — `Application round: CY2025` named a round that has never existed

**Reproduced.** `streamlit run streamlit_app/app.py` → Pipeline Analyzer → Run
Analysis renders `Application round: CY2025`, directly below a provenance
paragraph correctly saying CY 2024-2025. `Application.__init__` carried
`application_round: str = "CY2025"` as a **default**, so it reached the
generated documents too.

**There is no CY2025 round.** The encoded instrument is the **CY 2024-2025**
Application (opened 19 Nov 2024, closed 29 Jan 2025, awarded 23 Dec 2025 at
$10 billion); the upcoming round is **CY 2026** (announced 12 Aug 2026 at
$5 billion, not yet open). This package's own `data/historical_awards.
NMTC_AWARD_ROUNDS` has no `CY2025` key.

**THE PROMPT'S PREMISE WAS CHECKED BEFORE IT WAS IMPLEMENTED.** Read off the
code rather than assumed: `sections/section_a_business` renders "targets a
{round} award", the four renderers render "allocation for {round}", and
`core/upload_handler` maps a user-supplied "Application Round" column onto it.
It is unambiguously the round the CDE is **filing into** — the user's fact — so
the ruling applies.

**THE RULING: no default may invent it; the absence is disclosed.** Default
becomes `None`; `core/application_round` renders three shapes — a labelled-field
value (`not specified — CDE to state`), a standalone value (`Application round
not specified`), and a narrative clause that **disappears** rather than
degrading. A document generated without the field says so on its title page, in
Section A, and in the Excel metadata strip, and names no round anywhere.

**The two rejected alternatives.** *Requiring* it breaks `Application(cde,
allocation)` — the two-argument form in this package's own class docstring, the
README, `docs/reference/api.md` and dozens of tests — and a breaking API change
is not a patch. *Defaulting to CY 2026* replaces a false claim with an
**unverified** one about the reader's own submission: a CDE preparing CY 2027,
or re-running a closed round, would be handed the wrong round silently. 1.5.2's
precedent is that REMOVING a false claim ships as a patch; ADDING an assertion
does not. **This release removes one and adds none.**

**FULL CONSUMER LIST, all checked.** `core/application.py` (ctor default,
`ApplicationAnalysis.application_round` type, `summary()`, `to_dict()`,
`score_win_probability()`, `recommendations()`) · `intelligence/win_probability.
score()` default · `renderers/pdf_builder` ×6 (two footers, details table, three
executive summaries) · `renderers/word_builder` ×5 · `renderers/markdown_builder`
×4 · `renderers/excel_builder` ×3 · `sections/section_a_business` ×1 ·
`streamlit_app/pages/1_Pipeline_Analyzer` ×1 · **`streamlit_app/app.py` ×1 and
`streamlit_app/utils.py` ×1 — the home page, which the brief did not list and
which was found by reading the running app** · `core/upload_handler` (input
mapping, unchanged) · baselines `tests/rendered_baseline/{markdown,word,excel,
pdf}.txt` and `tests/cli_baseline/analyze.txt` · twelve test modules and
`tests/conftest.py`.

**WHY IT CANNOT MOVE A SCORE, and a false doc claim removed with it.**
`WinProbabilityModel.score` accepts `application_round` and **never reads it** —
the parameter appears nowhere in the method body. `docs/reference/api.md` said it
was "used for display and acceptance rate lookup". **That was false**:
`get_overall_acceptance_rate(rounds=4)` takes a COUNT of recent rounds, not a
round label, and no lookup in this package is keyed on the field. Corrected.

**Test fixtures were carrying the literal too** — twelve modules and
`conftest.py` passed `application_round="CY2025"`, so the fixtures perpetuated
the nonexistent round in the code a future reader copies. All now pass
`"CY 2026"`. The entire rendered-baseline diff is that substitution and nothing
else, which is the evidence that the round-supplied path is structurally
unchanged.

**Not done, deliberately: `nmtcapp analyze` still has no `--round` flag.** The
CLI never had one — it silently asserted the false default — so removing the
default costs a CLI user no capability they had. Adding the option is a new
feature and belongs in 1.6.0.

> **43 insertions, 43 deletions** in `tests/rendered_baseline/`, measured
> `81c03d5`..`9a2d584`, in `excel.txt`, `markdown.txt`, `pdf.txt` and `word.txt`.
> *(Every changed line is the fixture's round label, `CY2025` → `CY 2026`, and
> nothing else — which is the evidence that the round-SUPPLIED rendering path is
> structurally unchanged. The unsupplied path is not in the baseline at all,
> because every baseline fixture supplies a round; it is asserted instead by
> `tests/test_application_round.py::TestRenderedSurfaces`, which renders a
> document from an Application with no round.)*

`tests/cli_baseline/analyze.txt` moves 4/4 — the `Round:` line in each of the
five analyzer states, four of which render it.

### T2 — a disclaimer destroyed by a data label

**Reproduced in Chrome.** On the readiness bar chart the threshold annotation
rendered as:

```
This tool's grade-B cut (70)
not a CDF=80.0d threshold
```

The Completeness bar's value label was drawn on top of the annotation.
`This tool's grade-B cut (70)` — **the claim** — survived.
`not a CDFI Fund threshold` — **the disclaimer** — did not. Same asymmetry 1.5.3
found when the deduction table was truncated: when rendering degrades, the
qualifier is what degrades.

**And it was data-dependent**, which is why 1,422 tests, a hostile audit and an
audit close all missed it: the annotation sat at x = 70.5 at the top of the data
area, and the collision happened only because that pipeline's Completeness
component scored 80.0, putting its label at x = 81.

**Fixed geometrically, not cosmetically.** The chart moved to
`streamlit_app/readiness_chart.py` — it could not be gated on geometry inside a
page body. The annotation is now anchored at the top of the axes and the axes
top is **raised by measurement** until the annotation's rendered box clears the
topmost bar (`_fit_annotation_headroom`). A fixed category-unit headroom was
tried first and **failed under measurement**: the annotation's height in data
units is a function of the y-limit being chosen. Value labels are drawn at bar
centres, strictly below bar tops, so clearing the bars clears every label at
every data value.

**Measured, both layouts, over 38 component shapes:** 1.5.4's placement collides
on **29 of 38**; the new placement on **0 of 38**.

### T3 — the dollar signs were being eaten

**Reproduced in Chrome, and the brief's mechanism corrected.** The round-
provenance paragraph rendered on all three Streamlit pages as "awarded 23 Dec
2025 with **10 billion** in allocation authority … the CDFI Fund has announced
that CY 2026 will make **5 billion** available". Ten billion *what*. In a
federal-allocation disclosure the unit is not decoration.

**The brief guessed KaTeX. It is not KaTeX.** The live DOM contained **zero**
`.katex` nodes. What the run became was a bare
`<code class="language-math math-inline">` — micromark's inline-math node with
no KaTeX pass applied, which is why the observer's "different typeface" was in
fact **monospace**. The cause is confirmed as inline math, from the tokenizer
shipped in the pinned Streamlit wheel (`micromark-extension-math`'s `mathText`
construct, `singleDollarTextMath` defaulting to **true**): one `$` opens, the
next matching `$` closes, both are consumed. The distinction does not change the
fix but it does change what the gate may claim to model, so it is recorded
rather than left as folklore.

**Fixed at the Streamlit boundary, not in the note.** `round_provenance_note()`
is ONE STRING READ EVERYWHERE — a `\$` baked into it would put a literal
backslash into a generated Word document. `streamlit_app/utils.md()` escapes at
each surface. The escape was **executed in a browser** against the pinned
Streamlit before it was adopted: `\$` renders as `$` and produces no math node,
on `st.markdown`, `st.info` and `st.caption` alike.

**THE SWEEP FOUND SIX SURFACES CARRYING AN UNESCAPED `$`; TWO WERE ACTIVELY
BROKEN.** The round-provenance note (three pages), and — **not in the brief, and
found by sweeping the rendered DOM of every page** — the historical-rounds note
on About & Methodology, which rendered "(142 allocatees of 216 applicants;
10 billion awarded of 19.2 billion requested)". The other four carry a single
`$` and were latent: harmless only until a second amount joins the same body.
All six are escaped.

### T4 — the engine nobody audited was still instructing

**Reproduced verbatim.** The Win Alignment Scorer's assessment line ended
"**Focus improvement on Business Strategy (43/50).**" — an instruction, to a CDE
that is already Highly Qualified, about a section that already passes.

**It had no arithmetic basis.** The aggregate is a plain sum (43 + 47 = 90), so a
point in Business Strategy is worth exactly a point in Community Outcomes. "Focus
on the lower one" is a house prioritisation rule and this package holds no data
on which section's points are cheaper to earn. 1.5.2 withdrew the composite's
instructions from `ReadinessScore` and the recommendation engine and did not
reach here; three audits scoped the *recommendations* and none scoped the
*assessment sentence*.

**THE BRIEF SUSPECTED THIS WAS WIDER THAN THE ONE BRANCH IT SAW. IT WAS.** All
four branches of `_build_peer_comparison` were swept:

- **Highly Qualified** — imperative replaced by the fact underneath it: Business
  Strategy sits **3 points above** the Fund's published 40-point section
  minimum, Community Outcomes **7 above**. Fund-sourced, arithmetically
  checkable, a disclosure. Both sections are named, because naming only one *is*
  the prioritisation.
- **Not Qualified — the branch a failing CDE reads, and the one nobody had
  looked at.** It ended "Significant pipeline or CDE positioning changes are
  needed before submission." Two defects in one sentence: *"Significant"* is an
  unquantified magnitude judgement this model has no basis for, and *"before
  submission"* advises against filing, which is not the tool's call — a CDE may
  submit what it chooses and the Fund decides. Replaced by the exact point
  shortfall to each missed threshold, which the branch was already computing and
  then burying under the imperative.
- **Top Tier** — already clean since 1.2.2 D4; now guarded against regression.
- **Partial** — "Restore nmtc-mapper data access and re-score…" **survives
  deliberately**, and a test asserts it does. It instructs about the tool's own
  data integrity, for which the tool has first-hand evidence. The principle bars
  instructions without a basis, not instructions.

**A latent defect found while rewriting.** The deleted line read
`{min(bs, co)}/{BUSINESS_STRATEGY_MAX}` — a hardcoded Business Strategy
denominator applied to whichever section was lower, so a weaker Community
Outcomes section printed over the wrong maximum. It never rendered wrongly
because both maxima are 50; it agreed **by luck**, like the three copies of
`Q25_QEI_BASIS_CLAUSE`. Gone with the line, with a source-level guard.

### T5 — the chart encoded a house band in colour, with no legend

**Reproduced.** Bars rendered green / blue / red by value with **no legend
anywhere**. The "unsourced house heuristic" caption covers the numbers; it said
nothing about the colour scheme — the one part of the chart a reader decodes
fastest was the one part with no disclosure attached.

**Ruling: label them, do not drop the colour.** The bands are not new
information — they **are** `schema.GRADE_THRESHOLDS`, which the same page
already prints in words as "Overall readiness grade". Dropping the colour would
remove a legible encoding of something the tool asserts anyway; labelling
discloses what was already being claimed silently. The legend is interpolated
from the constant (so it cannot drift), is placed **outside** the data area (a
legend inside would be one more artist competing with bars whose lengths are
data), and is titled **"This tool's readiness grade bands — not CDFI Fund
thresholds"**, because the Fund publishes no readiness score and therefore no
grade bands on this axis.

### T6 — the mechanism, and this release's actual deliverable

Two gates whose subject is **rendered output** rather than source. Each **states
its own scope limit in the file**, because an undeclared approximation is how the
proximity gate spent a release satisfiable from 69 characters away and how the
round-provenance gate spent three releases satisfiable by a comment.

**`tests/test_readiness_chart_geometry.py` — chart geometry.** Renders the
figure under Agg and asserts the annotation's bounding box intersects no value
label and no bar, across 38 component shapes chosen to walk every bar through
the annotation's neighbourhood. *Declares:* it does not run a browser; it does
not observe the rescale Streamlit applies to the served PNG (argued affine, not
measured — and said to be an argument); it sees only this one chart, and the
Optimizer and Scorer charts are Plotly and invisible to it; the spread is a
sample, not a proof over all inputs, which is why the fix it guards is
structural. **Proof of life:** the 1.5.4 placement is kept reachable behind
`legacy_layout=True` and `test_legacy_layout_collides` asserts it *still fails* —
so a gate that goes blind goes red rather than quietly green.

**`tests/test_streamlit_markdown_survival.py` — markdown survival.** Models
micromark's `mathText` construct, transcribed from the tokenizer in the pinned
Streamlit wheel, and asserts that the amounts, units and disclaimers each
surface's source specifies still reach the reader. *Declares:* it does not run a
browser, a JavaScript engine or Streamlit; it models inline math **only** —
emphasis, code spans, links, tables and HTML are not modelled; it sees nothing
geometric; it does not cover `st.metric`, `st.dataframe` or chart labels. **And
it declares the direction of its own error:** if real micromark would create a
span the model misses, the gate goes green on a broken page. So
`test_no_unescaped_dollar_on_streamlit_prose_surfaces` asserts a **stricter,
model-free** invariant alongside it — every currency `$` is backslash-escaped —
and a false green now requires both to be wrong at once.
`test_model_reproduces_the_1_5_4_defect` anchors the model to the string that
actually failed in Chrome.

**Both were proved RED against `81c03d5`** using the exact observed conditions:
the geometry gate on 29 of 38 shapes, the markdown gate on 6 assertions across
6 surfaces.

### `FLOOR` — re-derived the long way, and it caught its own new skip

`release.yml`'s `FLOOR` sat at **680**, exactly on its band's lower bound at
1.5.4, and this round adds four test modules.
`test_release_floor_is_derived_from_the_current_suite` went red before the
workflow was opened — the **fourth** consecutive round caught by a check rather
than by somebody re-reading the comment.

**Re-derived from a real sdist build, not hand-typed.** Built the tarball,
installed it with `[dev]` into a fresh 3.12.13 venv, copied only `tests/`,
`streamlit_app/`, `README.md` and `pyproject.toml` out of the tarball into a
directory with **no `nmtcapp/` in it**, confirmed `import nmtcapp` resolved to
`site-packages`, ran the release job's exact invocation, and read the breakdown
out of the junit XML with the job's own formula:

```
collected under -m "not wheel" 1,557
skipped in the sdist             -49
EXECUTED                       1,508
half                             754
rounded down                     750
```

**`FLOOR=750`.**

**The derivation caught a defect the derivation itself had introduced.** The
first pass measured **fifty** skips against `MAX_SDIST_SKIPS = 49` — a stated
ceiling breached by exactly the change being measured. The fiftieth was a
`pytest.skip` inside this release's own
`test_no_section_total_is_printed_over_the_other_sections_maximum`, taken when
the two section maxima are equal — which they are, and always have been, so the
test would have skipped on every run it would ever have. **The skip was removed
rather than the ceiling raised.** `MAX_SDIST_SKIPS` is out of scope this round
and stays at 49; it is now true again, and the source-level half of that test
runs unconditionally and is what actually holds the rule. Raising a ceiling to
admit a number nobody re-measured is the 40 → 20 → 24 → 28 → 40 history that
bound exists to stop.

### Audit close — B1–B5, N2, and three defects the audit did not reach

A read-only hostile audit of this release returned **SHIP-AFTER-FIX**. It
confirmed the release good and found that **one defect this release is named
for was still shipping in the project's own documented examples**, and that
**two gates could not see the defects they are named for**. All five blockers
are closed below. The library is **byte-identical** to the pre-close tree —
`git diff` over `nmtcapp/` is empty — so nothing here can move a score, and the
A/B was re-run anyway: round set vs unset, and the Streamlit upload path before
vs after, both identical across every sub-score, both aggregates, the tier, the
readiness composite and all six components.

**B1 — `CY2025` was still live in both example notebooks.** `examples/01_quickstart`
and `examples/02_full_application_walkthrough` both still built the Application
with `application_round="CY2025"`, and 02 goes on to call `generate()`.
`README.md` links both as the front door. The sweep that removed the literal
walked `nmtcapp/` and `streamlit_app/` and nothing else. **The argument is
omitted rather than replaced** — the release's own ruling is that swapping a
false claim for an unverified one is not a fix, and omitting it makes the
front-door example *demonstrate* the disclosure the release added. It also
matches what `README.md` and every page under `docs/` already do. Executed
after the change, the generated document now reads:

> `Application Round: not specified — CDE to state`
> `Riverbend Community Capital CDE, LLC respectfully requests $65.0MM in New`
> `Markets Tax Credit allocation. Our 20-project pipeline spans 19 states...`
> `Riverbend Community Capital CDE, LLC targets an NMTC allocation award.`
> `Application round: not specified — CDE to state.`

The narrative clause **disappears** rather than degrading, which is what T1 said
it would do. The sweep now also covers `examples/`, `docs/`, `scripts/` and
`README.md`, **AST-parsed rather than grepped**: notebook code cells are parsed
the way a module is, so a comment recording the defect survives and a live
literal does not. All nine code cells across the three notebooks parse cleanly.
Docs and README are swept at their **fenced code blocks only** — two docs pages
explain the defect by naming the round, and a sweep that reddened on those would
forbid documenting the bug it prevents. Proved RED against `c5f546b`: both
notebooks named, both cell numbers. The whole-tree round-token sweep was
re-verified rather than inherited and is otherwise clean; `CY2026_ANNOUNCEMENT_URL`
is a constant NAME and `CY 2022` a docstring reference, neither a round
assertion, and neither was in the audit's taxonomy.

**B1+ — and executing the notebooks found three more, in all three of them.**
None is related to the round; none was visible to any gate here.

  1. `02` cell 14 raised `KeyError: "['Sector (NAICS)'] not in index"`. The
     column became "Sector (as supplied)" in `ad2c7ba` (2026-08-14) because the
     tool was inventing the NAICS code it filed. The rename was right; the
     notebook was not part of it. **Broken for four releases.**
  2. `03` cell 1 raised `ImportError` on `TOP_TIER_AGGREGATE_MIN` /
     `TOP_TIER_SECTION_MIN`, renamed to `HOUSE_*` in 1.2.2 so the name would
     carry the provenance. That rename's own note says a rename "breaks every
     consumer at import time, which is the only way to guarantee no
     interpolated surface kept the old wording" — and nothing was watching this
     consumer.
  3. `03` cells 5 and 12 raised `TypeError` on `None`. **This is this release's
     own disclosure mechanism crashing the documented example:** when the
     eligibility dataset does not load the distress sub-scores are WITHDRAWN
     rather than defaulted, and the section maximum shrinks 50 → 25. The
     notebook formatted them with `f"{v:5.1f}"` and subtracted them, and printed
     "/ 50" for a section whose maximum was 25. It now renders `n/a` and reads
     the denominator off the score, as `WinProbabilityScore.summary()` does.

`tests/test_documented_keys.py` was widened for (1): its Detector A resolves
`root["literal"]` and could not see `cols = [...]` then `df[cols]`. Subscripts
are now bound to the `build_*` call that produced the frame, so a stale column
is compared against **that builder's** own live column set. Not a shape
heuristic — the first draft was, filtering to literals containing a space, and
its own self-check falsified it immediately (`City`, `State`, `Sector`, `Notes`,
`OZ`, `HMR` are all real columns). `tests/test_examples_execute.py` is new and
**runs all three notebooks**, which is the only mechanism that catches (3): the
keys all exist, the types are right wherever the dataset loads, and the defect
is a *value*. It costs 8.5 s.

**B2 — the geometry gate protected a module the page need not use.** Reverting
`pages/1_Pipeline_Analyzer.py` to the 1.5.4 inline chart and leaving
`readiness_chart.py` untouched left **the entire suite green** — re-measured
here, 1,561 passed, nothing detected it. The only page-side check asserted that
one substring was absent, and the 1.5.4 chart contains no such string either.
The new gate is a **data-flow assertion on the parsed page**: whatever is read
out of `.component_scores` may reach `build_readiness_breakdown_figure`, may be
tested for emptiness, and may go nowhere else. The audit's mutation fails it at
`breakdown.items()` — before it ever reaches `plt.subplots` — so the gate does
not depend on recognising the shape of the replacement. Not a string search:
the last three attempts at a page gate here were satisfiable by a comment.
**The other pages were checked the same way and this time there was no second
instance** — pages 2 and 4 draw no charts, page 3 is Plotly, page 1 is the only
reader of `component_scores` — and that is now measured on every run rather
than asserted once.

**B3 — the twin gate's rendered half was dead.** It was guarded by
`if BUSINESS_STRATEGY_MAX != COMMUNITY_OUTCOMES_MAX`, false today and on every
run this package has ever had, so three indented assertions never executed. The
audit's mutation (b) — printing Community Outcomes over `BUSINESS_STRATEGY_MAX`
— is **byte-identical**, confirmed by sha256 across all three branches, and the
full suite ran green on it. The maxima are now **re-based at runtime** so the
two disagree and the mismatch becomes visible, in both directions, over four
score shapes: eight parametrisations, all eight RED under mutation (b). It
carries a proof-of-life assertion, because a re-base that stopped reaching the
rendered text would turn every "not in" green again.

**B4 — the Streamlit app overwrote a user's own stated round.**
`application_round=SAMPLE_APPLICATION_ROUND` sat outside the `if effective_demo`
branch, so a real upload had "CY 2026" asserted onto every generated document —
the exact trade `core/application_round` rules out. **Two decisions.** (1) The
default is gated on `effective_demo`; the demo is a fictional worked example and
may state its own round. (2) A round the CDE supplies in the CDE Profile sheet
is **honoured**, not disclosed-as-unread. It is *not* deliberately an identity
field: `_IDENTITY_KEYS` says its members "describe WHO the CDE is", and a round
is what the CDE is filing *into*. The strip is right for the destination it
guards — `cde.extra` is a scoring bag — and the defect was that nothing then
routed the value to the `Application`. `test_application_round`'s own header
already states the intended contract. Blank and whitespace cells reach the
disclosure, not a guess. Six tests, proved RED against `c5f546b`.

**B5 — the geometry gate's scope limit described a pipeline that does not run.**
It said Streamlit "rescales the figure to the container width". It does not:
`streamlit/elements/pyplot.py` sets `{"bbox_inches": "tight", "dpi": 200,
"format": "png"}` and calls `fig.savefig`. Re-derived here over the same spread:

```
gate      (dpi 100, draw)              : 38 shapes, 0 collisions, min clearance 10.26 px
STREAMLIT (dpi 200, bbox_inches=tight) : 38 shapes, 0 collisions, min clearance 22.51 px
```

**The audit's "exactly 2×" is refuted.** The ratio is **2.195**, and the
difference is not noise: layout scales linearly with dpi but text extents do
not, because font hinting makes a glyph box sub-linear — the annotation's own
box scales 1.928 in height and 1.948 in width — so the gap opens by more than
the dpi factor. `bbox_inches="tight"` contributes nothing; it is a crop, and the
relative geometry is identical with and without it, measured both ways. The
conclusion transfers, and now transfers as a measurement. Both lines are
re-derived by code in the module rather than remembered, and the claim that the
served pipeline is the slacker of the two is an assertion. **The residual is
closed too:** the dense sweep was hardcoded to `range(60, 101, 2)` while the
annotation tracks `GRADE_THRESHOLDS["B"]`; it is derived from the threshold now,
reproduces 60..100 exactly at B = 70, and a new test asserts the sweep still
brackets the cut. At B = 45 the old literal does not bracket and the derived one
does.

**N2 — done, and the audit's premise for it is refuted.** The waiver for
`ROUND_UNSPECIFIED_STANDALONE` claimed "the same cover" as
`ROUND_UNSPECIFIED_VALUE`. It did not have it: `_VALUE` is asserted against
rendered Markdown and the CLI summary, and `_STANDALONE` had no rendered
assertion at all. But the audit's stated ground — that *nothing renders Excel,
Word or PDF without a round anywhere in the suite* — is **false**.
`test_invariant_output.py` builds `Application(cde, requested)` with no round
and renders all four formats across four disjoint scenarios, and
`invariant_allowlist.txt` line 105 classifies the resulting sub-header, so a
dead-entry check did give indirect cover. Both Excel sites are now asserted
directly, the waiver text is corrected to say what actually covers what, and the
scope claim ("Excel and nowhere else") is itself asserted.

**`FLOOR` and the skip ceiling — re-derived the long way, twice.** Built the
sdist from a pristine clone with no egg-info, installed the tarball with
`[dev]` into a clean 3.12.13 venv, copied only `tests/`, `streamlit_app/`,
`README.md` and `pyproject.toml` out of it into a directory with **no
`nmtcapp/`**, confirmed `import nmtcapp` resolved to site-packages, and read
the junit report with the release job's own formula:

```
collected under -m "not wheel" 1,590
skipped in the sdist             -57
EXECUTED                       1,533
half                             766.5
rounded down                     760
```

`FLOOR` 750 → **760**; the gate went red on 750 before the file was opened, the
fifth consecutive round caught by a check rather than by somebody re-reading
the comment. **The tarball ran clean on that build: 1,533 passed, 57 skipped,
zero failures.** `MAX_SDIST_SKIPS` 49 → **57**, and it is the measurement that
moved it: all eight new skips are gates reading `examples/`, `docs/` or
`scripts/`, every one of which MANIFEST.in prunes. Band [760, 795], 35 wide,
inside the 40 the upper bound permits. **The skip increase was raised for a
decision before the ceiling was touched, not after.**

**Building the sdist found a defect in this round's own new module**, which is
why the derivation is done by hand. `test_examples_execute` parametrised over
`os.listdir(examples/)` and therefore collected three cases in a checkout and
none in the tarball — an environment-dependent collection count, which
`test_test_count_claims` cannot live with, because there is then no single
number to publish. Named tuple now; each case skips in the tarball instead of
vanishing from it. Invisible from a checkout.

**The enforcement gap, recorded and not fixed here (as instructed).**
`MAX_SDIST_SKIPS` bounds the *constant* from both sides —
`test_max_sdist_skips_is_bounded_from_ABOVE_as_well` caps the band it opens —
but **nothing compares the MEASURED skip count against it.** The release job
prints the skip breakdown and never asserts on the total, and the constant's
only consumer is the FLOOR band. So a future round can drift past 57 with every
gate green, exactly as this one drifted past 49 and was caught only because
somebody built the tarball. The fix is a `-gt MAX_SDIST_SKIPS` assertion in the
job's junit step, which needs the constant readable from the workflow; that is
a change to the release pipeline and is left for its own review.

### B6 — the allocation the CDE states, and the tool replaces

**The B4 diagnosis, applied verbatim to the key on the adjacent line of the
same frozenset.** `_IDENTITY_KEYS` declares that its members "describe WHO the
CDE is"; `requested_allocation_millions` does not. It is what the CDE is
**asking for** — the same reasoning `_supplied_round` uses to justify honouring
the round, one field over.

**What a CDE saw.** They fill in the blank template's `Requested Allocation
($M)` cell, upload it, and `get_or_create_app` discards it and asserts
**$65,000,000** — rendered on page 1 as *"Requested allocation: $65.0M"* and
handed to page 3's optimizer. A money figure about the user's own application
that they never stated and could not correct.

**The fix mirrors `_supplied_round` exactly.** `_supplied_allocation` reads the
cell before `_scoring_attrs_only` strips it, and routes it to `Application`.
The strip stays — `cde.extra` is a scoring-attribute bag and a request is not a
scoring attribute. **The strip was never the defect; the missing route was.**
The demo default is now gated on `effective_demo`, as the round already was.

**THE UNITS, RULED FROM WHAT THE TEMPLATE ASKS RATHER THAN GUESSED.** Three
independent readings of the shipped workbook agree that the cell is
**millions**: the header label is `Requested Allocation ($M)`;
`pipeline_sample.xlsx` states `65` in it; and the Pipeline sheet's `QEI ($M)`
and `Total Cost ($M)` use the identical convention and are already multiplied
by 1,000,000 in `_XLSX_MILLIONS_COLS`. So a stated `42` is $42,000,000.

**Nothing is coerced or clamped.** Blank, whitespace, zero, negative,
non-numeric, and anything above 5,000 ($M) all **disclose** instead. That
ceiling is not an invented plausibility band: `data/historical_awards` records
that *"CY 2026 is a $5 billion single round"*, and a single CDE cannot request
more than the entire national round. It is what catches the unit trap — a user
who types `65000000` into a `($M)` cell means $65MM and would otherwise be
shown **$65 trillion**. "They obviously meant 65" is a guess about which unit
they used, so it discloses. **A wrong allocation is worse than a disclosed
absent one.**

**When it is absent — and this is the common case, since a CSV upload and a
pipeline-only workbook carry no CDE Profile sheet at all.**
`Application.__init__` raises on `requested_allocation <= 0`; the library has
no "unstated allocation" the way it has an unstated round, and giving it one
means an `Optional[float]` through eight renderers, two sections and the
validators — a library API change, and not this patch. So the Streamlit layer
still hands it a number, and **what makes that number not a claim is that
nothing renders it**: page 1 now shows `NOT_SUPPLIED_INPUT` — *"not supplied
[CDE TO COMPLETE]"*, the library's own vocabulary for a required field the tool
filled in anyway, written for the QLICI defect of the same shape. Page 1 is the
**only** surface in the app that shows the figure; the Streamlit app has no
document export, and the Word/PDF/Excel/Markdown builders are library and CLI
surfaces reached with an allocation the caller passed in. The placeholder stays
**65,000,000** deliberately, so an upload that states nothing computes exactly
what it computed at `e4c6586`.

**A moved upload score is not a patch-discipline violation, and is not
suppressed.** "No score moves" was a claim about the **library given fixed
inputs**, and `git diff e4c6586 -- nmtcapp/` is **empty** — this change is
Streamlit-layer only. What it alters is *which input the Streamlit layer
supplies for uploads*, so a displayed score for an upload that states its own
allocation **can** move, because it was previously computed from a false one.
Both claims hold. The demo path is unchanged.

**Whether the allocation feeds a score at all — resolved by execution, and the
obvious reading was wrong on both sides.** `WinProbabilityModel.score` and
`HistoricalBenchmarks.compare` both *accept* `requested_allocation` and **never
read it** — zero occurrences in either body after the docstring, the same
accepted-for-call-site-symmetry shape `application_round` already documents. So
the scorer page passing `app.requested_allocation` moves nothing, and 5MM /
65MM / 200MM do produce byte-identical scores, benchmarks and recommendation
sets — now **measured**, across all 23 score fields, not reported.
**But `_IDENTITY_KEYS`' "none of them feeds a score" is still false**:
`optimizer/objectives.score_pipeline_quality` reads the allocation for a
size-fit band, so page 3's composite moves — 0.7512 at 5MM, 0.7587 at 55–65MM,
0.7557 at 200MM. Recorded below.

### `FLOOR` — re-derived the long way a sixth time, and nothing was raised

`test_release_floor_is_derived_from_the_current_suite` went red on `FLOOR=760`
before `release.yml` was opened. **760 sat exactly on its band's lower bound**,
so B6's sixteen new cases pushed the bound past it — the sixth consecutive
round where the freshness gate, not a re-read comment, caught the stale digit.

Derived from a **real sdist build** on 3.12.13 with the job's exact invocation
— pristine clone, no egg-info, `python -m build --sdist`, tarball installed
with `[dev]` into a fresh venv, only `tests/`, `streamlit_app/`, `README.md`
and `pyproject.toml` staged into a directory with **no `nmtcapp/`**, `import
nmtcapp` confirmed to resolve to site-packages, breakdown read off the junit
XML with the job's own formula:

```
collected under -m "not wheel" 1,606
skipped in the sdist             -57
EXECUTED                       1,549
half                             774.5
rounded down                     770
```

The tarball ran **clean**: 1,549 passed, 57 skipped, 1 deselected, zero
failures. Band is now `[770, 803]`.

**`MAX_SDIST_SKIPS` does not move, and that is measured rather than assumed.**
The same run skipped **exactly 57**, the value the constant already carries.
B6 adds no gate that reads `examples/`, `docs/` or `scripts/` — its tests
exercise the Streamlit boundary, which the tarball ships — so all sixteen new
cases **execute** in the sdist. **No skip was added and no ceiling was raised
to absorb one.**

### B6a — what else in `_IDENTITY_KEYS` fails its own comment

**Its comment makes a claim about every member, and nothing checks it.** Both
of its claims were tested against all eleven.

*"None of them feeds a score"* — **false as written, true if narrowed.** No
member moves the win-probability score (measured: all eleven injected
individually, all 23 fields identical). But `requested_allocation_millions`
feeds the **optimizer's** scores, above. The comment says "a score", unqualified.

*"These describe WHO the CDE is"* — **the two known failures are the only
two.** `application_round` (B4) and `requested_allocation_millions` (B6) are
what the CDE is filing *into* and asking *for*. The other nine — `cde_name`,
`cde_id`, `ein`, `headquarters_state`, `certification_date`, `mission`,
`website`, `organization_type`, `target_markets` — genuinely describe the
organisation. **No third failure.**

**And the origin of both, which is worth more than either.** The frozenset is
an exact copy of the template's own section banner: row 2 of the CDE Profile
sheet labels **columns 1–11 "Identity"**, and columns 10 and 11 are `Requested
Allocation ($M)` and `Application Round`. `_IDENTITY_KEYS` did not invent the
misclassification — **it faithfully mirrored a spreadsheet header that is
itself wrong, and that header is still wrong.** Recorded below.

### Recorded, not fixed

- **FIXED IN B6 ABOVE** — the CDE Profile sheet's "Requested Allocation ($M)"
  is no longer discarded. This entry previously deferred it.
- **The template's own "Identity" banner spans columns 1–11**, filing
  `Requested Allocation ($M)` and `Application Round` under it. That header is
  the source of both B4 and B6, it is still wrong, and correcting it edits a
  shipped `.xlsx` that `test_template_fields` pins — its own change.
- **Page 3 scores an unstated allocation as though it were $65MM.**
  `optimizer/objectives.score_pipeline_quality` reads the allocation for a
  size-fit band, and unlike page 1 the optimizer surface has no disclosure for
  an allocation the CDE never stated. Pre-existing and unchanged here; the fix
  is a disclosure on page 3, which is its own change.
- **Nothing gates `_IDENTITY_KEYS`' comment against its own membership.** Two
  members have now failed it in consecutive fixes and were both found by
  reading. A comment asserting a property of a set nobody checks is this
  package's recurring shape.
- **Which of the three `examples/` defects is a LIBRARY defect rather than an
  example defect — asked and answered by execution.** Only the third.
  `WinProbabilityScore.community_outcomes` is a public dataclass field holding
  a dict of numeric-looking sub-scores, and on the degraded path it hands out
  `None` for `higher_distress_targeting` and `deep_distress_commitment`
  alongside plain ints — so **any** consumer that iterates and formats it hits
  `TypeError: unsupported format string passed to NoneType.__format__`,
  notebook or not. That is an API-shape defect and its priority rises
  accordingly. The other two are stale consumers of deliberate, documented
  renames — `Sector (NAICS)` → `Sector (as supplied)` and `TOP_TIER_*` →
  `HOUSE_TOP_TIER_*` — and the library is internally consistent on both
  (verified: no occurrence of either old name survives in `nmtcapp/`). **Not
  fixed here, as instructed.**
- **`streamlit_app/pages/1_Pipeline_Analyzer.py` imports `GRADE_THRESHOLDS`
  and never uses it.** The only remaining occurrence is inside a comment; the
  live uses left with the chart when it moved to `readiness_chart.py`.
  Harmless, and recorded because an unused import of a constant this package
  gates twins on is the sort of thing a later reader takes for a live
  dependency.
- **A notebook-execution gate is now the only thing standing between the
  reader and the `examples/` defect class**, and its cost is 8.5 s. Three of
  the three defects found there this round were invisible to every static
  gate in the suite, and one of them — the withdrawn-sub-score `TypeError` —
  is invisible to any static gate that could be written, because the keys all
  exist and the failure is a value. Stated so the next person to weigh
  deleting it for speed knows what it is holding.
- **MkDocs 2.0 — checked, and the answer is the bad one.** `[docs]` declares
  `mkdocs>=1.5` and `mkdocs-material>=9.0`, both **with no upper bound**. So the
  docs build is *fully* exposed: the next `pip install .[docs]` after MkDocs 2.0
  publishes resolves to it, and the build then warns that plugins are removed,
  theme overrides break, there is no migration path, and 2.0 is currently
  unlicensed. **This is the same shape as the unpinned Streamlit floor, one
  direction over** — a floor with no ceiling rather than a ceiling with no
  floor, and it fails on somebody else's release date rather than on ours.
  Recorded only, and **still recorded only after B7 below**: B7 bounds the one
  library this package MEASURES its own filed output with, and `mkdocs` is
  deliberately not it. Capping the docs toolchain needs its own decision about
  what upper bound is safe — and after B7b's rescope that decision is now
  explicitly **one round covering six dependencies**: `mkdocs`, `streamlit`,
  and the four renderers whose caps B7b withdrew. It is not this round's.
- Routing `RecommendationEngine` into the CLI and renderers, and the wrap layer
  (`RecommendationSet.summary()` still never wraps) — 1.6.0.
- **N3** (registry gate blind to subscript reads) · **N7** (a wholly unverified
  pipeline gets no disclosure on the recommendations surface) · **N8** (the gate
  item's prose says *"the items below"*).
- A `--round` option for `nmtcapp analyze` — see T1.
- **Pipeline Optimizer, read as a reader:** "Score before 75.9 / Score after
  81.1 / **+5.3 pts**". 81.1 − 75.9 = 5.2. The delta is computed on unrounded
  scores and rounded once, so it can disagree with the difference of the two
  displayed figures by 0.1. Not wrong, but a reader who subtracts gets a
  different answer than the tool shows. Recorded only.

### B7 — an unpinned test-only dependency turned `main` red with no commit

**`main` went red on all four interpreters against a tree nobody had touched.**
The same commit had been green on the pull request **eleven hours earlier**. One
failure, identical on every leg and on a local macOS 3.14 run:

```
FAILED tests/test_rendered_output_baseline.py::
    test_the_rendered_output_matches_the_reviewed_baseline[pdf]
AssertionError: 4 rendered line(s) changed in the pdf output
```

**The entire diff was two leading spaces.** No number, word or sentence moved:

```
-Metric                          - **Award 1 (FY2019):** $45,000,000 — Fully…
+ Metric                         +  **Award 1 (FY2019):** $45,000,000 — Fully…
```

**THE MECHANISM, AND IT IS THE POINT OF THIS ENTRY.** `pyproject.toml` asked for
`pypdf>=4.0`. **pypdf published 6.16.2 on 2026-08-23, inside that eleven-hour
window**, and CI resolved a release that had not existed when the pull request
passed. 6.16.2 rewrote the space/newline heuristic in
`pypdf/_text_extraction/__init__.py` to take its scale factors from the combined
text × CTM matrix rather than from the text matrix alone, so a gap that used to
fall short of the space threshold now clears it. pypdf files it under **Bug
Fixes**, and it is plausibly the *more* faithful reading of the page.

**THE FILED DOCUMENT DID NOT CHANGE BY ONE BYTE.** `pypdf` is declared in the
`dev` extra and **nowhere else** — verified, not assumed: not `pdf`, not
`output`, not `word`, not `excel`, not `docs`, and not
`streamlit_app/requirements.txt`. Nothing under `nmtcapp/` imports it. No CDE
installs it. **What drifted was this repository's MEASUREMENT of a PDF that is
byte-identical** — the gate moved, not the document.

**`reportlab` WAS TESTED FIRST AND REFUTED.** The failure reproduces on
reportlab **4.5.1 and 5.0.1 alike**, and disappears on either the moment pypdf
steps back one patch release. The cause was found by bisecting the
**environment** rather than the tree, because the tree had no commits to bisect.

**THE FIX: `pypdf>=4.0,<6.16.2`. The baseline is deliberately NOT regenerated.**
Adopting a new reading of the tool that *measures* filed documents is not a
patch-scoped decision, and taking it under the pressure of a red `main` — at the
tag of a release whose entire thesis is that rendered output is verified — is
exactly backwards. It gets its own round, with a human reading the document.

**THE BOUND IS `<6.16.2`, NOT `<6`, AND THE PLANNING RULING'S `<6` IS REFUTED BY
MEASUREMENT.** The bisect was cheap, so it was run rather than skipped: every
6.x release from **6.0.0 through 6.16.1 is GREEN** against the committed
baseline; **only 6.16.2 is RED**. Binary-searched across the 42 published 6.x
releases on 3.12, then alternated across the boundary twice to rule out a dirty
environment — `6.16.1 passed / 6.16.2 FAILED / 6.16.1 passed / 6.16.2 FAILED`.
**`<6` would have excluded sixteen minor series that are provably green,
including the 6.15.0, 6.16.0 and 6.16.1 security releases** — a real cost paid
for nothing. The ruling's thesis (pin below the release that moved the
measurement; do not regenerate) is unchanged; only the number moves, and it
moves to the number the evidence supports.

### B7b — a gate over the MEASUREMENT layer (rescoped from five names to one)

**B7b originally bounded five libraries and capped four of them in shipped
extras. THAT SCOPE WAS WITHDRAWN AND THE CAPS WERE REVERTED.** What ships is a
gate over the measurement layer alone. The reasoning is recorded here rather
than silently replaced, because the withdrawn version was defended in this file
and a reader needs to know which argument survived.

**WHAT THE FIRST PASS DID, AND WHY IT WAS TOO WIDE.** It forced upper bounds on
`reportlab`, `python-docx`, `openpyxl` and `matplotlib` as well as `pypdf` —
**15 requirement strings across `[pdf]`, `[word]`, `[excel]`, `[viz]`,
`[output]` and `[docs]`**, against a defect whose entire footprint was one
`[dev]`-only line. Three things were wrong with that:

1. **THE ASYMMETRY ARGUES FOR THE OPPOSITE CONCLUSION.** *A renderer that
   drifts is caught by the rendered-output baseline; a measurer that drifts
   disables it.* reportlab moving a glyph turns
   `test_rendered_output_baseline[pdf]` red and hands a human **a diff of the
   document**. pypdf moving reported four changed lines in a **byte-identical**
   PDF and nothing in the suite could see it, because the gate was the thing
   that moved. **Only one of those two needs a bound to stay safe** — and the
   first pass used this very asymmetry to bound both.
2. **BLAST RADIUS.** `pypdf>=4.0,<6.16.2` is one declaration in `[dev]`,
   verified to appear nowhere else — it **reaches no user**. A cap inside a
   shipped extra is a different object: it can produce a **resolution conflict**
   for a user who already holds that renderer's next major, or for a downstream
   package requiring it. "Nothing is downgraded today" was true, and the word
   doing the work was *today*.
3. **CONSISTENCY WITH THE DEFERRAL ALREADY MADE.** `streamlit` and `mkdocs`
   were held back because *what upper bound is safe* needs its own decision.
   **The four renderers sit in exactly that position.** They are now decided
   with them — **six dependencies, one round** — rather than half-answered
   inside a patch whose job was unblocking a red `main`.

**THE BISECT STANDS AND IS NOT CHANGED.** `pypdf>=4.0,<6.16.2` is the bound the
evidence supports; `<6` would have excluded three security releases for nothing.

> **THE ASYMMETRY IS NOT UNIVERSAL, AND THE EXCEPTION WAS FOUND WHILE
> NARROWING.** It holds where the renderer and the measurer are **different
> libraries**. For the PDF they are — reportlab writes it, pypdf reads it back.
> **For Word and Excel they are the same library.**
> `test_rendered_output_baseline._extract` reads the `.docx` back through
> `python-docx` and the `.xlsx` back through `openpyxl`, **the very libraries
> that wrote them**. There the two roles collapse, and a drift that changes both
> the write and the read can cancel and leave the baseline **green over a
> document that moved**. That gap is **not closed by a version cap** — the
> remedy is an independent reader, not a pin — so it is filed for the
> six-dependency round and named in the gate's own scope limit rather than
> papered over. The first pass's five-name table asserted `openpyxl` "measures
> it back" as a reason **to cap** it; capping it would not have closed this.

**WHAT THE GATE NOW ASSERTS.** `tests/test_output_dependency_bounds.py`, **two
cases, one name**:

| | |
|---|---|
| `pypdf` carries an upper bound | an open top end lets a third party disable the detector with no commit here — which is exactly what happened |
| `pypdf` stays **dev-only** | the bound is defensible *because* it reaches no user; a second declaration in a shipped extra silently recreates the user-facing cap this round removed |

**Both proved to bite, independently.** Against `4c41615` the bound case is
**RED** (`pypdf>=4.0`, no upper bound) while the dev-only case passes. Adding
`pypdf` to `[pdf]` turns the dev-only case **RED** on a tree where the bound is
present. And **the gate does NOT fire on the four renderers**: on the shipped
tree all four are unbounded — `reportlab>=4.0.0`, `python-docx>=1.1.0`,
`openpyxl>=3.0.9`, `matplotlib>=3.7` — and the gate is **green**. The narrowing
is asserted, not assumed.

**DOES A GATE OVER ONE NAME EARN ITS PLACE?** Stated because the answer is not
obviously yes, and this package has twice refused a gate that adjudicates a
single line. **It earns it on the dev-only assertion**, which is not a
restatement of the pin: it fails on a plausible future edit — adding `pypdf` to
`[pdf]` because it *is* the PDF library — that **no other gate in the suite
would catch**. The bound assertion earns it on B7's own history: a later "tidy
up the pins" pass would reopen the hole with CI green until a third party
published. **The module records the condition under which it stops earning its
place:** if the six-dependency round rules no bound is warranted anywhere,
**delete the file** rather than leave it asserting one line out of habit.

**`streamlit` AND `mkdocs` ARE STILL NOT PINNED**, and now neither are the four
renderers. All six are recorded, not overlooked; the Streamlit floor is
separately **already wrong** — it sits below `st.pyplot(..., width="stretch")`,
which the app calls.

**THE RENDERER CAPS ARE REVERTED TO EXACTLY THEIR `4c41615` STRINGS**, verified
by diff rather than by memory: `git diff 4c41615 -- pyproject.toml` changes
**one requirement string**, `"pypdf>=4.0"` → `"pypdf>=4.0,<6.16.2"`. Everything
else in that diff is the comment recording why.

**No source file under `nmtcapp/` changes in B7 or B7b.** `git diff 4c41615 --
nmtcapp/` is empty.

**`FLOOR` RE-DERIVED THE LONG WAY A SIXTH TIME, AND IT DOES NOT MOVE.**
Measured, not typed: pristine clone with no egg-info → `python -m build --sdist`
→ tarball plus `[dev]` into a clean venv → only `tests/`, `streamlit_app/`,
`README.md` and `pyproject.toml` staged into a directory with **no `nmtcapp/`**
→ `import nmtcapp` confirmed to resolve to site-packages → the release job's
exact invocation → the junit XML read with the job's own formula. **1,608
collected, 57 skipped, 1,551 executed, half 775.5, rounded down 770.** Band
`[770, 804]`, width 34, inside the 40 the upper bound permits. The tarball ran
**clean**: 1,551 passed, 57 skipped, 1 deselected, zero failures.

**THE PUBLISHED TEST COUNT MOVES 1,612 → 1,609**, re-derived rather than
adjusted: the rescope removes five parametrised cases and adds two. Updated in
`README.md`, `CONTRIBUTING.md` and `streamlit_app/app.py`.
`CLAIMED_NEW_TEST_MODULES` does **not** move — the round still adds exactly one
test module.

**THIS ROUND ADDS NO SKIP.** Both of the gate's cases execute in the sdist —
read off the junit report, not assumed — because the gate reads
`pyproject.toml`, which the job copies out of the tarball. **`MAX_SDIST_SKIPS`
was not touched.**

### B7d — two defects in the skip mechanism, recorded and NOT fixed

Both were found while re-deriving the counts. They are separate defects and are
recorded separately.

1. **SKIP HEADROOM IS ZERO, AND IT ALREADY WAS AT 1.5.4.** The sdist skips
   **57** against `MAX_SDIST_SKIPS = 57`. The 1.5.4 derivation measured the
   same 57 against the same 57, so the ceiling has been sitting exactly on the
   thing it bounds for two releases. **The next round that adds a single
   skipping case breaches it.** **Not raised here** — raising it is precisely
   the move that bound exists to make somebody defend, and this round's scope
   is *removing* dependency bounds, not buying room.
2. **`release.yml`'s PROSE CLAIMED "headroom is still two", AND HAD BEEN FALSE
   SINCE 1.5.4.** True when written at 1.5.2; read as present tense for three
   releases. **Corrected in place** — the paragraph now says it was true *as of
   1.5.2*, states that headroom is zero, and points at the current derivation.
   A hand-typed claim about a **measured** quantity, gone stale, **inside the
   file whose entire subject is hand-typed counts going stale**.

**And the third, already recorded and still open: nothing machine-enforces the
measured skip count against the constant.**
`test_max_sdist_skips_is_measured_against_something` bounds the **constant**;
nothing compares the **measurement** to it. The enforcement is **not added
here** — it would fail on the very tree that adds it, since 57 == 57 leaves no
room, and landing a gate that is red on arrival is not this round's job.


---

## [1.5.4] — 2026-08-22

**PATCH. No public names change, no score moves, no new methodology.** Every
task below either adds a disclosure or replaces an instruction with one. Verified
by A/B: sample and neutral CDE profiles × 5- and 20-project pipelines, every
sub-score, both aggregates, the tier, the readiness composite, its grade and all
six component scores are **byte-identical to 1.5.3**.

### T0 — where the Win Alignment Scorer's `CDEProfile` comes from

Reported first because it decides how live T2's defect is. **Neither of the two
answers the round expected.** The page has no profile input of its own: it calls
`get_or_create_app()` (`streamlit_app/utils.py:87`), which builds either
`CDEProfile.sample()` (demo) or a **neutral profile with `extra={}`**
(`utils.py:115`) optionally merged with a `cde_extra` dict parsed from a
**"CDE Profile" sheet in an uploaded `.xlsx`** on page 1.

**So a user can supply their own scoring profile, and T2's defect was live in
front of users.** It is in fact wider than a bad sheet: a user who uploads a
**CSV** — the path the page's own sidebar tells them to take — has no CDE Profile
sheet at all, so `extra` is empty and **all seventeen** scoring inputs fall to
defaults. Page 1 already disclosed this correctly; page 2's recommendations did
not.

### T1 — the recommendations surface cited a closed round 13 times and never said so

`RecommendationSet.summary()` renders `CY 2024-2025` **13 times** on one run.
Measured across the same corpus: `CY 2026` **0**, `not open` **0**, `superseded`
**0**, `no longer` **0**, `governing` **0**, `most recent published` **0**.

The round closed 29 Jan 2025 and was awarded 23 Dec 2025 at $10 billion; CY 2026
was announced 12 Aug 2026 at $5 billion and is **not open**.
`renderers/_round_provenance` has carried all of that since 1.5.0 and markdown,
Word, Excel and PDF all render it. **No new prose was written**:
`round_provenance_paragraphs()[0]` is now rendered in `summary()`'s header and on
the Streamlit scorer.

**Widening the gate found a second instance immediately, for the third time
running** (F2 for disclosures, 1.5.3 for frame geometry). The gate's surface list
is `test_round_provenance._ALL_FORMATS` — the four `generate()` formats — so no
Streamlit page could ever appear in it. `4_About_and_Methodology.py` cites the
round **15 times**, links the Review Process PDF in the present tense, and
rendered **no provenance at all**. Both pages now render it, and
`tests/test_recommendation_surface_disclosures.py` gates every Streamlit page
that names the round.

**The first draft of that gate passed on page 4.** It looked for the string
`round_provenance`, and the page *mentions* the module in prose at line 451 while
rendering none of it — a gate satisfied by a comment. It now looks for the
function.

### T2 — an unsupplied input is not a zero, and the tool may not instruct on one

`WinProbabilityModel` reads every CDE-level input with a default, so a CDE that
**never supplied** a field and one that **supplied 0.0** were indistinguishable
to everything downstream. A CDE whose *required* `governance` block declares
`board_members: 9, community_representatives: 4` — **44%** — was told:

```
Finding:  Community Accountability is 0/10. The CDFI Fund values LIC resident
          representation on the board AND documented community engagement history.
Action:   Increase LIC resident or community representative board seats to at
          least 33% of total board members.
```

**44%, told to reach 33%, in an action field, over a score that measured
nothing.** Re-derived and reproduced verbatim. A sweep for
`not supplied|unscored|omitted|not provided|no data|unavailable` across the whole
rendered corpus returned **nothing**: the text never distinguished *not supplied*
from *scored zero*.

**Two rules, and neither is sufficient alone.** (1) An unsupplied input must not
render as `0/10`. (2) The tool may not *instruct* on an unsupplied input — it may
**disclose**: the field was not supplied, the Fund does score the criterion, and
here is where to supply it. That disclosure has a basis (the Fund's own scoring),
so it survives the adopted principle, and it is more useful than either the false
instruction or silence.

`WinProbabilityScore` gains one additive field, `unsupplied_inputs`. **It moves
no score** — every sub-score is computed from exactly the same defaults; what is
recorded is whether the number *describes* anything.

**On a neutral profile, 7 of 9 sub-scores read at least one input that was never
supplied.** Five could not be scored at all.

**A SECOND `lic_board_representation_pct`, found while fixing the first.**
`pipeline_pct_identified` is absent-defaulted to **0.65** — not zero, and not
measured. On an empty profile that default produced 10/15 and the engine rendered
*"A few projects lack documented sizing or LOIs"* as a **finding about the CDE's
pipeline**, when nothing about the CDE's pipeline had been read.
`has_quantified_outcomes` defaults to **True**, a favourable assumption that was
nowhere stated.

**And the same defect one level up.** The gating item's action read *"Focus
immediately on the lowest-scoring Business Strategy sub-criteria"* and named
three — which are lowest *because nothing was supplied*. That is an instruction to
restructure a CDE around blanks in its own profile. It is now conditional, and the
assessment states how much of the aggregate was not measured.

**RED PROOF:** `tests/test_recommendation_inputs_not_supplied.py`, 13 tests, **12
failed / 1 passed** against 1.5.3. The one that passed is the over-correction
guard — a fully-supplied CDE must still be scored — and it held before and after.

### T3 — the scaffold offered neither what the model reads nor nothing it doesn't

`nmtc init` → fill in → run yielded `extra == {}`, because the scaffold's entire
scoring block was **commented out**. That is what made T2 reachable through the
public API.

**Uncommenting it is not the fix.** The input list existed **three times**,
hand-maintained, in three files that could not see each other — the model's reads,
the scaffold's comments, and `1_Pipeline_Analyzer._CDE_DEFAULTS_DISCLOSURE` — and
measured, they disagreed **in both directions**:

- the scaffold offered `has_favorable_fee_structure` and
  `has_prior_reporting_issues`, which are **Phase-2 flags and score nothing**,
  under a heading reading *"Win Alignment scoring inputs"*;
- **none** of the three offered `pct_persistent_poverty`, `pct_us_territories` or
  `non_metro_commitment_pct`, all of which the model reads.

**THE ENUMERATION** — 17 scored inputs and 3 read-but-unscored, now in one
registry (`nmtcapp/intelligence/cde_inputs.py`) that
`tests/test_cde_scoring_inputs.py` re-derives from `win_probability.py`'s own
source:

| sub-score | inputs | measured substitute when absent |
|---|---|---|
| Product Flexibility | `products_below_market_pct`, `products_flexible_indicia_count` | first only (`pct_below_market_rate`) |
| Pipeline Credibility | `pipeline_pct_identified` | none — **defaults to 0.65** |
| Track Record Strength | `prior_award_count`, `years_in_operation`, `has_own_capital_at_risk` | none |
| Track Record Alignment | `track_record_pipeline_alignment_pct`, `track_record_deployment_pct` | none |
| Special Targeting | `pct_persistent_poverty`, `pct_us_territories` | both |
| Outcomes Quality | `has_quantified_outcomes`, `has_third_party_validation` | none — first **defaults to True** |
| Community Accountability | `lic_board_representation_pct`, `has_community_engagement_track_record` | none |
| DBC Track Record | `dbc_focus_years`, `dbc_dollar_volume_pct` | none |
| Unrelated Entities | `unrelated_entities_pct` | yes (`pct_unrelated_entity`) |
| *(not scored)* | `non_metro_commitment_pct`, `has_favorable_fee_structure`, `has_prior_reporting_issues` | — |

**Every commented field had a reader.** What was missing was the reverse: three
fields the model reads and no file offered.

**AND A BLANK IS NOT AN ANSWER.** Uncommenting the block with its old `0.0` /
`false` placeholders **would have moved scores** — `pipeline_pct_identified` from
0.65 to 0.0, `has_quantified_outcomes` from True to False — so an untouched
scaffold would have scored *worse than no scaffold at all*, and this is a patch.
The keys are offered **blank**, and `CDEProfile.from_yaml` now drops blanks out of
`extra` — the rule it already applied to its own required fields twenty lines
above, and the rule `_scoring_attrs_only` has always applied to the workbook path.
`false`, `0` and `0.0` survive: a CDE that answered No has answered.

### T4 — eligibility precedes ranking

An all-ineligible pipeline emitted **13 items** (the round's planning note said
five — re-derived and corrected) and **not one** said the pipeline was ineligible.
The items advised on rank *within the Highly Qualified pool*.

**RULING: the fact goes above the items; the items still render.** Suppressing
them was considered and rejected — most are about the CDE (track record, board
composition, DBC focus) and stay true whatever the tracts say, and withdrawing
them leaves a CDE with a failed gate and no guidance at all: the
"overstating uncertainty" direction of error `_round_provenance` names, where a
correct fact leads somewhere worse than the error it replaced. What ranking advice
may not do is arrive **first**, or alone. The gate item is built before everything
else and the sort is stable; the assessment names it too.

**MEASURED ON THE `ineligible` BUCKET, NOT ON `eligibility_pct`.** That number
counts `is_nmtc_eligible is True`, so it is 0.0 both for a pipeline the Fund's data
disqualifies **and for one nobody could check** — a gate built on it would report
unknown as ineligible, which is a fabricated negative. Two gates assert it does
not.

### T5 — a constant whose name is false. Recorded and gated; NOT renamed.

`TARGET_DISTRESS_THRESHOLDS['min_deep_distress']` and `['target_deep_distress']`
are both measured on **`pct_deep_or_severe`** — the two tiers collapsed. The Fund
scores them as two sub-scores with distinct bars (`SEVERE_DISTRESS_MIN_PCT` 0.85,
`DEEP_DISTRESS_MIN_PCT` 0.20) and `win_probability` keeps them separate.

**THE CONTRADICTION, REPRODUCED.** On an all-severe / no-deep pipeline the
readiness table reports `distress_concentration 100.0/100, not docked` while the
engine reports `Deep Distress Commitment is 0/10`.

**AND THE ROUND'S PLANNING VIEW OF IT IS REFUTED.** That view was: *"a sentence
about different currencies does not resolve it, because this is not a trade-off —
it is a direct factual conflict about the same quantity."* The first half is
right and the second is not. Those are **different quantities that share a word**:
the share of QEI in deep-**or**-severe tracts, and the share in deep tracts alone.
Both statements are true simultaneously and there is nothing to reconcile. What is
false is the **constant's name**, which tells every future reader the band measures
deep distress — the "files agree with each other but not with the truth" class.
Naming the quantity is therefore the whole fix, and it fits in a patch.

Renaming does **not**: the dict is exported as `nmtcapp.data.TARGET_DISTRESS_THRESHOLDS`,
four modules read its keys and a test asserts one by name. **Queued for 2.0.0**
beside `overall_score` / `grade` / `GRADE_THRESHOLDS`. The deferral is safe because
`tests/test_distress_band_semantics.py` holds `pct_deep_or_severe` fixed while
moving `pct_deep` underneath it: **proved by mutating `_distress_score` to read
`pct_deep` — 5 of 7 fail.**

### T6 — the two 1.5.3 leftovers

**(a) A figure broken across a line still passed.** The two 1.5.3 gates match
against `" ".join(note.split())`, and bare `str.split()` collapses **newlines**.
**Proved by execution:** with `DOCKED 12.4` ending one line and `POINTS`
beginning the next, `test_no_component_is_docked_silently` and
`test_a_pipeline_docked_on_geography_is_told_that_it_was` stay **green — 33
passed** — and the column-budget gate passes too, both fragments being short. The
new assertions run **per line**, collapsing spaces and tabs *within* a line and
never across one, and they run on `wrap_note`'s output as well as on the logical
note — that being the surface where a break would actually be introduced. **The
whitespace tolerance is kept and asserted directly**, because `{dock:4.1f}`
genuinely renders `DOCKED  5.0 POINTS`.

**(b) A disclosure sentence that was not true of its own artifact.** On the
**default sample pipeline** — the first thing any CDE sees — exactly **one**
deduction block renders, and the note still said *"THE BLOCKS ABOVE ARE NOT THE
SAME CURRENCY AND MUST NOT BE TRADED OFF AGAINST EACH OTHER"*, with
`TOTAL DEDUCTION 13.4 POINTS` restating `SUBTOTAL FOR THIS BLOCK: 13.4` verbatim
two lines above. Both are now conditional on both blocks being present. The
single-block replacement keeps the claim that survives — a house point changes
this tool's headline and nothing else — and drops the comparison and the measured
opposite-directions case, which have no second block to be about. The two-block
text is **unchanged** and still renders when two blocks do.

**Three deduction-table lines left `tests/invariant_allowlist.txt`, and not
because they stopped rendering — they stopped being INVARIANT**, which is better.
They now vary with the pipeline.

### T7 — two typed literals beside the constants they should read

Both are the class `recommendations.py:43-63` forbids: *a display literal beside a
comparison that reads the constant.*

| | before | after |
|---|---|---|
| `recommendations.py:959` | `"Reaching 98% eligibility significantly improves…"` beside an action interpolating `_ELIGIBLE_STRONG_TEXT` | interpolated, and the band is now labelled a house winner-pattern heuristic in the estimate too |
| `recommendations.py:1026` | `f"Not Qualified ({agg}/100) — …"` | `f"Not Qualified ({agg}/{_AGGREGATE_MAX}) — …"`, matching all three sibling branches |

**Neither was a wrong number** — `strong` is 0.98 and the section maxima sum to
100. **That is why they needed fixing**: instance 25 was four percentiles that had
agreed by luck and the whole suite stayed green. So the gates **move the
constants** and assert the rendered sentence follows, rather than asserting
today's value. Proved by reverting each: 3 of 7 fail.

### Baselines regenerated, and the diff reviewed

`tests/rendered_baseline/markdown.txt` (+30/−8) and `tests/cli_baseline/analyze.txt`
(+14/−22), **both entirely T6b** — the subtotal line and the closing sentence.
Word, Excel and PDF regenerated byte-identical. No routing baselines were touched.

### Found by running the release job, not by reading

`tests/test_cde_scoring_inputs.py` resolved `win_probability.py` from the repo
root. That is green in a checkout and **red in the sdist** with
`FileNotFoundError`, because release.yml deliberately runs from a directory with
no `nmtcapp/` in it — a new gate that would have failed the release on a tree
whose CI was green. It resolves through the **installed** package now, the way
`conftest.templates_dir` resolves the scaffold. Re-run clean.

**And a skip that was a gate not asking.** The unverified-eligibility test skipped
when "this fixture did not produce an unverified pipeline" — and it did skip, in
that same sdist run, because `Application.analyze()` re-enriches the pipeline and
the mapper answers. It now builds the undetermined state where the gate reads it
and **asserts its own precondition** instead of skipping on it. **This release adds
no skip.**

### Out of scope, recorded

- **Routing the engine into the CLI and the renderers.** 1.6.0; this round is its
  prerequisite. `analyze()` and `ApplicationAnalysis` are untouched.
- **The wrap layer.** `RecommendationSet.summary()` never wraps: re-derived on a
  neutral profile against **this tree**, **49 of 87 rendered lines exceed 78
  columns, max 659**, inside a 70-column rule. (Against 1.5.3 the same corpus gave
  36 of 84, max 802; the round's note said 183 of 446, which is a third corpus.
  The property is the same in all three and the *ratio* is now worse, because
  T1's round note and T2's disclosures are both long prose.) It escapes today only
  because the Streamlit page injects the fields into reflowing HTML rather than
  calling `summary()`. **`readiness_score.wrap_note` already exists and is
  public** — this is a call-site change, not a new mechanism. 1.6.0, with the
  routing.
- **`benchmark_comparison` is a dead parameter** of `recommend()` — accepted,
  never read. Removing it is a signature change.
- **The distress contradiction itself** is now *named* rather than *removed*: two
  surfaces still report different distress figures, and until the 2.0.0 rename the
  disambiguation lives in the constant's comment and this entry.
- **`MAX_SDIST_SKIPS`** — the sdist run measured **49** skips against a ceiling of
  45. Every one carries an explicit written reason and every one is environmental
  ("this is an unpacked sdist, not a checkout"); the count measures the environment
  as much as the tarball, and this release adds none. *(This line said **50**
  before the audit close. `release.yml` said 49 and the measurement is 49 — a
  third copy of one number, disagreeing with the other two, in a release whose
  own subject is numbers that disagree. Corrected, and the ceiling was raised to
  49; see below.)*

### AUDIT CLOSE — an amendment to 1.5.4, before it shipped

A read-only hostile audit of 1.5.4 returned SHIP-AFTER-FIX. **`v1.5.4` was never
tagged and never published**, so this is an amendment to the release above rather
than a new one; the version does not move.

**Everything here is a gate or a disclosure. No score moves.** Re-verified by the
same A/B as the header claim, widened to **nine** fixtures (sample and neutral
CDE × sample, all-ineligible, one-small-ineligible and mostly-ineligible
pipelines, plus 5-, 10- and 20-project sizes): every sub-score, both section
totals, both aggregates, the tier, the readiness composite, its grade and all six
components are **byte-identical to `4fcfb5b`**.

#### B1 — the gate named for this release's defect could not fail

`test_a_board_at_44_percent_is_not_told_to_reach_33_percent` was **dead from
birth**, and the same commit killed it: T2 added the gate *and* added
`_gating_unscored_clause`, which appends **every** `SUBSCORE_LABELS` value into
the gating item's `finding`. That item is `critical` and sorts first, so
`_item()`'s `needle in r.finding` matched `[0, 1, <the real item>]` for all seven
labels and `hits[0]` returned the **gating** item — which contains neither `0/10`
nor the board instruction.

Measured: the exact shipped false instruction was re-inserted into the Community
Accountability disclosure and the module stayed **green, 13 passed**.

`_item()` now matches `r.finding.startswith(needle)` — the disclosure item's
finding opens with its label; the gating item only mentions it mid-sentence. The
test additionally asserts both forbidden strings across the **whole rendered
corpus**, so the gate no longer depends on item selection at all. Proved both
directions: green on the shipped tree, red on the reinstated instruction.

#### B2 — a shipped false statement, in the release that exists to remove them

T4 introduced three `:.0%` renders and floored none of them. On **one $50,000
ineligible project in a $114,050,000 pipeline** — a share of 0.0438% — every one
printed `0%`, and the assessment sentence carried **no project count at all**:

> ELIGIBILITY FIRST: 0% of pipeline QEI is in tracts that are not a Low-Income
> Community…

`0%` and *no ineligible QEI* are the same words to a reader, and the two states
are a pipeline that passes the statutory gate and one that does not.

- **A non-zero share never renders as `0%`.** `<1%` instead. Applied to
  `unknown_note` as well.
- **Every surface that states the share now states the count.** A disclosure of
  what was measured, so it sits inside the principle T2 adopted.
- **The mirror is closed too, and the audit did not name it.** `f"{0.996:.0%}"`
  is `"100%"` — a pipeline with one small *eligible* project among nineteen
  ineligible ones would be told **100%** of its QEI is in a tract that does not
  qualify. False in the direction that makes a CDE withdraw a project it could
  have filed. Same rounding, opposite end, one branch of the same helper.
- **The threshold is derived from the render, not typed.** The helper formats the
  number and asks what came out, rather than hard-coding `0.005` as a second copy
  of one format spec's rounding rule.

Three new gates, all proved **RED against `4fcfb5b`**.

#### B3 — the round-provenance gate was still satisfiable by a mention

Narrowed twice before (module name → function name) and still open, because both
narrowings were **string searches over source**. Deleting the import and the
render from `2_Win_Alignment_Scorer.py` and leaving `pass  #
round_provenance_paragraphs` behind kept the suite green.

It now asserts an actual **`ast.Call`** node. A comment cannot satisfy it —
the AST does not carry comments at all, which is a property of the
representation rather than a cleverer pattern. Proved red by exactly that
mutation, on both pages.

**And `_STREAMLIT_PAGES` is derived from the pages directory** instead of being a
hand-maintained two-entry list — the same shape whose widening found the
About-page defect. It found a **third instance on the first run**:
`1_Pipeline_Analyzer.py` cites the closed round in rendered markdown prose and
rendered no provenance. It does now.

That page's citation is also why the **precondition** moved to the AST: the
string is split across two source lines by implicit concatenation, so the
characters `CY 2024-2025` never appear contiguously in the file. `grep` cannot
see this citation; the parser can.

#### B4 — two dead branches and an allowlist row for text that can never render

`special_targeting` and `unrelated_entities` had `_NOT_SUPPLIED_BASIS` entries and
`_unsupplied` guards that `unsupplied_inputs` can never reach: every input those
sub-scores read has a **measured substitute**. Proved by exhausting all
**2¹⁷ = 131,072** presence combinations of the seventeen scoring inputs — the
emitted set is the same seven sub-scores every time.

**Ruled: deleted, not made reachable.** The alternative reverses a *correct*
ruling — both sub-scores **are** scored, from a QEI-weighted measurement of the
CDE's own pipeline — so printing "NOT SCORED" over them would be a new false
statement in the opposite direction, which is the error
`test_a_cde_that_supplies_everything_is_still_given_scores` exists to catch.

The `fund_attribution_allowlist.txt` row adjudicating the unreachable Question 23
sentence went with it: an allowlist entry ruling on text no CDE can be shown is
the "registry entry that adjudicates nothing while appearing to" shape a session
correctly refused to create at 1.5.2.

Replaced by a gate that **derives** the reachable set from `CDE_SCORING_INPUTS`
and asserts `_NOT_SUPPLIED_BASIS` is exactly it, **both directions** — an
unreachable entry is dead weight that reads as coverage; a missing one is a
`KeyError` on a real CDE's run.

#### B5 — the skip breakdown was wrong, in a comment about stale hand-typed counts

`release.yml` claimed **7** `test_pinned_constants`; measured **10**. "The rest one
or two apiece" was wrong too — `test_small_claims` skips **6**, and
`test_121_financial_tables` and `test_release_floor` **3** each.

Corrected, **and derived**: the sdist job now emits the full per-module breakdown
from the junit report it already produces, so the next round reads a log line
instead of counting by hand.

#### A THIRD GATE WAS KILLED THE SAME WAY B1 WAS — the audit found one of three

The audit's premise was that B1 was the only gate this round wrote dead. It was
not. `test_page_one_discloses_defaults_for_every_scored_input` asserted
`"cde_inputs" in source` — the B3 shape, added by the same commit.

Measured: `_CDE_DEFAULTS_DISCLOSURE` was reverted to a hand-maintained **two**-key
literal (against seventeen scoring inputs) — the exact third copy that module
exists to remove — the import was replaced with `# TODO: derive this from
nmtcapp.intelligence.cde_inputs`, and the **full suite stayed green, 1,415
passed**.

It now asserts on the AST that the page **imports** `CDE_SCORING_INPUTS` *and*
that `_CDE_DEFAULTS_DISCLOSURE` is a comprehension **iterating** it. Both halves
proved red independently — the second catches the camouflaged form where the
import is kept and the dict hand-typed beside it.

The round's other four new modules were mutation-screened the same way and all
fire correctly.

#### `MAX_SDIST_SKIPS` — raised 45 → 49

`45` sat **four below** its own measurement, and this file's own sentence is that
*a ceiling below the thing it bounds is not a ceiling*. The direction of the error
is the opposite of this constant's recorded failure mode: too **low** makes the
FLOOR band too **tight** and can fail a floor that is correct.

Free today — the FLOOR band is **identical at 45 and 49** — and `FLOOR` was
re-derived from a real sdist run this round regardless, so no unmeasured number
is being accommodated.

#### Recorded, not fixed

- **N3** — the registry gate walks only `attrs.get("literal")` and is blind to
  `attrs["subscript"]` reads. Low exposure (the model must default every read),
  but the gate asserts less than its name. Not touched this round.
- **N7** — a wholly-unverified pipeline gets no disclosure on the
  recommendations surface, because `unknown_note` renders only when the
  eligibility gate fires. The round's *unknown ≠ ineligible* ruling is correct
  and is what produces the silence; the silence itself is undisclosed. **1.6.0.**
- **N8 (latent)** — the gate item's `action`, `expected_impact` and
  `quantified_improvement` all say *"the items below"*. Rendered alone, three
  sentences would be false of their own artifact — the T6b class, reintroduced
  by T4. Not reachable in the audit's 72-case matrix (minimum item count 6), and
  no reachable path was found this round. Not built for.
- **The `unknown_note` share floor is a fix by inspection, not by reproduction.**
  `<1%` and the project count are applied to it identically to the two
  eligibility surfaces, and `_share_text` itself is gate-tested at both ends —
  but a small non-zero `unknown` bucket could not be driven end to end, because
  `Pipeline.sample()` ships pre-verified eligibility data and the live mapper
  resolves any project set unverified. Named here rather than left implied.

#### N4 — a docstring measurement that described no state of the tree

`test_recommendation_surface_disclosures`'s headline read "`CY 2024-2025` 13 hits,
`CY 2026` 0" as one observation. No revision produces both halves. Re-measured and
stated **per revision**; what the 13 counted could not be established and is
recorded as such. No assertion ever read the figure.

---

## [1.5.3] — 2026-08-22

**PATCH. No public name changes, no score moves, no new disclosure content.**
T1 changes where one string is laid out, T3 is an API migration with identical
rendering, and T2/T4 are gates and derived figures. `overall_score`, `grade`,
every component weight and every rendered number are byte-for-byte what 1.5.2
shipped.

### T1 — the 1.5.2 disclosure was live and cut off at the right edge

1.5.2's F2 put an honest two-currency deduction table on the Pipeline Analyzer,
the surface that had rendered the readiness composite four ways with no
disclosure at all. **It shipped clipped.** `st.code` emits `<pre>` with
`white-space: pre`, which **never wraps at any viewport**, and the note's prose
paragraphs were single lines of up to **715 characters**.

**MEASURED IN THE BROWSER against the deployed app**, not inferred from a
screenshot — Chrome at a 1512 px window, 2026-08-22:

| | |
|---|---|
| font | "Source Code Pro", monospace 14px |
| character advance | 8.4 px |
| block client width | 1052 px → **125 columns visible** |
| block scroll width | 6038 px → **5.7× wider than its own box** |
| longest line | **715 characters** |
| prose lines over the visible column | **7 of 9** |

The clauses falling off the edge were the load-bearing ones: *what was
withdrawn*, *why*, and the *no-trade-off rule*.

**THE FIX IS AT THE CALL SITE, NOT AT SOURCE, AND THE FIRST ATTEMPT WAS
REVERTED.** Pre-wrapping the note inside `narrative_withdrawal_note` is the
obvious move and it is wrong, because it makes the *wrapped* form canonical and
every surface that does not want it then has to undo it. Two things broke, both
found by execution:

- **Markdown cannot undo it losslessly.** `textwrap` breaks on hyphens, so
  `jobs-per-$1MM-QEI` splits across two lines and re-joining on spaces yields
  `jobs-per-$1MM- QEI` — a space inserted into a unit token, in a document a
  CDE files.
- **Carrying the breaks into markdown instead breaks a gate.**
  `test_attributed_claims` treats a clause as a wrap only when the same
  sentence appears unbroken somewhere in the corpus — "one clause seen through
  two geometries" — and markdown *was* that unbroken geometry. Wrapping it too
  left three fragments with no whole parent and the gate reported them as
  uncited attributions inheriting a ruling by substring.

So the note stays **logical paragraphs**, and layout became a rendering concern
with **one shared implementation**: `_wrap_note` is promoted to public
`readiness_score.wrap_note`, which `nmtcapp analyze` already used and which the
Streamlit page now calls. One copy of the rule, not three.

**RENDERED BEFORE/AFTER, ALL THREE SURFACES** (all-six-docked pipeline):

| surface | before max | after max | over the observed 83-col budget |
|---|---|---|---|
| Streamlit `st.code` | **715** | **78** | 16 → **0** |
| `nmtcapp analyze` | 126 | **80** | 15 → **0** (80 = 78 + the CLI's 2-space indent) |
| markdown | 717 | 717 | not measured — markdown reflows; its indented code block is recorded as an open gap |

**Both fixed-width surfaces are now inside the budget**, and the markdown
document is unchanged apart from two padding lines. `analyze.txt` moves (+48 /
−30): the rows gain their `BASIS:` continuation and the `jobs-per-$1MM-` break
is gone. Verified by regenerating every baseline, not by reading the code.

### T2 — the frame gate named three surfaces; there are four

`tests/test_render_frame_geometry.py` already carries the right rule — *no
rendered text may fall outside the frame that is supposed to hold it* — and
rules PDF, Word and Markdown explicitly. `streamlit_app/` produces no filed
artifact, so it sat outside the sweep: **the surface exists, the gate's surface
list does not include it** — the same shape as 1.5.2's F2 one release earlier.

**NEW: `tests/test_streamlit_frame_geometry.py`.** A sibling rather than a
section, because the existing module opens with `pytest.importorskip("reportlab")`
and a Streamlit assertion parked there **skips silently** wherever reportlab is
absent.

**PROVED RED TWICE**, both against the code that actually shipped:

1. measuring the unwrapped note — **10 prose lines over the column, longest 715**;
2. restoring 1.5.2's `st.code(rs.narrative_note, language=None)` — fails naming
   the file and line.

**SCOPE LIMIT, DECLARED.** This gate **counts characters; it does not measure
rendered width.** A PDF frame is a measured box; a browser container's width
depends on viewport, sidebar, zoom and resolved font, none of which exist in a
test process. 125 columns is a measurement of one window on one machine, and
hard-coding it would be an approximation dressed as a bound — which is how the
proximity gate spent a release satisfiable from 69 characters away. The bound is
**78 columns**, derived twice from shipped code (`NOTE_PROSE_WIDTH` 76 + the
CLI's 2-space indent; `textwrap.wrap(fund, width=64)` under a 14-space indent),
and both derivations are re-checked by the gate so the constant cannot drift.

**THE OTHER THREE PAGES WERE SWEPT, and the negative is recorded rather than
assumed:** `st.code` appears **exactly once** repo-wide. `st.text`, `st.json`,
`st.table`, `st.latex` and `st.help` appear **zero** times; the five
`st.dataframe` calls are reflowing widgets. The gate recomputes that list from
the AST on every run, so the next `st.code` cannot be invisible the way this one was.

**THE ROWS ARE IN THE BUDGET TOO, AND THE RATCHET THAT EXEMPTED THEM IS GONE.**
The first cut of this release wrapped the prose and left the pre-formatted
deduction rows on a **ratchet at 124 columns** — "they may not get wider".
**That is a bound above the budget, so the gate certified the exact lines that
clip**, in the module whose whole subject is lines that clip.

Retired after **observing the running app in Chrome** rather than deriving it —
which was this release's own stated CANNOT-ESTABLISH:

| route / window | block | columns | clipped |
|---|---|---|---|
| 1512 px, root → sidebar nav | 1052 px | 125 | 0 |
| **1512 px, direct link to the page** | **704 px** | **83** | **2 rows** |
| **1180 px window** | **720 px** | **85** | **2 rows** |

`layout="wide"` is set by the **entrypoint** script, so a direct link or
bookmark straight to the Pipeline Analyzer renders in the centred 704 px
column. **The narrow case is not an unusual laptop — it is what a shared link
does.** At 85 columns the reader kept

```
Impact Metrics            38.2/100 at a 20% weight  ->  DOCKED 12.4 POINTS  [sc
```

and lost `hema.IMPACT_BENCHMARKS (HOUSE)]`. **The deduction survives; the tag
saying it is this tool's own band does not** — the worst token on the line to
lose.

**Fixed as a continuation, not a re-layout.** The rows already had one: the
`FUND:` lines. `wrap_note` now moves the basis tag to a `BASIS:` continuation
at the same indent, so the table gains a line and keeps its shape. The tag is
**moved, never re-wrapped**, so no token is broken. The row head is a constant
**78 columns** — the label field is 24 (longest label 22) and the deduction is
`4.1f`, which also **aligns the DOCKED column** for the first time; a two-digit
deduction used to shove the row a character wider than a one-digit one.

**Every rendered line is now held to one bound. There is no exemption left.**
Proved RED at the old value: with the rows passed through as before, all six
fail at 113–123 columns — every one of which the 124-ratchet called green.

**Also fixed, same rule:** `wrap_note` wraps with `break_on_hyphens=False` and
`break_long_words=False`, so `jobs-per-$1MM-QEI` is no longer split across
lines. That break was in the shipped 1.5.2 CLI baseline; it is gone.

### T3 — a lapsed deprecation the app could not have survived

`use_container_width` was announced for removal **after 2025-12-31 — eight
months ago.** It still works only because Streamlit has not pulled the shim, and
`streamlit_app/requirements.txt` pins Streamlit by a **floor**, so Cloud
resolves the version: it served **1.62.0** from a commit that did not move.
**The app can break with no commit from this repository.**

**COUNTED, NOT READ OFF A DEPLOY LOG: 19 call sites, not ~30.** `plotly_chart`
7, `pyplot` 5, `dataframe` 5, `download_button` 1, `button` 1 — 18 `True` → 
`width="stretch"`, 1 `False` → `width="content"`. One was a multi-line call with
no `st.` on the same line, which a line-oriented sweep misses.

**VERIFIED AGAINST 1.62.0 ITSELF**, installed for the purpose rather than
against whatever a local venv resolves: all five widgets accept `width=`.

**NEW GATE 5** in `tests/test_streamlit_deployment_pin.py` — the module whose
subject is exactly this skew. Proved RED by re-injecting one call site. Its
scope limit is stated: it reads keyword *names* from the AST, and there is no
machine-readable list of Streamlit deprecations, so it covers the one kwarg
actually past its removal date rather than claiming to cover deprecation
generally.

**THE FLOOR RULING (requested; no change made).** The asymmetry — this package
pinned by equality, Streamlit by a floor — is **not deliberate. It is
unexamined.** The 1.5.0 S6 ruling recorded in that file reasons entirely about
the *first-party* pin, and its argument does not transfer: the equality pin
exists because source and library deploy from different places and must
provably match, which is a first-party problem. **But the exposure is real and
one layer out**, and it is what T3 just paid for. Pinning Streamlit by equality
is *not* the fix — it converts a silent break into a hard resolution failure on
every yank and adds a bump to every release. The defensible options are an
upper bound (`>=1.28.0,<2`) or leaving the floor and gating the APIs. **1.5.3
does the latter and rules the choice open for 1.6.0**, because changing a
resolution constraint is not a patch-level act.

### T4 — every moved figure re-derived by execution

Rebuilt and re-measured; **not one number here was typed from the previous
value.**

| figure | 1.5.2 | 1.5.3 | how |
|---|---|---|---|
| collected tests | 1,351 | **1,363** | `pytest --collect-only -q` |
| new test modules since v1.4.0 | 11 | **12** | tree walk vs. tag |
| swept constants | 227 | **229** | census (`NOTE_PROSE_WIDTH`, `_CONTINUATION_INDENT`) |
| `release.yml` `FLOOR` | 650 | **650 (unmoved)** | `((1363−45)//2)//10*10 = 650` |
| `tests/cli_baseline/analyze.txt` | — | **+48 / −30** | regenerated |
| `tests/rendered_baseline/markdown.txt` | — | **2 lines** | regenerated |
| `rendered_baseline/{pdf,word,excel}` | — | **unchanged** | regenerated |

`FLOOR` does not move: 1,363 collected keeps it inside its derived band. The
published test count is corrected in `README.md`, `CONTRIBUTING.md` and
`streamlit_app/app.py` — the three files that agreed with each other while the
tree had moved, which is the 1.5.1 defect this table exists to prevent.

**`MAX_SDIST_SKIPS` is left alone.** It is 45, it bounds MODULES while being
derived from TESTS, and a skip count of 49 on 3.14 sails past it firing nothing.
That is a **1.6.0 ruling** and is not touched here.

### Out of scope — recorded, not attempted

- **Routing `RecommendationEngine` into the CLI and renderers.** The two engines
  are **disjoint**: `cli.py` never imports it and no renderer does. That is the
  usefulness regression 1.5.2 knowingly shipped, and it remains open for 1.6.0.
- Re-laying-out the deduction rows (T2's open finding above) · the
  readiness-to-file checklist methodology · the 2.0.0 deletion of
  `overall_score` / `grade` / `GRADE_THRESHOLDS` · per-QLICI evidence ·
  `MAX_SDIST_SKIPS` · the 3.14 annotation-text assertion ·
  `test_wheel_completeness` · F4-E′.

---

## [1.5.2] — 2026-08-21

### AUDIT ROUND — 2026-08-22

A hostile audit of the T1–T4 work returned **SHIP-AFTER-FIX, one blocker**. It
found the code sound: T1's withdrawal, T2, T3 and T4 are correct and it could
not break the substance of any of them. **The blocker was not code. It was a
false factual claim about test coverage, written into this file and into a
shipped test module in block capitals — the exact defect class this release
exists to close in T2.** Six findings, all closed below, every figure
re-derived by execution rather than inherited. **1.5.2 stands**; nothing about
the release's version, its scores or its public API changes.

**B1 — the declared coverage hole does not exist.** Corrected in place above.
Five sites carried the claim, not the two first identified: this file and four
passages in `tests/validation/test_readiness_narrative_withdrawn.py`. The
fixture gap it stood in front of is now genuinely closed —
`_score_from_pipeline` takes an explicit `enriched=` flag and a fourth,
non-degraded shape joins the parametrisation, so the analysed-pipeline path
reaches all six components. Measured: the same eligibility reversion that
produced 7 red now produces **8**, and the new one is a `pipeline` case; a
distress reversion goes from 2 red to **3** the same way.

**F1 — the deduction table quantified one side of a trade.** T1's table renders
six house bands into **one commensurable currency**, and an ordered, quantified,
sourced loss list is a priority list however hard the surrounding prose
disclaims it. Measured, and this is the finding:

```
3 states -> 6 states, distress unchanged
  readiness 57.8 [C] -> 67.8 [C]   exactly the 10.0 the table itemised
  CDFI Fund base score under WinProbabilityModel   NO MOVEMENT

2 states @100% severe -> 3 states @80% severe
  readiness       73.9 [B] -> 76.0 [B]   UP 2.1
  distress sub       100.0 -> 90.0       DOWN
  Fund base score       78 -> 77         DOWN
```

A full headline point per state, worth nothing at the Fund's gate — and the
move that buys the second one **costs** a Fund point. The fix is a second axis
in the `[basis]` column and a **partition**: rows whose underlying quantity the
Fund also scores are subtotalled apart from rows that are house bookkeeping end
to end, each row states the Fund's relation to its own quantity, and a closing
paragraph states that the two blocks are not the same currency. The table
stays; F4's rule — *a tool may decline to advise, it may not deduct silently* —
is untouched, and every per-row deduction still renders.

**F2 — Streamlit deducted silently, and this round had widened the gap.**
`streamlit_app/pages/1_Pipeline_Analyzer.py` rendered the composite three ways
plus a six-component bar chart and carried **no readiness disclosure at all**:
an AST scan of every rendered string on the page found four readiness claims
and zero anchors. Pre-existing — but CLI and markdown went from a
one-component notice to a six-component table this release while Streamlit went
from nothing to nothing, under a refusal claim this release ships as an
executed test. **And the gate that blocks exactly this could not see the page**:
`test_pinned_constants`'s proximity gate iterated the four document surfaces
and three text surfaces, and Streamlit was in none of them. The page now reads
`readiness_inline_qualifier()` and `readiness_weights_note()` from
`renderers/_methodology`, renders the withdrawal note in full, and **every
Streamlit page is now a proximity surface**. Extending the gate immediately
found a second instance: the About page's Limitation 7 was a substantively
correct disclosure **retyped in its own words**, invisible to the anchors. It
now interpolates the shared function.

**F3 — four of T4's six sites could silently revert.** Reverting `WIN_P25` /
`WIN_MED` / `WIN_P75` / `WIN_TOP10` from `WINNER_IMPACT_BENCHMARKS` back to the
hardcoded `6.0 / 10.0 / 18.0 / 28.0` they replaced left the **entire suite
green — 1,332 passed**. At `fde3eca` the twins agreed by luck. This is the
`Q25_QEI_BASIS_CLAUSE` three-copies pattern and the `maps._MED_PRIORITY` drift
pattern, both of which have bitten this package before.
`test_grade_threshold_twins` now covers all six sites, one case per percentile
plus a non-vacuity twin: **5 red** under that reversion.

**F4 — five working evasions of the T2 comment gate, five closed, one
declared.** The gate's mechanism and its red-proof are honest — restoring the
exact `fde3eca` block still goes red and still names the constant — but five
ways of writing the same false attribution passed straight through it, and
passed *silently*. A blank line above the assignment (A), the sentence inside
the dict literal (B) or as a trailing comment (D) were region bugs.
*"NOT A HOUSE FIGURE. The CDFI Fund publishes this weighting…"* (C) was exempt
**because it said "HOUSE"** — the most dangerous shape available, an explicit
denial immunising a false claim. And appending to an already-disclaimed block
(E) was undetectable on all 13 HOUSE-ruled constants that carry one, which is
how these defects actually arise. All five now go red. The granularity question
was **measured before it was decided**: the broad predicate per sentence flags
24 legitimate audit sentences, the narrow one flags five — so the gate is two
layers, block-level broad and sentence-level narrow, with five hand-written
rulings and a test that fails if any ruling stops matching. **What remains open
is declared in the gate's own scope limit**: a sentence appended to a disclaimed
block naming an authority and stating **no number** is caught by neither layer,
and closing it costs the 24-entry allowlist this module has twice refused.

**F5 — "established" overclaimed, by the page's own admission.** The About page
led with *"The reconciliation is now established, from the primary source"* and
closed four paragraphs later with *"The CDFI Fund does not print the
reconciliation itself."* It now reads **"not printed anywhere; it is
NECESSARILY IMPLIED BY THE PRIMARY SOURCES"**, which is the claim the evidence
supports. **The underlying claim is not weakened — it is stronger, on two
anchors the round missed, both opened first-hand:** Review Process **PDF p.2**,
*"the difference between the two reviewer base scores, divided by the higher of
the two base scores"* — establishing that a base score is a quantity **each
reviewer produces** — and Allocation Application **PDF p.65** (printed p.38),
*"Total Maximum Points for Part II: 25 points"*, matching Part I's 25 at PDF
p.40. So one reviewer's base score maxes at 25 + 25 = **50** and two aggregate
to **100**, on which the published 85 gate and the worked 40 + 38 = 78 example
are both coherent. Both instruments were re-hashed before quoting and both
match the values pinned in `renderers/_round_provenance`.

**Recorded by this round, not attempted.**

- **Pricing the other side of F1's trade.** Reporting, per component, what
  recovering it does to the Review-Process-scored total is the only fix that
  removes the asymmetry rather than annotating it. It is **methodology** — it
  requires deciding what "recover geographic diversity" means as a change to a
  real pipeline — and this package has refused to invent that every time it has
  come up. The second axis annotates the asymmetry; it does not remove it, and
  `narrative_withdrawal_note`'s docstring now says so in those words.
- **F4-E′, declared in the gate's own scope limit**: a sentence appended to an
  already-disclaimed comment block that names an authority and states **no
  number** is caught by neither layer.
- **The prompt for this round predicted a residual gap that is not there.** It
  expected every six-component test to reach `"ok"` through
  `Pipeline.sample()`'s pre-verified shortcut, leaving the adapter's own live
  path — lookup → `_enrich_via_api` → `"ok"` — exercised by no test.
  Instrumented across the whole suite: **six tests** drive a real `NMTCMapper`
  through `_enrich_via_api` and compute a six-component readiness score off the
  result, in `test_qlici_not_supplied` (four), `test_no_fabricated_output` and
  `test_truncated_lists`. Nothing to build.

**F6 — one word in a docstring.** The justification for keeping two emitters
said *"Two emitters here never read `component_scores`."* **The first one
does** — `if "distress_concentration" not in scores` is a membership test on
it. Both are clean by another route, verified by enumeration: emitter 1 reads
the **key set**, never a value, and key absence is a fact about the run;
emitter 2's 14 reachable `issues.append` sites all carry a statutory or
data-integrity referent. **The reasoning is corrected in all three places it
was written; the code is unchanged.**

---

**PATCH, and the establish step is what ruled it one.** T1's first question was
whether `strengths`, `weaknesses` and `recommendations` are public API. They
are — the real names are `top_strengths`, `top_weaknesses` and
`recommendations`, all three are dataclass fields on `ReadinessScore` and all
three are keys of `to_dict()`. **So they are EMPTIED, not removed.** Removing
them is a breaking change and belongs with the 2.0.0 deletion of
`overall_score`, `grade` and `GRADE_THRESHOLDS`. Two fields are ADDED —
`narrative_withdrawn` and `narrative_note` — because an empty list and a
withdrawn one read identically to a JSON consumer, which is the machine-reader
version of the defect the 1.5.1 geographic withdrawal exists to avoid. No
public name is removed or renamed and no score moves on any input.

### T1 — the readiness composite's narrative is withdrawn

`readiness_score._identify_strengths`, `_identify_weaknesses` and
`_build_recommendations` were the entire mechanism by which a band this tool
set for itself became an instruction to restructure a real pipeline.

**The surface map, established before anything was changed.** Of the eleven
surfaces this package renders, exactly **two** carried composite narrative and
exactly **two** carry `RecommendationEngine` output, and they are disjoint:

| Surface | Readiness narrative | `RecommendationEngine` |
|---|---|---|
| `ReadinessScore.summary()` → `nmtcapp analyze` | **yes** — all three lists | no |
| `renderers/markdown_builder` exec summary | **yes** — `top_strengths`, `recommendations[:3]` | no |
| `word_builder` / `pdf_builder` / `excel_builder` | no | no |
| Streamlit 1 — Pipeline Analyzer | score + grade only | no |
| Streamlit 2 — Win Alignment Scorer | no | **yes** |
| Streamlit 3 — Optimizer · Streamlit 4 — About | no | no |
| `Application.recommendations()` · notebook 03 | no | **yes** |

**Every trigger in all three functions was a house band.** This package's own
registry rules `READINESS_SCORING_WEIGHTS` an "unsourced house heuristic",
`IMPACT_BENCHMARKS` "this tool's own screening bands" and
`TARGET_DISTRESS_THRESHOLDS[target_deep_distress]` an "internal scoring band";
`MIN_GEOGRAPHIC_DIVERSITY`'s comment records that the CY 2024-2025 Review
Process scores no state count.

**Withdrawn, not silently emptied**, on this package's own precedent: *an
absent recommendation and a withdrawn one read differently to a CDE who ran the
tool last week.* One authority — `readiness_score.narrative_withdrawal_note()`
— is read by both surfaces, so the disclosure cannot drift between them.

**And the deductions are stated, which is the half that was easy to lose.** The
1.5.1 audit's F4 rule — *a tool may decline to advise; it may not deduct
silently* — was written about geography alone. T1 withdraws advice for **all
six** components, so F4 now binds six times over. What replaces the advice is
not silence but the composite's own arithmetic: every docked component, its
sub-score, its weight, its deduction in points, and the name of the house
constant that produced it.

**What is retained, and why it is not the same class.** Two emitters in
`_build_recommendations` survive under a heading that says they are not
composite-derived: the degraded-data notice and the validation-issue echo. The
reason is that **no house band decides whether either fires** — not, as this
entry and both docstrings originally put it, that neither reads
`component_scores`. **The first one does** (1.5.2 audit, F6): its trigger is
`if "distress_concentration" not in scores`, a membership test on
`component_scores`. It reads the **key set**, never a value, and key absence is
a fact about the run — eligibility data would not load — rather than a
threshold that was crossed. The echo reads nothing from the composite at all;
verified by enumeration, all **14** reachable `issues.append` sites carry a
statutory referent (a tract that is not a LIC, a QLICI exceeding its QEI) or a
data-integrity one (a missing field, a non-positive cost, a negative job count,
one figure disagreeing with itself across two surfaces of the same document).
**The code was right and is unchanged; the reason given for it was not.**

**THE CLI IS NOW SILENT ON IMPROVEMENT GUIDANCE, AND THIS ROUND SAYS SO RATHER
THAN SHIPPING IT QUIETLY.** The §2 map above is why: `cli.py` never imported
`RecommendationEngine`, and neither does any renderer. So the two surfaces T1
strips are exactly the two that cannot reach the sourced engine. The withdrawal
note states this in the tool's own voice — *"IT IS NOT REACHED FROM HERE"* —
and names `Application.recommendations()` and the Win Alignment Scorer as where
the Review-Process-cited guidance actually lives. **Wiring a second engine into
the CLI is not attempted here**; that is a feature, not a patch.

> **Is a bare grade with no advice better or worse than today?** Asked because
> the composite still prints a number and a letter on every surface, and T1
> does not change that.
>
> **Better, and the asymmetry is the reason.** Today's narrative tells a CDE to
> substitute projects and add sectors on bands with no federal referent, and
> the measured case is on the record: following the withdrawn geographic advice
> moved a sample pipeline from *Highly Qualified* to *Not Qualified* under the
> Fund's own gate while the readiness letter did not change. A restructured
> pipeline is not recoverable; inaction is. After T1 the grade arrives attached
> to an explicit statement that it has no Fund referent and an itemised account
> of what docked it — strictly more information than "Strong deep/severe
> distress concentration", and it instructs nothing.
>
> **It is a partial fix and should not be read as more.** The headline number
> and letter still overstate what they are, and only the 2.0.0 deletion fixes
> that. T1 does not need to wait for it: the harm being removed is instruction,
> the harm remaining is over-prominence, and removing the first does not make
> the second worse.

### T2 — a live false federal attribution in the source, and the sweep found a second

`data/schema.py`, directly above the weights, read for the life of the constant:

> `# Weights reflect relative importance in CDFI Fund published scoring rubric.`

**False, and contradicted by this package's own registry**, which rules the same
constant an unsourced house heuristic whose weighting *"the CDFI Fund publishes
no"* version of. **The identical defect 1.2.0 removed from
`MIN_GEOGRAPHIC_DIVERSITY`** — *"CDFI Fund historically prefers ≥3 states"* —
one dict away in the same file, surviving that fix by five releases.

**Two independent reasons no gate could see it**, and both had to hold at once:
`test_fund_attribution_source` parses `.py` files with `ast` and walks string
nodes, so **a comment is not a node**; and its `_BAR` detector requires a
figure, which this sentence does not contain.

**THE SWEEP FOUND A SECOND, PREVIOUSLY UNKNOWN.** `# CDFI Fund NMTC program
hard constraints` sat above `NMTC_PROGRAM_CONSTRAINTS`, and that header is
false about **all six keys in two different directions**: `credit_rate` and
`compliance_period_years` are **IRC §45D(a)(2)** — statute, not the agency —
while `standard_credit_price` and `cde_fee_rate_typical` are house market
assumptions the registry rules in the Fund's own negative (*"The CDFI Fund sets
no credit price"*, *"sets no fee rate"*). "Hard constraints" was the second
false word.

**The broad comment census: 47 at `fde3eca`, 48 on this tree.** Applying
`_is_prose_attribution` to every contiguous comment block under `nmtcapp/` and
`streamlit_app/` yielded **47** blocks naming an authority and stating a bar at
the base commit. Read individually, **all 47 are the audit notes this package
writes to record why a figure is house** — the disclosure record, not defects —
and **the `schema.py` sentence is not among them**, because it has no digit.

> *Both figures are stated because the second one is this round's own.
> Re-measured on the post-fix tree: **48**. The delta is +1 in `schema.py`
> (the corrected weights comment quotes the Fund in order to deny it), +1 in
> `1_Pipeline_Analyzer.py` (the T4 note recording the four twins), and **−1**
> in `readiness_score.py`, where the withdrawn geographic recommendation's
> comment went with it. All three are audit notes — the census class itself.
> Publishing only the 47 would have shipped a stale hand-typed count in the
> round whose subject is stale hand-typed counts.* A 47-entry allowlist is the one nobody reads,
which is the failure mode that put six fabricated citations into the sibling
allowlist in the first place.

**So the gate is not the broad sweep.** `test_no_house_constant_is_attributed_
to_the_fund_in_its_own_comment` asks the narrow question the broad sweep
cannot: *does a comment contradict the registry?* A constant already ruled
**HOUSE** may not carry an undisclaimed Fund attribution in the comment block
that defines it. No allowlist, fails closed on a floor of examined constants,
and it is the exact shape of both known instances. **Docstrings needed no new
detector and that is proved rather than assumed** — they are `ast.Constant`
nodes already scanned, asserted by
`test_docstrings_are_already_covered_by_the_existing_string_scan`.

### T3 — the 25 ↔ 50 reconciliation, retrieved and now cited

The About page recorded the two-reviewer reading as *"not verified against the
primary source in this release … an open item, not as a fact about the CDFI
Fund"*, and the 1.5.1 allowlist ruling said explicitly that no citation was
offered because none had been opened. **It has now been opened.**

**Retrieved first-hand and text-extracted locally with `pypdf`** — not fetched
through a summarising model, which is the provenance failure this cycle exists
to correct. CY 2024-2025 NMTC Program Review Process, 7pp, 187,497 bytes,
SHA-256 `ad0dc777eab0dc8cf437d970418bcdbea8403eb99b79dd1662f4ce94eab98749`,
2026-08-21. **PDF p.2, verbatim:**

> "The CDFI Fund's Phase 1 review process, for all eligible Applicants,
> required **two reviewers** to independently evaluate and score the Business
> Strategy and Community Outcomes sections of each Application."

**PDF p.3, verbatim:** *"an aggregate score of at least 40 out of a possible
total of **50 points** in each of the two scored Application sections; and (ii)
an aggregate base score (excluding priority points) of at least 85 points."*

**The Application side was re-verified the same day.** Its SHA-256 and byte
count match the values already pinned in `renderers/_round_provenance`
**exactly** — an independent confirmation of that pin — and PDF p.40 (printed
p.13) reads *"Total Maximum Points for Part I: 25 points, plus up to 10
additional 'priority points'"*.

**What is quoted and what is inferred is kept apart on the page.** The
two-reviewer fact and both point figures are quotations. That the 25 is *per
reviewer* is the inference joining them, and it is the only reading on which
both published numbers and the 85 gate are simultaneously true — at 25/section
the aggregate base maximum is 50 and an 85 gate is unreachable; at 2 × 25 = 50
it is coherent, as is that page's own worked example of 40 + 38 = 78 falling
short. **The CDFI Fund does not print the reconciliation itself and the page
does not claim it does.** The allowlist entry is re-ruled `DISCLAIM` → `CITED`.

### T4 — a hand-typed competitive threshold, and three more the gate found

`streamlit_app/pages/1_Pipeline_Analyzer.py` hardcoded a `_score_color` ladder
re-typing **50 / 70 / 85** and drew `axvline(x=70)` labelled **"Competitive
(70)"**. `tests/pinned_constants.txt` has documented these twins since 1.5.1 and
closed: **"no gate reads either."**

- **The 70 and 85 were twins** of `GRADE_THRESHOLDS["B"]` and `["A"]`. Both now
  read the constant.
- **The 50 was an ORPHAN**, not a stale twin: `GRADE_THRESHOLDS`'s lower cuts
  are C=55 and D=40, so the chart's leftmost colour boundary corresponded to no
  band this package defines anywhere. Gone.
- **"Competitive" was a claim about the Fund with no Fund referent** — the same
  shape as T2, rendered to a CDE rather than hidden in a comment. Relabelled
  *"This tool's grade-B cut (70) / not a CDFI Fund threshold"*, and the gate
  requires the label to name **both** the band and its provenance, so
  withdrawing the false word cannot leave an unexplained dashed line.

**FOUR MORE TWINS AND TWO MORE COMPETITIVENESS CLAIMS, found by the gate rather
than known in advance.** The same page's impact chart hardcoded
`WIN_P25/WIN_MED/WIN_P75/WIN_TOP10` as exact copies of
`historical_awards.WINNER_IMPACT_BENCHMARKS`, drew them under **"Winner p25 /
median / p75 / top 10%"** labels, shaded a **"Competitive zone"** across them,
and stamped **"✓ Competitive range"** in white bold on the CDE's own bar.
`tests/scoring_attribution.txt` already rules all seven of that dict's keys
**HOUSE and unsourced**, and `historical_awards.py`'s own header states the
*"CDFI Fund Annual Reports"* series it cites **does not exist**. That header
exempted the values as "NOT SHIP-BLOCKING" on the ground that *"none of these
constants reaches a rendered application"*, verified by grepping the four
**generated documents** — **the exemption never covered this screen**, and the
same header lists "the Streamlit pages" among the consumers. This is 1.3.0 B1
exactly: *producing no file is not the same as reaching no filing.* The values
are now derived from the constant, the verdicts are gone, and a caption states
whose figures they are. **Re-deriving what a winner percentile is remains
methodology and is not attempted.**

### Gates, and every one proved red

| Gate | Proved red by | Result |
|---|---|---|
| `test_readiness_narrative_withdrawn` (57 cases) | restoring the impact recommendation | 8 red across **both** fixture paths |
| same | restoring `_identify_strengths`' eligibility branch | **8 red** — 7 hand-built plus the `enriched:` pipeline case |
| same | restoring `_identify_weaknesses`' distress branch | **3 red** — 2 hand-built plus the `enriched:` pipeline case |
| `test_no_house_constant_is_attributed_…_comment` | restoring both T2 comments | 2 red, named by constant |
| `test_grade_threshold_twins` (9 cases) | restoring the ladder, the label and the four winner-impact percentiles | 6 red |
| `test_pinned_constants._disclosure_proximity_failures` | stripping the Streamlit readiness disclosure | 1 red, naming the page |

**A COVERAGE FINDING, AND THE FALSE DIAGNOSIS THAT SHIPPED WITH IT.** The second
row above was measured honestly and explained wrongly, and the wrong explanation
shipped in this file and in the new test module in block capitals. What it said:

> `nmtc_mapper` is not installed in this suite's environment, so a pipeline
> built through `Application.analyze()` runs the degraded path and
> `compute_readiness_score` emits four components, not six.

**All three limbs were false**, and 1.5.2's audit is what caught it. Re-derived
by execution:

1. **The library is installed.** The **distribution** is `nmtc-mapper` 0.5.0 —
   the floor `pyproject.toml` pins. The **import name is `nmtcmapper`**. The
   round probed `import nmtc_mapper`, which raises, and read the raise as
   absence. `tests/integrations/test_mapper_contract.py` has always imported
   the right name and has always passed.
2. **The live path runs.** `NMTCMapper()` loads **85,395 census tracts** from
   the cached CDFI Fund workbook, reports `data_source == "cdfi_fund"`,
   geocodes, and `enrich_pipeline_eligibility` returns
   `eligibility_data_status == "ok"`.
3. **The suite reaches six components constantly.** Instrumenting every
   `compute_readiness_score` call across the suite: **429 calls, 339
   six-component, 165 of those through `Application.analyze()`, from 147
   distinct tests in 31 files.** Six of those tests reach six components
   through the adapter's **real** live path — `_enrich_via_api` with an actual
   `NMTCMapper`, not a mock.

**WHY A TRUE MEASUREMENT PRODUCED A FALSE DIAGNOSIS.** The seven-red row
reproduces exactly. Its cause was the test file, not the environment:
`_project` sets `is_nmtc_eligible=True`, so every fixture project is already
`is_enriched`, the adapter takes its "already enriched" short-circuit, declines
to vouch for a lookup it did not perform, and stamps `pre_enriched` over
`Pipeline.__init__`'s fail-closed `"unenriched"`. **The fixtures were degraded
because the module built them degraded.** Removing the library would not have
moved the measurement by one case. The mechanism carrying the rest of the suite
to six is `Pipeline.sample()`, which stamps `"ok"` at construction as the one
path documented to vouch for its own pre-verified data — `core/pipeline.py`.
The round never looked there.

**Both halves are fixed.** Every occurrence of the claim is corrected — five
sites, not the two first identified: `CHANGELOG.md` here and four in
`tests/validation/test_readiness_narrative_withdrawn.py`. And the fixture gap
the false claim was standing in front of is actually closed:
`_score_from_pipeline` gains an explicit `enriched=` flag and a fourth,
non-degraded shape joins the parametrization, so the analysed-pipeline path now
reaches all six components and is sensitive to a reversion in either
eligibility-dependent branch. The two tests that assert the degraded path on
purpose keep asserting it, and one of them now asserts the **corrected** cause
by name (`pre_enriched`) rather than the environment.

**The residual gap 1.5.2's audit expected to find is not there either.** It
predicted that every six-component test reaches `"ok"` through
`Pipeline.sample()`'s shortcut and that the adapter's own live path —
lookup → `_enrich_via_api` → `"ok"` — is exercised by no test. Instrumented:
**six tests** drive a real `NMTCMapper` through `_enrich_via_api` and score six
components off the result, in `test_qlici_not_supplied` (four),
`test_no_fabricated_output` and `test_truncated_lists`.

> **30 insertions, 8 deletions** in `tests/rendered_baseline/`, measured
> `fde3eca`..`81c03d5`, in `markdown.txt` only. *(18/8 through the T1 withdrawal;
> the 1.5.2 audit round's F1 adds the other 14 — the deduction table's two
> block headings, its per-row Fund axis, its two subtotals, and the closing
> paragraph that says the blocks are not the same currency.)*

`tests/cli_baseline/analyze.txt` moves 316/42 across all five analyzer states.
`FLOOR` 610 → **650**, re-derived the long way twice — once for T1–T4 and
again for the audit round, each time with the sdist built, unpacked, `nmtcapp/`
moved aside, and the optional renderers installed before counting:
**1,350 collected** under `-m "not wheel"`, **43 skipped**, **1,307 executed**,
half 653, rounded down 650. `MAX_SDIST_SKIPS` stays 45 — headroom two, for the
third release running.

> **THE SKIP COUNT MEASURES THE ENVIRONMENT AS MUCH AS THE TARBALL, and the
> audit is what established that.** It re-ran this derivation and got **29**,
> could not reconcile it, and correctly declined to certify the 43. Both
> numbers are right about their own venv: `matplotlib`, `reportlab`,
> `python-docx`, `openpyxl` and `pypdf` each guard a module with
> `pytest.importorskip`, so a venv without them skips a different set. This
> re-derivation installs all five first, which is what `release.yml`'s own job
> does — and against that environment the 43 reproduces exactly.

### Incidental, and both were already false before this round

- **`docs/workflow/output-formats.md` claimed the Word executive summary
  contains "Top strengths and key areas for improvement".** The Word builder
  has never rendered either; only markdown did. A documentation claim about a
  rendered surface that never rendered it.
- **`tests/test_truncated_lists._RULED_EXCEPTIONS` is now empty**, and that is
  a result rather than an oversight. Its one ruling was markdown's
  `recommendations[:3]` under a heading stating no count — a real silent
  truncation the 1.3.1 read recorded, whose fix "belonged in a minor release".
  T1 removed the call site instead, so there is nothing left to truncate.

### Out of scope — recorded, not attempted

- **The 2.0.0 deletion** of `overall_score`, `grade`, `GRADE_THRESHOLDS` and
  the six sub-scores. 9 live sites for `GRADE_THRESHOLDS`, 18 for `.grade`.
- **`WINNER_IMPACT_BENCHMARKS`' own values.** Now derived from one place and
  disclosed on the page; whether a p25 of 6.0 jobs/$1MM QEI is *anything* is a
  methodology question with no source behind it.
- **The readiness-to-file checklist methodology**, and Table A5's arithmetic
  gate — a federal, verifiable requirement nothing in this package checks.
- **Per-QLICI evidence.** `qlici_amount` is a required CSV field, renders in
  `pipeline_table.py`, and never aggregates.
- `MAX_SDIST_SKIPS`' derivation · `test_wheel_completeness` · the 3.14
  annotation-text assertion · the 24th gate instance.

---

## [1.5.1] — 2026-08-21

**PATCH, and the ruling is deliberate.** No public name is added, removed or
renamed; no score moves on any input. `_identify_strengths` grows a second
parameter, but it is private and defaulted. What changes is what four rendered
surfaces SAY — which is the whole point of the round, not a side effect of it.

**Scope: placement, docs and recommendations. Not the score.** The readiness
score is not the Q25 defect; Q25 computed a figure with no referent, and this
one's referent is the tool itself. The organizing principle this round adopts
is that **a band that classifies needs disclosure; a band that instructs needs
a basis** — so the grade bands are disclosed and left alone, and the two
strings that *instructed* are withdrawn.

### The tool advised the qualifying CDE toward disqualification (T1)

`readiness_score._build_recommendations` emitted "Expand geographic footprint —
currently N states. Target ≥5 states". **Measured on 1.5.0, executed against
the live scorers**, not reasoned: a two-state pipeline at 100% deep/severe
distress scores Community Outcomes 44/50, aggregate 94 — **Highly Qualified** —
and its geographic sub-score of 33.3 fired this recommendation. Following it to
five states dilutes distress; at 55% deep the aggregate falls to 89 and the tier
flips to **Not Qualified**, while the readiness headline moves **83.0 [B] to
82.0 [B]**. The grade does not change across the CDFI Fund's own gate.

The Review Process scores no state count. This was the only recommendation in
either engine pointing at a metric the Fund does not score, in a direction that
costs points on metrics it does.

- **Withdrawn, not dropped.** The slot now says the guidance is withdrawn
  pending methodology review and why. An absent recommendation and a withdrawn
  one read differently to a CDE who ran the tool last week.
- **The weakness string went with it.** `_identify_weaknesses` rendered
  "Geographic footprint too narrow — add more states" — the same instruction, on
  the surface a CDE reads first. **This was not on the round's list and was
  found by walking every string the engine can emit.** Withdrawing only the
  recommendation would have withdrawn the paragraph and kept the advice.
- **`intelligence.RecommendationEngine` is untouched and emits no geographic
  advice at all.** Every item it emits cites the Review Process section behind
  it. A CDE is not left without guidance.

### Grade bands claimed a winner population (T2)

`docs/workflow/pipeline-analysis.md` interpreted grades as "Below typical winner
patterns" (C) and **"Application not viable in current form"** (F). That is a
winner-population claim about a score never compared to a winner population, and
it is the same error already deleted from `_assess_vs_winners`, `sector_analysis`
and `_benchmark_label` — surviving in the docs after three code deletions. "Not
viable" is the sharper half: a CDE reading it about their own pipeline may not
file at all.

- Table rewritten to say what the grade is: this tool's composite over six
  components it chose, no Fund referent, and not a reason to withhold a filing.
- **Swept, and the sweep found a second site.** `docs/about/why.md` asserted
  that "a pipeline with only 4 states will be penalized relative to competitors
  with 8–10" — the prose twin of the recommendation withdrawn above, in the
  project's own rationale page. Removed with the two unsourced claims beside it.
- `geographic_concentration_label`'s documented vocabulary was wrong in the same
  file ("low"/"medium"/"high"; the code returns
  `highly_concentrated`/`moderate`/`diverse`).

### The disclosure was 25 pages from the claim, and the gate could not see it (T3)

Measured on 1.5.0: **PDF 24,739 characters** between the readiness claim and its
disclosure (98% of the document), **Word 16,657** (60%), **Markdown 25,179**
(88%) — a fourth surface that was not on the list — and **Excel 48**. Excel was
the only surface that put the disclosure where the claim was.

- Word, PDF and Markdown now carry `readiness_weights_note()` directly under the
  score, matching Excel. The methodology copies stay where they are.
- The cover/details tables print the grade *earlier* than the callout, so the
  new `_methodology.readiness_inline_qualifier()` rides inside the value string
  on all three. A separate paragraph can be stripped in editing; this cannot.
- **`test_house_pins_carry_their_disclaimer` was proximity-blind** — it flattened
  each document into one haystack, so page 26 satisfied a pin for page 1. A
  presence check standing in for a proximity property, and the first gate of its
  shape in this suite.
- **`test_readiness_disclosure_is_adjacent_to_the_claim` replaces the property**,
  and **`test_proximity_gate_fails_when_the_disclosure_is_far_away` proves it
  red**. Driven against the untouched 1.5.0 tree the new gate reports
  `word @415: 1,980 characters`, `pdf @176: 3,053`, `pdf @851: 2,378`. A gate
  demonstrated only green is not known to work.

### Every grade rendered as a green up arrow (T4)

`st.metric(delta=grade)`. **Verified by executing Streamlit 1.61.1's own
`_determine_delta_color_and_direction`**: a delta is negative only when
`str(delta)` starts with `-` and zero only when it is exactly `"0"`; everything
else falls through to UP/GREEN. So **A, B, C, D and F all rendered green with an
upward arrow** — the most prominent element on the page inverted its meaning for
every CDE it mattered to.

- **CORRECTION, made in the same release (audit F1). The `delta_color="off"`
  fix was PARTIAL, and the sentence claiming it was complete was FALSE.** This
  entry read *"Fixed with `delta_color="off"` (GRAY/NONE)"*, and
  `1_Pipeline_Analyzer.py` said the same in a comment. Executed against the
  pinned Streamlit, `"off"` yields **GRAY / UP** for every grade A–F: Streamlit
  computes the arrow's DIRECTION from the delta's sign *before* it consults
  `delta_color`, which only ever selects a colour. **No value of `delta_color`
  removes the arrow.** The F kept pointing up; it was merely grey. The false
  claim is the worse half — a fix recorded as complete is a fix nobody reopens.
- **The real fix: the delta slot is no longer used for classifications.**
  `st.metric`'s `delta` means "this value moved, in this direction", and a
  grade is not a movement. `utils.metric_classification()` renders the metric
  with no delta and the classification beneath it as its own element, where it
  carries no direction at all.
- **Seven sites, not two.** Every delta string in the app was executed through
  Streamlit's own colour/direction function. Beyond the grade and the About
  page's three section labels, four more rendered a classification as an arrow:
  the Deep/Severe `"Meets/Below this tool's own ≥X% band"` verdict, the
  optimizer's `"of 20"` denominator (green, upward, on every run), and the
  scorer's two `"✓ meets min"` / `"✗ below min"` gating verdicts — so an
  application **below** the published Highly Qualified minimum was shown a red
  cross pointing upward, on the page whose subject is that gate.
- **And one inverted colour.** `3_Pipeline_Optimizer` selected
  `delta_color="normal" if delta >= 0 else "inverse"` for a genuinely signed
  delta. `"normal"` renders up green and `"inverse"` renders down green, so
  choosing the mode *by the sign* painted the delta green in both branches: an
  optimizer run that **lowered** the score reported the drop in green. Now
  `"normal"` unconditionally.

### Geographic diversity asserted what the block above it denied (T5)

`_geo_score`'s first term is `min(100, states / MIN_GEOGRAPHIC_DIVERSITY * 50)`,
which reaches 100 at six states, so the HHI term is inert above five. A six-state
pipeline at **HHI 9,519** — printed `highly_concentrated` by
`geographic_analysis._concentration_label` one block above — scored **100.0** and
emitted the strength *"Good geographic diversity across multiple states."*

**Ruled NARROW: the contradiction is fixed, the curve is not re-based.** The
strength can no longer be emitted while the concentration label reads
`highly_concentrated`. **No score changes.** Re-basing the curve is calibration
against `MIN_GEOGRAPHIC_DIVERSITY`, which this package already records as HOUSE
and underived; replacing one unsourced shape with another is methodology, and it
would move every existing user's score on a patch. Under the round's own
principle the sub-score classifies (disclosure) while the strength string asserts
(basis) — so the principle decides it.

**The contradiction window is wider than the round believed:** it opens at **five**
states, not six. The strength gate is ≥70 and the state term alone reaches 83.3
at five.

---

## The audit round — closing 1.5.1

**A hostile audit of `0f3c07d` returned SHIP-AFTER-FIX. Two blockers and four
findings, none of them a regression from the round.** Every figure below was
re-derived by executing, not carried over from the audit's report. Where
execution disagreed with the brief, the brief is corrected in place and the
disagreement is stated.

### B1 — the version was never bumped, and no gate could see it

`pyproject.toml`, `CITATION.cff` and `streamlit_app/requirements.txt` all still
said **1.5.0** while the CHANGELOG declared `[1.5.1]`. Every prior release
bumped the version in the fix commit. This one did not, and a `v1.5.1` tag would
have published artifacts whose metadata said 1.5.0.

**Three version gates existed and all three were green on the defect**, verified
by reproducing `4bd26ab` exactly and running them:

| Gate | Compares | Green on the defect |
|---|---|---|
| `test_version_is_checked_against_a_second_source` | `__version__` ↔ `pyproject` | yes |
| `test_streamlit_deployment_pin` gate 1 | `requirements` ↔ `pyproject` | yes |
| `test_version_metadata_resolves` | metadata is readable | yes |

**Eleven assertions, all passing, none of which had ever been shown the document
that declares the release.** They are three mirrors in a circle: each compares
the version to another *copy* of the version, so they agreed with each other at
the stale value. **Internal consistency mistaken for correctness — the
twenty-third instance**, and the same shape as the tautology `test_version.py`'s
docstring was written about, one abstraction up.

- All three bumped to **1.5.1**; `CITATION.cff`'s `date-released` to 2026-08-21.
- **`test_the_changelog_newest_release_is_the_version_being_built`** compares the
  CHANGELOG's newest release heading to `pyproject.toml`. The CHANGELOG is a
  genuine second source because it is edited by the act of *deciding* the
  release, not by the act of cutting it. **Proved red** by reverting the bump:
  it reports `CHANGELOG.md's newest release heading is [1.5.1] but
  pyproject.toml builds 1.5.0` while all eleven legacy assertions stay green.
- **`CITATION.cff` was gated by nothing at all** before this round — no test in
  the suite had ever opened it — and it is the file Zenodo mints DOI metadata
  from. Now gated, and proved red the same way.
- `test_the_changelog_has_exactly_one_entry_for_the_version_being_built` asserts
  one `[1.5.1]` heading and zero open `[Unreleased]` sections. This project has
  shipped two open headings twice.

**Accepted consequence, not a finding:** pinning `requirements.txt` to an
unpublished version takes the public app down from merge until publish. That is
the equality pin's known cost, ruled in 1.5.0 S6 and not weakened here.

### B2 — a third and fourth site, live on gh-pages, stronger than what was withdrawn

`docs/workflow/recommendations.md` was **published** telling readers *"The goal
is to reach at least the winner p25 of 4 states, ideally 7+ states"*, that only
1 state is `critical` and **"Blocks competitive consideration"**, and that
critical items *"represent gaps that historically correlate with non-funding"*.

**Two defects at once, and the second is the worse one.**

It is a winner-population claim of exactly the class T2 removed — in a package
whose registry rules every `WINNER_*` key HOUSE and unsourced. *"Blocks
competitive consideration"* is the same wrong-conclusion shape as *"not viable
in current form"*.

**And it is false about the code.** `RecommendationEngine` was executed at 1, 2,
3, 4 and 5 states: **zero geographic advice at any state count.** The page
documented behaviour the engine does not have — **while being the load-bearing
defence for T1's suppression.** T1 withdrew the readiness engine's geographic
advice on the stated ground that the second engine emits none; the published
docs for that second engine said, in stronger terms than the withdrawn string,
that it does.

**Executing the engine found the page is wrong about more than geography:**

- It documents **five categories** (`distress`, `geographic`, `impact`,
  `sector`, `pipeline`). The engine emits **three** — `business_strategy`,
  `community_outcomes`, `priority_points` — and none of the five. A reader
  filtering `rec.category == "geographic"` got an empty list and no error.
- Its three-step process description is wrong at steps 1 and 2. The
  `benchmark_comparison` argument `recommend()` accepts is **never read**; no
  percentile is computed anywhere in the engine.
- Its sample output block is **fabricated** — a `[HIGH] distress` category the
  engine cannot emit, a "winner median of 82%" it does not hold, and an estimate
  in a unit no field of `Recommendation` carries. Replaced with real output.
- The `overall_assessment` example named a tier the engine has not had since
  1.2.0.

### The third docs sweep — four more sites, and one of them is not in the docs

**Two sweeps had each missed sites the next one found, so this one is written as
an assertion rather than a reading.** It found four more:

- **`docs/workflow/optimization.md`** — `min_states=5` in the worked example,
  commented *"above winner p25 of 4 states"*, beside *"winner median is 13"* and
  *"above the winner p25 floor"*. **The fifth site of the withdrawn advice, as
  executable example code a reader copies.**
- **`docs/quickstart.md`** — described the engine as benchmarking "against
  historical winners" and recommending "lifting project count to winner median".
- **`docs/workflow/visualizations.md`** — `plot_readiness_radar` documented with
  **five axes**, a **"Winner Benchmark"** dashed line at **75**, and tier names
  from 1.2.0. The chart has **three** axes, and its dashed line is labelled `HQ
  Min Threshold` at **80/80/70** — the published Highly Qualified section
  minimums scaled to 0–100. **The page relabelled one of the few figures in this
  tool with a genuine federal referent as a winner benchmark**, trading a sourced
  threshold for an unsourced one in the wrong direction.
- **`nmtcapp/visualization/maps.py` — not a docs site at all.**
  `plot_sector_distribution` drew *"Winners typically have ≥50% in high-priority
  sectors"* onto the PNG, with no disclosure on the image. **Removed from the
  chart, not merely from the page describing it.** Third site of the class on
  this module's own charts: `plot_winner_alignment`'s nine bands were relabelled
  `House P25 / House P50 (this tool's) / House P75` in an earlier round, and this
  annotation sat 200 lines above that function and was missed; the 1.5.1 sweep
  then read the page's description of it and corrected the **page** without
  opening the module.

**And two more the gate found once it existed**, both in files an earlier sweep
had already edited: `docs/about/why.md` still asserted *"your distress
concentration is 72%, which is at the winner p25. Raising it to 82% (winner
median) is estimated to add 8–15 alignment score points"* — nine lines below the
blockquote where T2 removed three claims of the same class — and
`docs/reference/data-sources.md` said the aggregates are used *"to infer winner
distributions"*, which is the inference its own source list says cannot be made.

### F1 — T4's fix was partial, and the package asserted it was complete

`delta_color="off"` does **not** yield GRAY/NONE. Executed against the pinned
Streamlit (1.61.1), for every grade A–F:

```
_determine_delta_color_and_direction("off", "Grade F")  ->  GRAY / UP
```

Reading the function shows why it is structural: **direction is computed from
the delta's sign before the colour mode is consulted**, and `delta_color` only
ever selects a colour. **No value of `delta_color` removes the arrow.** The F
kept pointing up; it was merely grey.

`1_Pipeline_Analyzer.py:307` and this CHANGELOG both said otherwise. **The false
claim is the worse half** — a fix recorded as complete is a fix nobody reopens.
Both statements are corrected in place.

**The fix is to stop using the delta slot for classifications.**
`utils.metric_classification()` renders the metric with no delta and the
classification beneath it, where it carries no direction at all.

**Seven sites, not two.** Every delta string in the app was driven through
Streamlit's own function:

| Site | delta | Rendered |
|---|---|---|
| `1_Pipeline_Analyzer:302` | `Grade F` | GRAY ↑ |
| `1_Pipeline_Analyzer:413` | `Below this tool's own ≥X% band` | RED ↑ |
| `2_Win_Alignment_Scorer:159` | `✗ below min` | RED ↑ |
| `2_Win_Alignment_Scorer:165` | `✗ below min` | RED ↑ |
| `3_Pipeline_Optimizer:174` | `of 20` | GREEN ↑ |
| `4_About_and_Methodology:81/83/85` | `Section 1` … | GRAY ↑ |

An application **below** the published Highly Qualified section minimum was
shown a red cross **pointing upward**, on the page whose whole subject is that
gate. A denominator was rendered as favourable movement on every run.

**And one inverted colour, same sweep.** `3_Pipeline_Optimizer` selected
`delta_color="normal" if delta >= 0 else "inverse"` for a genuinely signed
delta. `"normal"` renders up green and `"inverse"` renders down green — so
choosing the mode *by the sign* painted it green in both branches: **an
optimizer run that lowered the score reported the drop in green.**

### F2 — four of five fixes were ungated, and the root cause is one line

**The audit re-added the withdrawn instruction, restored "Application not viable
in current form" and dropped the T5 guard — each passed all 1,244 tests.**

**Root cause:** both readiness fixtures score geographic diversity above the
gates. `Pipeline.sample(n=20)` is 19 states at HHI 592; `Pipeline.sample(n=5)`
is 5 states at HHI 2,109. Both score **100.0**, so `_build_recommendations`'s
`< 60` branch and `_identify_weaknesses`'s `< 50` branch **were never entered by
any test in the suite**. The withdrawal notice was rendered by nothing at all.

**A round about disclosure shipped disclosures that nothing asserted.**

`tests/test_readiness_geographic_surfaces.py` (21 tests) builds deliberately
concentrated pipelines at 1, 2, 3, 4 and 6 states, asserts the sub-score bands
so it cannot go vacuous, and gates all five fixes. **Every one proved red by
reversion:**

| Fix reverted | Result |
|---|---|
| withdrawal notice deleted | **5 failed** |
| `"Expand geographic footprint… Target ≥5 states"` restored | **9 failed** |
| T5 concentration guard dropped | **1 failed** |
| F4's strength basis language removed | **2 failed** |
| B2's page advice restored | **1 failed** |
| a winner claim restored to `pipeline-analysis.md` | **1 failed** |
| the grade returned to `delta_color="off"` | **1 failed** |

**The docs gate was itself defective on its first draft, and reversion is what
found it.** Splitting pages on blank lines put every bullet of a list into one
block, so a sibling bullet's `HOUSE` marker excused an unrelated bullet's winner
claim — **F3's defect one level up, in the gate written to close F3's class.**
Each list item is now its own unit.

### F3 — the proximity gate could not fail on markdown

**Reverting only the markdown fix leaves a real gap of 25,218 characters and the
gate stays green.** The Key Strengths heading two lines below the claim reads
*"(this tool's own assessment against its own thresholds…)"*, contains the
generic phrase `this tool's own`, and is measured at **69 characters**. A
disclosure about the **strengths list** was accepted as the disclosure for the
**readiness score**.

**The wrong-disclosure attack needed no synthetic document. It was live on the
shipped tree.**

A gate that matches on distance alone is a presence check with extra steps —
which is the defect it replaced, one abstraction up. The property is now that a
readiness claim must be near **the disclosure that explains it**: anchors are
derived at import time from the three functions whose subject is the readiness
score, so rewording a disclosure moves the gate with it.
`test_the_readiness_anchors_cannot_be_satisfied_by_a_generic_disclaimer` asserts
no generic phrase can satisfy them, and the Key Strengths string specifically
cannot.

**The stronger matcher immediately found a live defect the old one had
certified.** Excel's Summary Dashboard banner prints the readiness grade with
**no readiness disclosure**: its nearest one is **633 characters away and on a
different sheet**. T3 added `readiness_inline_qualifier()` to the Word, PDF and
Markdown cover tables and left the workbook out, on the reasoning that *"Excel
was the only surface that put the disclosure where the claim was"* — a 48-
character measurement taken against the loose matcher, to a disclosure about
something else. **The surface held up as the model for the other three was the
one with an undisclosed grade on its front page.** Fixed; its row height is now
derived rather than the hardcoded `16` that would have clipped it.

**Ruling on the 1,200-character limit: it was a house constant that had not been
declared one, and it is replaced by a derived value.** "Roughly a rendered
paragraph or two" is a chosen round number governing a gate. The limit is now
`len(readiness_weights_note())` — **363** — on the principle that a claim and
its disclosure are in the same passage when *less text separates them than the
disclosure itself contains*. Past that, the reader has crossed more unrelated
material than explanation, which is the thing being measured. It needs no
headroom argument because it is not a budget, and it moves automatically if the
disclosure is reworded. Worst distance actually rendered across all four
surfaces: **214 characters** (PDF), reported in the gate's own failure message
so a regression toward the limit is visible rather than silent.

### F4 — the round withdrew the stick and kept the carrot

The weakness read *"this tool's own house curve — not a CDFI Fund threshold"*.
The strength read *"Good geographic diversity across multiple states"* —
**unqualified, in the tool's own voice, asserting a quality.** One direction
caveated and the other not, which points toward overstatement; and **uncaveated
praise is the more dangerous half, because a CDE has no reason to go looking
behind good news.** Both halves now carry the same basis.

**And the closing premise is confirmed — with the state count corrected.** The
brief said a 3-state pipeline is docked 5.0 points while told nothing. Executed:
a **3**-state pipeline scores 50.0, which is below the `< 60` trigger, so it
*does* get the withdrawal notice. **The silent case is FOUR states**: it scores
66.7, clears both the `< 60` notice and the `< 50` weakness, and is docked
**4.99 points** of the 100-point headline it is shown — with no mention of
geography in strengths, weaknesses or recommendations anywhere.

**The rendered baseline fixture is one of these pipelines.** Four states, 89.4,
docked 1.6 points, silent about it for the whole of 1.5.1.

**A tool may decline to advise. It may not deduct silently.** The trigger is now
any deduction at all — `< 100`, the only honest condition — and the notice
states the size of the deduction, derives the weight from
`READINESS_SCORING_WEIGHTS` rather than typing it beside the comparison, and
says the deduction is not evidence the footprint is a problem.

### Version ruling

**Still a PATCH, and the test is the same one 1.5.1 already applied.** No public
name is added, removed or renamed. `metric_classification` is new but lives in
`streamlit_app/utils.py`, which is not part of the distributed package. **No
score moves on any input**: `_geo_score`, the weights and every sub-scorer are
untouched, and the rendered baseline confirms it — three changed lines, all
disclosure text, no figure moved.

**One emitted-output change is beyond disclosure text and is ruled explicitly.**
The geographic notice now fires on pipelines scoring 60–99 that previously
received nothing, so some pipelines gain a recommendation string. That is a
change in *what is said*, not in *what is computed*, and the recommendation list
is capped at five with the geographic item third — so nothing is displaced. It
is the same class as the round's own T1, which changed what a slot says and was
ruled PATCH on that basis.

### Recorded, not fixed

- **A `KNOWN` registry row can name a non-existent constant with all 23 registry
  tests green.** Found by the audit, **not a regression from this round**.
  **Twenty-fourth instance** of the class. The registry adjudicates that every
  constant *read* is *named*; it never asks whether a name it holds *exists*.
- **`docs/about/limitations.md` and `quickstart.md` describing the alignment
  score as "alignment with historical winner patterns" — RULED NOT THE SAME
  DEFECT**, and the ruling is stated because the sweep was asked to make it. The
  alignment score genuinely *is* computed against the `WINNER_*` constants, so
  the description is true of the code; its defect is that those constants are
  unsourced, which `limitations.md` already discloses at length in its own
  "Data provenance" section. B2's defect is a claim about a winner population
  attached to a score never compared to one, **and false about the code**.
  Different defects, and the second is the one this round closes.
- The methodology round is unchanged in scope: the composite's shape, the 91
  inline literals in `readiness_score.py`, deriving `0.75` and `3`, and
  re-basing `_geo_score`.

### Should the geographic sub-score contribute at all?

**The prompt asked whether suppression plus disclosure is a stable resting
place. On the evidence of this round it is not, and the honest answer is that
`_geo_score` should not contribute to the composite until it is re-based.**

The case: the sub-score carries **15%** of the headline; its curve
(`states / MIN_GEOGRAPHIC_DIVERSITY * 50` plus an HHI term) is HOUSE and
underived at every term; the CDFI Fund scores no state count; and the round has
now had to add a paragraph of disclosure to every docked pipeline explaining
that a deduction it just applied means nothing. **A term that must be explained
away on every render is not carrying information.**

**It is not removed here, and the cost of removing it is stated rather than
deferred silently.** Dropping the component renormalises the remaining five
weights and **moves every existing user's score** — a two-state pipeline at
100% deep/severe distress goes from a headline docked ~10 points to one docked
none. That is a scoring change, it is not a patch, and it would land without the
re-basing analysis that would say what *should* replace the term. **The ruling
is that this is the first item of the methodology round, ahead of the composite's
shape** — and that if that round does not happen, this disclosure paragraph is
what a CDE is left with, which is worse than either fixing or removing the term.

---

### Also

- **`tests/pinned_constants.txt` contained a false statement, at five sites.**
  The `GRADE_THRESHOLDS` waivers asserted "the 85/70/55/40 cut points do not
  appear in any artifact." They render in the published docs, and `70` is drawn
  on a Streamlit chart labelled **"Competitive (70)"** beside a `_score_color`
  ladder that re-types 50/70/85 — hand-typed twins on surfaces a CDE reads, with
  no gate over either. Corrected to the narrower statement that is true.
- **The About & Methodology page never mentioned the readiness score** — 402
  lines, six Known Limitations, zero hits. Its most prominent output was absent
  from its own disclosure page. Added as Known Limitation 7, including that the
  readiness grade and the alignment score can move in opposite directions and
  which of the two has a published referent.
- **The Part I maxima discrepancy is disclosed** (Known Limitation 8) — the
  Allocation Application's 25 against the Review Process's 50 per section, with
  this tool scoring against 50. **The two-reviewer reconciliation is recorded as
  UNVERIFIED and left open**: the primary source was not opened in this release,
  and this package does not assert an authority's content it has not read. No
  scoring changes.

---

## [1.5.0] — 2026-08-20

**MINOR, NOT PATCH — and the version is the first ruling of the round.** It was
planned as 1.4.1. It is not a patch: S3 deletes `MetricBenchmark.percentile_vs_winners`
from a public dataclass and from its `to_dict()`, and deletes six public keys
from `nmtcapp.data.historical_awards`. That is removed public API, and it would
be breaking even if S2 changed nothing. S2 also turns a silent wrong answer into
a raised exception — though only for installs that already VIOLATE the declared
`nmtc-mapper>=0.5.0` floor, so a conforming install sees no behavioural change
at all. **The per-QLICI evidence capability therefore renumbers to 1.6.0.**

**This is a class-closing release, not a bug-fix release.** Every round in this
engagement has closed a site and left the class: 1.4.0 deleted one unsourced
winner benchmark and left eight, two of them three lines above the deletion in
the same block. For each item below the deliverable is the fix PLUS the thing
that makes the class unable to recur silently. Six new test modules, 39 tests net; five gates are
proved red before green in the round's report.

**The thesis held, and a tenth instance proved it.** The docs-key gate (S5) was
written for a class this project had been bitten by once. It went red on the
UNTOUCHED tree — `distress_analysis["vs_historical_winners"]`, documented at
`docs/workflow/pipeline-analysis.md:217`, deleted from the code in **1.2.0**,
and documented for four releases while a test in the same suite asserted the key
must never return. It also found a site nobody had looked at: `examples/01_quickstart.ipynb`
executes that key AND `distress['pct_severe']`, so the first notebook a new user
runs raises `KeyError` twice.

---

## Closing round (still 1.5.0 — unreleased, untagged, not on PyPI)

Four bounded items. **PyPI's latest is 1.4.0 and there is no `v1.5.0` tag**, so
every item below is a correction *inside* an unreleased entry, not a new
release. **Repository state was re-verified before any edit and the brief was
wrong about it**: the brief said PR #14 was open against `main` at `a43e922`;
it had already merged as `de2a30f` at 2026-08-21T12:53:25Z. `a43e922` was a
stale local ref. Nothing else in the brief's state was wrong — branch head,
absent tag and green CI all held.

### T1 — the release's own thesis was still open

The fix round found the three enshrining tests and **recorded them under
*refuted hypotheses* instead of deleting them**, closing F1 by annotating their
docstrings to concede that passing proves nothing. A docstring conceding that
an assertion cannot fail leaves the assertion in the tree, still red for
anyone substituting a measured figure. `test_sector_shares_sum_to_one`,
`test_award_size_tiers_pct_sum_to_one` and `test_healthcare_is_largest_sector`
are **deleted**, on the ruling `test_the_urban_complement_stays_deleted`
already records one class up.

**BOTH READINGS WERE CHECKED AND NEITHER MAKES IT A GATE.** If the partition is
a *declared construction* — which the registry rows say it is — a sum-to-one
assertion over its constants is a tautology that tests nothing. If it were ever
*measured*, the same assertion forbids the measurement: eight shares on a 0.01
grid and five on a 0.05 grid do not land on 1.000 by observation.

**THE THIRD READING WAS LOOKED FOR BY TRACING CONSUMERS, NOT BY REASONING.**
Had any code normalised over the shares, divided by their total or taken a
weighted mean, the sum would be a real invariant. None does: `pattern_analysis`
reads the eight keys individually into a passthrough dict; `objectives` reads
only `mean_sectors_represented` and `max_single_sector_pct`, neither a member
of the partition; every `sum()` in both modules is over pipeline projects; and
`get_award_size_percentiles` is `return dict(AWARD_SIZE_TIERS)`, a passthrough
that computes nothing. `AWARD_SIZE_TIERS` has **no consumer under `nmtcapp/`
at all**. What replaces them asserts the property a consumer does depend on —
that each key exists and holds a fraction in [0, 1] — which cannot be satisfied
by construction alone and cannot forbid a measurement.

The F1 entry above is corrected in place: it recorded annotation as the remedy,
and that is now marked insufficient. **Nothing in the tree ever claimed the
enshrining class was closed** — swept across CHANGELOG, `docs/`, `nmtcapp/` and
`tests/`; F1 explicitly refuted that claim rather than repeating it. The two
surviving "the class is closed" sentences belong to F3 (orphaned functions) and
F4 (version labels), different classes, both legitimately closed.

### T2 — the trap guarding the filed document

`tests/test_no_embedded_charts.py` opened its fixture with
`pytest.importorskip("matplotlib")`. **Measured, not reasoned**, with the
import blocked: **2 passed, 1 skipped, exit 0** — and the half that skipped was
`test_the_word_document_carries_no_chart_image`, the behavioural half, the one
keeping nine unsourced house-band constants out of a document a CDE files with
the CDFI Fund. S4's mitigation rests entirely on it.

It was masked only because `dev` happens to declare matplotlib and **nothing
asserted that it does**. `test_the_output_extra_covers_every_skippable_renderer`
checks the `output` extra, which does not carry matplotlib and never did — one
edit to `dev` and the gate goes silently green forever.

The import is now **unconditional**, and `test_the_dev_extra_declares_matplotlib`
asserts the declaration that keeps it honest. Same measurement after: **3
passed, 1 error, exit 1**. The new gate was proved red by deleting matplotlib
from the `dev` extra. **No leg can redden and no skip count moves**: `ci.yml`
installs `".[dev]"` and `release.yml` installs `"${WHEEL}[dev]"` and
`"${SDIST}[dev]"`, verified in the workflows — which is precisely why the trap
was invisible.

**The brief's precedent for this was wrong.** It called this "the same shape as
the `markdown` fix that closed T0", describing that as declaring the dependency
*and* adding a gate. `ea415a1` touched `pyproject.toml` and one docstring: it
added the dependency and **no gate at all**, and there was no `importorskip` to
remove. The prescription is right; the precedent is half of it.

### T3 — a gate half that was silently off

**20 of the 72 `python` fences under `docs/` fail to parse, and all 20 are in
`docs/reference/api.md`** — a signature reference (`Application(cde: CDEProfile,
...)`), which is not valid Python and never will be. Detector A, the
alias-mapped AST scan, is **structurally inert for that entire file on every
interpreter**; it is not the environment class. Detector B still sweeps the raw
text, so the gate is **degraded, not blind**.

The module docstring already said so in prose. Prose drifts, and a silently
halved gate reads as a whole one. `test_detector_A_is_inert_on_exactly_the_files
_this_gate_says_it_is` now pins both the per-file unparseable counts and the
72-fence denominator that makes them interpretable, and fails if either moves.
Proved red by adding one unparseable fence to `methodology.md`.

*(The brief said 75 fences "in the repo". In this gate's own scope —
`_doc_files()`, `docs/**.md` — it is 72; repo-wide including `README.md` it is
74. The 20/api.md finding is exact either way.)*

### T4 — the five numbers, re-derived from the Award Book

The CY 2024-2025 Award Book was **downloaded again in this session** (HTTP 200,
8,052,050 bytes, 8 pp.) and all five figures re-derived independently. **Every
one is exact.** Page 4 states *"142 CDEs out of 216 applicants were awarded
allocations by the CDFI Fund. 66%"* and *"A total of $10 billion was awarded out
of $19.2 billion requested. 52%"*. Extracting the allocatee table (pp. 5–8)
gives **142 amounts summing to exactly $10,000,000,000**, mean **$70,422,535**
(70,422,535.21) and median **$75,000,000** — matching `avg_award` and
`median_award` as rendered. `acceptance_rate` 0.657 = 142/216 = 0.65741.

- **216** — numerator n/a; the applicant count for the single CY 2024-2025
  competition, stated on p.4.
- **142** — allocatee count, stated on p.4 and independently equal to the
  number of rows in the allocatee table.
- **$10,000,000,000** — stated on p.4 *and* the exact sum of the 142 table
  amounts, so the extraction checks itself rather than being assumed.
- **0.657** — 142 allocatees ÷ 216 applicants, one round. (The Book prints
  "66%"; 65.74% is the unrounded quotient.)
- **0.415** — **does NOT share a denominator with 0.657.** It is
  `(0.293 + 0.357 + 0.351 + 0.657) / 4`: four per-round rates over a
  denominator of four ROUNDS, not a pooled ratio of CDEs. Pooled over the same
  window it is 449/1,142 = **0.393**.

**THE REPLACEMENT RUNS TOWARD OVERSTATEMENT, AND THE BRIEF WAS RIGHT TO ASK.**
Two independent inflations: the unweighted mean over unequal denominators
over-weights CY 2024-2025, which has the smallest applicant pool (216 vs
CY2021's 341) and the highest rate (+2.2 pts vs pooled); and the round is a
**double round** awarding two years of authority in one competition, so its
65.7% is not a single-round rate at all. The four single rounds CY2020–CY2023
give mean-of-rates **0.347** and pooled **0.341** — so including the double
round moves the figure **0.347 → 0.415**. A CDE reading 41% as its odds in the
next round, which the trend note states is a **$5 billion single round**, is
reading roughly seven points high.

`APPLICATION_VOLUME_TRENDS["trend_note"]` already warns that the round *"does
not compare like-for-like with the single rounds beside it"* — and
`get_overall_acceptance_rate` averages it in regardless. **The value is
unchanged on purpose**: re-basing means choosing between pooling, weighting and
exclusion, which is calibration on a number informing a federal filing, and
methodology-first by the standing rule. What is closed is that the construction
can no longer be mistaken for a pooled rate or a single-round expectation:
the function's docstring states all three quantities, and
`test_the_overall_rate_is_a_mean_of_ratios_not_a_pooled_ratio` asserts the
identity rather than leaving it as prose. **The calibration question is the
round's one open recommendation.**

### Re-derivation and measurement

- **The sdist was rebuilt and run**, because three deleted tests and five new
  ones move the derivation and a hand-typed count left stale is this project's
  most-recorded defect. This job's exact invocation, from a directory holding
  only what the tarball shipped: **1,242 collected / 43 skipped / 1,199
  executed**. FLOOR stays **590**.
- **`MAX_SDIST_SKIPS` stays 45 and is NOT raised**, though its headroom narrows
  from three to two: the new Detector-A gate is guarded by `docs_present` and
  skips in the tarball, which ships no `docs/`. Widening this constant to fit
  rather than re-measuring is its entire recorded history (40 → 20 → 24 → 28 →
  40 → 45), and two is real headroom. **The next gate that reads `docs/` or
  `nmtcapp/` will overtake it**, and the answer then is another sdist build.
- Published test counts move **1,241 → 1,243** in `README.md`,
  `CONTRIBUTING.md` and `streamlit_app/app.py`, caught by
  `test_a_published_test_count_is_the_one_the_tree_collects` rather than
  remembered.
- All four edited Python files compile under **3.9.25**, the declared floor.

### Answered, not fixed

- **`MAX_SDIST_SKIPS` IS two-directional** — the brief's premise is refuted.
  A3b closed it: `test_max_sdist_skips_is_bounded_from_ABOVE_as_well` bounds
  the FLOOR band the ceiling opens. Measured on this tree at **1,243
  collected**: at 45 the band is [590, 621], 31 wide; the gate fires at **64**,
  and 400 fails hard (band 201 wide against a stated maximum of 40).
  **What it constrains is the band WIDTH, not the ceiling directly** — so at 45
  the ceiling still has headroom to 63 before anything complains, a 40% rise.
  That is a real remaining limit, recorded rather than described as closed.
- **Nothing asserts the enshrining class is closed.** See T1.
- **No fourth enshrining test of the sum-to-one shape.** Re-derived by sweeping
  every exact-equality and sum assertion across `tests/`. The nearest candidate
  is `test_cy2021_most_competitive`, which pins an ordering between two rounds'
  rates — the same shape as the deleted `test_healthcare_is_largest_sector` but
  a weaker case, since both rates are internally consistent with their own
  awards/applications counts. **Left in place and reported.** Note that
  CY2020–CY2023 have never been verified against primary sources; only
  CY 2024-2025 has.

---

## Post-audit fix round (still 1.5.0 — unreleased, untagged, not on PyPI)

A hostile audit of the round above returned **SHIP-AFTER-FIX**. This section is
what that produced. **1.5.0 was never published** — PyPI's latest is 1.4.0 and
there is no `v1.5.0` tag — so these are corrections *inside* an unreleased
entry, not a new release.

**The audit's central charge was right, and its central number was wrong.**
Both were re-derived first-hand rather than relayed; `cdfifund.gov` answered
HTTP 200 from the fixing session too.

### B2 — the sentence justifying 61 HOUSE constants was false

`intelligence/benchmarks.py` said, in its module docstring and again in the
rendered `_METHODOLOGY` string, that *"The CDFI Fund publishes no
winner-pattern distribution … award announcements name the Allocatees and their
amounts, not the distribution of any pipeline characteristic across them"* —
and gave that as the reason 61 scoring constants could not be sourced.

**It was untrue on the day it was written.** On **Friday 7 August 2026**,
thirteen days before the commit, the Fund released the **NMTC Public Data
Release 2003–2023** (`cdfifund.gov/news/736`): a 24-slide summary report and a
**21,202-row** transaction-level workbook (2,451,852 bytes) carrying CDE name,
state, QLICI amount, Metro/Non-Metro, origination year, QALICB type and census
tract. Both were downloaded and re-derived here. Two independent cross-checks
confirm the extraction: the workbook's QLICI amounts sum to **$71,018,792,859**
against the Fund's published "$71 billion", and its project sheet holds
**8,439** rows against the Fund's published "8,439 QALICBs".

The claim is worse than the audit put it. Each round's **Award Book** also
reports pipeline characteristics across that round's Allocatees — the
CY 2024-2025 edition gives the service-area scope of all 142 (65 national,
39 multistate, 24 statewide, 14 local) plus their rural, Native-area and
deep-distress commitments.

**THE NUMBERS DO NOT MOVE, AND THAT IS THE RULING.** The Fund's figures are
QLICI-dollar-denominated *realized deployment*; these constants are
QEI-denominated *application-pipeline* figures. Reconciling them is inferential
work on an artifact that informs a federal filing, which by this project's
standing rule is methodology-first. What changed is the sentence: it now says
the Fund publishes Allocatee-level deployment data, that this package has not
reconciled it, and that the values are house estimates pending that work. That
is true today and — the point of phrasing it that way — a future round can
correct the numbers without first retracting a false claim about a federal
agency.

**All six of the audit's figures reproduced exactly**, and the pairing it did
not explain decodes as all-years / 2020-2023, both QLICI-dollar-weighted:

| constant | package | Fund, 2001-2023 | Fund, 2020-2023 |
|---|---|---|---|
| `rural_pct_mean` | 0.18 | 0.1994 | 0.2762 |
| `mean_states` | 7.2 | 6.28 | 4.77 |
| `p50_states` | 7.0 | 2.0 | 3.0 |
| `mean_hhi` | 620 | 6,415 | 5,495 |
| `mean_pct_deep_or_severe` | 0.81 | 0.750 (cumulative) | 0.766 (FY2023) |
| `mean_pct_native_area` | 0.08 | 0.024 (cumulative) | 0.038 (FY2023) |

The last two are not in the workbook at all — it carries no distress or
Native-area column — and come from the summary report's slides 11 and 14. The
audit's table listed `mean_hhi` in the opposite order from its neighbours,
which is why it read as anomalous.

**One band is well calibrated and that must not be lost:**
`min_deep_distress_pct`'s strong band is **0.75** and the Fund's published
cumulative severe-distress QLICI share is **75.0%** ($53.299B of $71.019B).

### B3 — "Winner mean HHI: 620" on a CDE's screen

`streamlit_app/pages/1_Pipeline_Analyzer.py` rendered two HOUSE constants
labelled, in the label itself, as measurements of winners, with no caveat
within a screen of them. `visualization/maps.plot_winner_alignment` did the
same at 300 dpi: a PNG titled *"Application vs. Historical Winner Patterns"*
with **Winner P25 / P50 (Median) / P75** bars and no provenance on the figure.

Fixed: the word "Winner" is gone from both screen labels and from the chart's
title and bar labels, and **the caveat is rendered into the figure itself** —
because 1.5.0's mitigation for these nine constants was to keep the chart out
of the generated `.docx`, which protects the filing and does nothing for the
PNG a CDE drops into a board deck, where the image travels without the module,
its docstring or the methodology appendix.

#### THE SCORING RULING: THE METRICS STAY SCORED, AND THE UNDERSTATEMENT CASE IS REFUTED

The planning chat recommended **withdrawing** `max_geographic_hhi` and
`min_geographic_states` from scoring, on the grounds that the median real
Allocatee serves 2–3 states with an HHI of 4,571–7,852 and would therefore be
graded WEAK against a bar no winner meets. That is overturned, on measurement:

1. **"An HHI of 620 … describes no real Allocatee" is false.** Nine CDEs in the
   Fund's own data clear it, including Local Initiatives Support Corporation
   (32 states, HHI 542, $1.16B), USBCDE LLC (45 states, HHI 448, $1.00B),
   Stonehenge Community Development (31 states, HHI 529) and Wells Fargo CDE
   (28 states, HHI 575). Fifty-two CDEs serve 16 or more states. (The "~16
   equally-weighted states" gloss is also wrong twice: LISC reaches 542 across
   32 unequally-weighted states.)
2. **The "median Allocatee" statistic is an artifact of the cut.** It is an
   unweighted median over 350 CDE *names*, most of them small subsidiary CDEs,
   measuring realized cumulative deployment rather than an application
   pipeline. Restricted to the 141 CDEs with 50+ transactions — about the
   number of Allocatees in a round, and 80% of all QLICI dollars — the median
   is **9 states**; among the top 50 by dollars it is **21 states**, mean HHI
   2,507. Dollar-weighted across CDEs: 13.2 states, HHI 4,272.
3. **`min_geographic_states` strong = 7 is met by 84% of the top 50 by
   dollars**, and the Award Book puts 73% of the 142 CY 2024-2025 winners on a
   national or multistate service area. It is not an unmeetable bar.
4. **The prompt's harm mechanism does not exist.** "Geographic Diversity
   carries 15% of the readiness grade" is true, but that component is computed
   by `validation/readiness_score._geo_score` from `MIN_GEOGRAPHIC_DIVERSITY`
   and a 5,000-HHI reference — it **never reads** `max_geographic_hhi` or
   `min_geographic_states`, which belong to the separate `HistoricalBenchmarks`
   output. Withdrawing them would not have moved the readiness grade at all.

**Score delta on the demo pipeline: none.** Readiness is **86.6 before and
86.6 after**; this round changed labels, provenance and prose, not arithmetic.
The one behaviour change is elsewhere and is stated under F5.

**What IS mis-calibrated, recorded for the methodology round:**
`max_geographic_hhi`'s strong band of 500 is cleared by 1% of all CDEs and 4%
of the top 50. That is a real finding, and re-basing it is exactly the
derivation this round is forbidden from doing.

### B1 — the workbook cited a closed round and carried no provenance

Confirmed by generating all four formats and diffing rendered text: markdown,
Word and PDF each carried the full disclosure; **Excel carried none of it** and
carried the citation anyway, at row 4 of the Q25 Basis Note sheet, in the
present tense.

Fixed with a **Round Provenance** sheet (the workbook now has nine), rendering
`_round_provenance.round_provenance_paragraphs()` — whose join is byte-identical
to the string the other three formats render, so the workbook cannot drift.
**The deliverable is the gate**, not the sheet:
`test_the_round_provenance_reaches_all_four_formats` is parameterised over all
four formats and proved red by removing the sheet.

### The findings

- **F1** — `WINNER_SECTOR_PATTERNS` (eight shares, 0.01 grid) and
  `AWARD_SIZE_TIERS` (five shares, 0.05 grid) each sum to **exactly 1.000**.
  Both registry row-sets now say so. **The brief's claim that "no test
  enshrines either" is refuted**: `test_sector_shares_sum_to_one`,
  `test_award_size_tiers_pct_sum_to_one` and `test_healthcare_is_largest_sector`
  all enshrine them. **The remedy recorded here — annotating their docstrings
  to say that passing means the values were *constructed* to sum to one — was
  not sufficient, and the closing round (T1) deletes all three.** A docstring
  conceding that an assertion cannot fail leaves the assertion in the tree,
  where it still goes red for anyone substituting a measured figure. See T1.
- **F3** — `_normal_cdf` was **not** gone: a byte-identical copy survived in
  `intelligence/win_probability.py` with no caller since `8214788`, plus an
  `import math` existing only to serve it. Deleted, and the CHANGELOG sentence
  corrected. **The class is closed by `tests/test_orphaned_functions.py`** —
  the round's sweep enumerated constants and nothing enumerated functions — and
  it immediately found a **second** orphan the audit missed, `_mini_bar()`,
  orphaned by the same commit.
- **F4** — stale version labels. The brief said fifteen; the tree had
  **seventy-one** (15 in `nmtcapp/`+`docs/`, 55 in `tests/`, 1 in
  `streamlit_app/requirements.txt`), every one pointing at a `1.4.1` that has no
  CHANGELOG heading and no tag. All rewritten. `tests/test_version_labels.py`
  closes the class, and found a second one: six deferrals pointed work at
  **1.2.3**, a release that never shipped (the series went 1.2.1 → 1.3.0), so
  that work had been scheduled against an unreachable date for three releases.
  They now name no version.
- **F5** — `NMTC_AWARD_ROUNDS.CY2024` said *"Award data pending"* with $5B while
  `_round_provenance`, in the same commit, said the round was awarded 23 Dec
  2025 with $10B. **This was not merely an internal contradiction: the dict
  renders as a table on the Streamlit About page under the caption "Source:
  CDFI Fund NMTC Award Announcements (public disclosures)"** — so invented
  figures carried a federal attribution on a CDE's screen, and the
  `# estimated` markers stayed in the source. Corrected from the CY 2024-2025
  Award Book (`cdfifund.gov/media/8018306`, p.4): **216 applicants, 142
  allocatees, $10B awarded of $19.2B requested**, mean $70,422,535 and median
  $75,000,000 computed from its own allocatee table, whose 142 amounts sum to
  exactly $10,000,000,000 — the published total, so the extraction checks
  itself. Re-keyed **CY2024-2025**, because the announcement calls it *"a double
  round, covering 2024 and 2025"*. **This is the round's one behaviour change:**
  `get_overall_acceptance_rate()` moves **0.336 → 0.415**, because the
  fabricated 34.4% was replaced by a published 65.7%. The old figure understated
  a CDE's odds by nearly half. The `trend_note` forecast — *"Expect 30-35%
  acceptance in near-term rounds"*, rendered live on the About page — is
  deleted; the next round settled at 65.7%.
- **F6** — the registry header claimed "What remains has a consumer" while six
  of its own rows said otherwise. Header corrected to name the exceptions and
  why they survive; `AWARD_SIZE_TIERS`'s only callers are the two tests
  asserting it exists. `trend_note` was the reverse error — it *does* have a
  consumer, and the row denying it was wrong.
- **F7** — the certification disclosure read half its source. `news/738`'s
  section is headed *"…CDE Certification **and Subsidiary CDE
  Certification**"*, and its second half binds **prior Allocatees** — this
  tool's audience — to the same 11:59 p.m. ET **31 August 2026** deadline for
  Subsidiary CDE certification and Allocation Agreement additions. Retrieved
  first-hand and now stated in all four formats, with its own gate clause.
- **F8** — (a) "1.5.0 adds seven test modules" was wrong inside the one file
  whose subject is stale hand-typed counts: the tree adds **six**, the seventh
  file being `scoring_attribution.txt`, a data file. Now derived from the tree
  by `test_the_module_count_in_this_comment_matches_the_tree`. (b) landed
  earlier in `ea415a1`. (c) `test_no_fstring_expression_contains_a_backslash`
  credited "a regex" with detecting the defect, eight lines below a docstring
  recording that the regex draft **missed the real line**; corrected to the AST
  walk that actually finds it.
- **F9** — `release.yml`'s 1.5.0 derivation had been inserted into the middle of
  1.4.0's, leaving 1.4.0's *"1,166 passed / 25 skipped"* sitting directly under
  the 1.5.0 table where it read as its confirmation. Re-ordered, oldest first.
- **F2 — the docs-claim gate was a site gate, and it was already failing.**
  It grepped four exact fragments while defending that choice in writing,
  twenty lines from a gate that had *measured* the same reasoning failing. It
  is now semantic — a sentence offends when it puts a chart word, an embedding
  word and no negation together — and
  `test_the_claim_detector_catches_rewordings` drives the detector directly
  with nine phrasings and six sentences the docs must stay free to write.
  **Taking F2 seriously found a live defect nobody had reported:**
  `docs/workflow/visualizations.md` carried a whole section headed *"Embedding
  in Word output"* claiming *"all five charts are automatically generated and
  embedded in the appropriate document sections"*, describing temp files
  "deleted after embedding" and an install flag to "ensure charts are included
  in Word output". None of it has ever been true; it contradicted
  `output-formats.md` in the same docs set and this module's own behavioural
  half, and it is precisely what would license someone to "fix" the code by
  putting nine unsourced constants into a filed federal application. Deleted
  and replaced with the correction.
- **A3a** — this file never distinguished its two gates. FLOOR is a
  **catastrophe detector** with 50.5% slack; the thing that actually enforces
  freshness is `test_release_floor_is_derived_from_the_current_suite`, which has
  now fired in **four** consecutive rounds — including on this one. Documented.
- **A3b** — `MAX_SDIST_SKIPS` did not constrain: the audit set it to **400**
  and the suite stayed green, because the assertion was one-directional and
  compared MODULES to a ceiling denominated in TESTS. It is now bounded from
  above by the width of the FLOOR band it opens, which is the thing it actually
  affects. Proved red at 400.

### A finding of this round's own: an unsourced federal claim inside the grade

`MIN_GEOGRAPHIC_DIVERSITY = 3` carried the comment *"CDFI Fund historically
prefers applicants serving ≥3 states."* — an unsourced claim about a federal
agency, in **no** attribution registry, and `tests/pinned_constants.txt` waived
it because *"Neither the boolean nor the 3 renders in any artifact."*

**Both halves of that waiver are false.** The constant is the denominator of
`_geo_score` — the geographic_diversity component, **15% of the readiness grade
printed at the top of every artifact** — and `MIN_GEOGRAPHIC_DIVERSITY + 2`
renders verbatim as recommendation text. Measured on a single-state pipeline:
sub-score **16.7**, and the line *"Expand geographic footprint — currently 1
states. Target ≥5 states…"* rendered. The attribution is deleted and the waiver
is re-filed as KNOWN with what actually reaches the surface. **The value is
unchanged on purpose**: re-basing it is calibration, which is the methodology
round.

This is the same class as B3 and the audit missed it, because it followed
`WINNER_PATTERN_THRESHOLDS` and this constant is not one.

### Re-derivation and measurement

- FLOOR stays **590**; `MAX_SDIST_SKIPS` goes **40 → 45**, overtaken by its own
  measurement for the fourth round running. Measured by building the sdist and
  running the release job's exact invocation: **1,238 collected / 42 skipped /
  1,196 executed**.
- **Building the sdist is what caught the two new gates' real defect.** Both had
  no environment guard: in the tarball one raised `FileNotFoundError` on
  `CHANGELOG.md` and the other walked an absent `nmtcapp/` — which without a
  guard would report every module clean in the one environment where it can see
  no modules at all. Neither is visible from a checkout.

---

### S1 — round provenance: the app cited a closed round as though it were live

`renderers/_round_provenance.py` is new and is the single authority for which
round this package encodes. The disclosure renders on markdown, Word and PDF via
`_methodology.noaa_note()`, which now reads it instead of restating a fragment.

**The facts were retrieved first-hand.** `cdfifund.gov` was reachable from the
implementing session (HTTP 200, no proxy 403), so none of this is relayed:

- `cdfifund.gov/news/738`, 12 Aug 2026 — *"The upcoming calendar year (CY) 2026
  round of the New Markets Tax Credit Program (NMTC Program) will make $5 billion
  in Allocation Authority available"*.
- *"The CDFI Fund will publish the CY 2026 round Application Materials
  (Allocation Application, NOAA, Application Frequently Asked Questions, etc.)
  on the CDFI Fund's website when the CY 2026 round opens."*
- The certification cutoff has **two routes**, and the prior brief recorded only
  the second: a potential Applicant must *either* "be certified as a Community
  Development Entity (CDE) as of the Federal Register publication date of the
  Notice of Allocation Availability (NOAA)" *or* "have submitted its CDE
  Certification Application through the CDFI Fund's Awards Management
  Information System (AMIS) by 11:59 p.m. Eastern Time on August 31, 2026, if
  the organization is not currently certified." An already-certified CDE does not
  face the August 31 deadline for this purpose. The rendered disclosure states
  both routes.
- The NMTC program page still shows **Opening Date November 19, 2024 / Deadline
  January 29, 2025 / Announcement Date December 23, 2025** — the CY 2024-2025
  timeline — and carries no CY 2026 NOAA, application link or deadline.

**BOTH DIRECTIONS OF ERROR ARE NAMED, and the second is the easier to cause.**
Overstating currency is the defect that shipped. Overstating uncertainty would be
worse: the CY 2024-2025 Application is a real federal instrument, re-downloaded
and re-hashed this round (1,525,626 bytes, SHA-256 unchanged), and it is the right
basis to prepare against. A disclosure that drives a CDE to prepare against
nothing converts a provenance error into an unprepared applicant. The text is a
**re-check list**, not a warning label, and
`test_the_disclosure_states_both_directions` asserts the reassuring half is
present — that half is the one a caution-shaped rewrite drops first.

**NOT CLAIMED: that Question 25's structure is round-invariant.** The CY 2022
evidence is partial — same question number, same Yes/No shape, and the criteria
list, the 85%-of-QLICIs value and the 0/5/10/15/20 ladder were **not** confirmed.
Nothing rendered says or implies otherwise.

**THE GATE, and the honest limit on it.** `_question_25.py:52` pinned the
Application's SHA-256. That pin is correct and green and always will be: it asks
*"is this the document we read?"*, never *"is this the round the CDE files?"*.
The nineteenth recorded gate-that-cannot-fail in this project, and the first
caught before it fired.

The candidate fix — a round label and a published-status assertion pinned beside
the hash — is half right. It makes the staleness a fact in the code, which is a
real improvement. As a gate it is worthless alone: `UPCOMING_MATERIALS_PUBLISHED
= False` is a sentence somebody typed, and nothing flips it.

**Can a test distinguish "CY 2026 has not published" from "nobody has looked
since August"? Offline, no — categorically.** Publication is a fact about the
world; an offline test can only re-report what someone wrote down. So the gate
that runs everywhere fails on the *second* condition instead:
`test_the_round_claim_has_not_expired` goes red once `RECHECK_AFTER` passes. It
detects stale LOOKING, which is what actually produced this defect. It degrades
to ritual if bumped by rote, and says so; `test_the_horizon_is_not_pushed_out_of_reach`
caps the horizon at 180 days so the cheapest escape is not "+5 years".
`test_live_cdfi_fund_check` is the half that CAN answer the real question — and
it is opt-in (`-m network`), so it is a **tool, not a gate**, because a suite
whose greenness depends on a federal website is one people learn to ignore.

**The hash is now typed once.** It was in two module docstrings, split across
two source lines each; nobody proofreads 64 hex characters.
`test_the_application_hash_is_pinned_in_exactly_one_place` enforces it.

### S2 — the mapper floor is necessary and not sufficient

`nmtcapp/integrations/_mapper_capabilities.py` asserts the dependency contract at
the **point of consumption**, not only in CI. `pip install nmtc-mapper==0.4.3`
warns and proceeds; a type annotation is not an enforcement mechanism.

**It raises rather than degrading, and both degrade paths were argued and
rejected.** Degrading the field to `None` produces a "not determined"
indistinguishable from a real one — the exact conflation 1.4.0 shipped to fix.
Degrading via `_mark_unavailable` reuses a signal that means "the CDFI Fund
dataset never loaded", a fact about DATA, for a fact about the ENVIRONMENT.
Raising is right because the condition is deterministic, detectable before the
first lookup, and has one remedy the exception can name.

**The cost of raising is stated, not skipped:** a CDE with a pinned old
environment can no longer run the tool. That trade holds because of which
direction the error runs — a pipeline reported 100% metropolitan understates the
CDE's own Non-Metropolitan position to a federal agency. A tool that refuses to
start is recoverable in one command; a filing that understates is not.

**The mechanism is general, not per-field.** One declaration
(`REQUIRED_TRI_STATE`), one assertion point, and a gate that DERIVES the fields
needing declaration by walking the adapter for every `_prefer_determinate` call
site — so a new tri-state-dependent field is red until declared. Two structural
guards: `MapperCapabilityError` is not an `NMTCMapperError` (so the adapter's
own handler cannot swallow it back into degraded mode), and the call is asserted
to sit OUTSIDE that `try` block.

### S3 — the benchmarks, all of them

**The enumeration was done from the tree, and the brief's counts were an
undercount by an order of magnitude.** Confirmed: 8 surviving metrics, 6 inline
`winner_std` literals. Missed by the brief: **eight `note=` strings** asserting
winner statistics (one of them, `"Winners average 96% eligibility"`, a hand-typed
prose duplicate of a constant); the `winner_mean * 0.7` / `* 0.4` **fallback band
derivation**, unreachable today but armed for the next metric added; and the true
size of the corpus — **69 top-level scoring constants**, of which **61 are
unsourced**.

**DELETED — the percentile.** `percentile_vs_winners` asserted a position in a
distribution, computed by pushing an invented mean and an invented standard
deviation through a normal CDF, for a population whose distribution this
package's own header says is unpublished. Location, spread and distributional
family all fabricated. It was the most authoritative-looking number the module
produced. Gone, with the `Pctile` column, the `winner_std` parameter and all
six literals. `TestNormalCdf`'s four tests are deleted too — **they passed**,
because the arithmetic was correct and the claim was manufactured, which is the
worst combination.

**CORRECTED (F3): `_normal_cdf` was NOT gone.** The sentence above said it was,
and that was true of `benchmarks.py` and false of the repository. A
byte-identical copy survived at `intelligence/win_probability.py:809` — no
caller since `8214788`, no test coverage, and `import math` sitting at the top
of that module for the sole purpose of feeding it. Both are deleted now.

**The class point is the interesting one.** S3's sweep enumerated CONSTANTS.
Nothing enumerated FUNCTIONS, so a deletion could be complete in the module a
reviewer was reading and incomplete in the tree, with the CHANGELOG asserting
the tree. `tests/test_orphaned_functions.py` closes that: it walks every module
in `nmtcapp/` and fails on a module-private function no line references.

**DELETED — six orphaned constants** with no consumer in code:
`std_pct_deep_or_severe`, `mean_pct_hmr`, `std_states`, `urban_pct_mean`,
`p50_cost_per_job`, `min_native_area_pct`.

**A test that asserted the defect is inverted.** `test_urban_rural_pct_sum_to_one`
passed because `rural_pct_mean` 0.18 and `urban_pct_mean` 0.82 summed to exactly
1.000 — which is the problem, not the reassurance. Two measured means over a
population do not land on 1.000; one was arithmetic. A green test was guarding
the exactness of a fabrication, and anyone substituting a real figure would have
gone red and been told to put the invented number back.

**Corrected — the methodology disclosure**, which credited "patterns observed in
CDFI Fund NMTC award announcements" for values the package knows are unsourced.

**THE CLASS GATE:** `tests/test_scoring_attribution.py` +
`tests/scoring_attribution.txt`. Every top-level key of the winner-pattern corpus
must carry a `CITED` or `HOUSE` row; a key with no row fails, a row for a deleted
key fails, and the HOUSE count is pinned at **61 of 69** as an equality so the
number cannot drift. No existing gate reached this corpus: `test_pinned_constants`
sweeps only `schema` and `benchmark_thresholds` (so `historical_awards`'s 33
constants were in no sweep at all), its waivers answer a *rendering* question
where an *attribution* question was needed, and `test_fund_attribution_source`
keys on an authority token that `"std_states": 3.8` does not contain.

### S4 — the false docs claim that was load-bearing

`docs/workflow/output-formats.md` claimed five charts are auto-embedded into the
Word application. **Zero are** — verified by execution with `matplotlib`
installed, so its absence could not be the reason: all four formats generate
cleanly and the `.docx` holds no chart image. (Its one media part is
`docProps/thumbnail.jpeg`, a python-docx template artifact — the brief's "zero
media parts" was imprecise; zero *chart* parts is the checkable claim.)

**The docs are corrected to match the code, never the reverse, and the reason is
written at BOTH sites** — `docs/workflow/output-formats.md` and
`nmtcapp/visualization/maps.plot_winner_alignment` — so the next reader does not
find a one-line mismatch and helpfully fix the wrong side of it. The false claim
was the only thing keeping three unsourced comparisons out of a filed federal
application.

**CONSTRAINT RULING AFTER S3: it still binds.** The sweep deleted the percentile
and six constants and forced a ruling for all 69 survivors, but the nine values
`plot_winner_alignment` draws are all still `HOUSE`. Auto-embedding becomes a
legitimate feature when the constants a chart draws are sourced or gone — stated
explicitly rather than left as a prohibition whose reason has expired.

`tests/test_no_embedded_charts.py` holds both halves: the behaviour (no chart
image in the generated `.docx`) and the claim (docs may not say otherwise). A
behaviour-only gate would stay green while the page went back to promising
something the code does not do, which is the state 1.4.0 shipped in.

### S5 — the docs-key gate

**The highest-value item in the round, and it earned that on its first run.**
`tests/test_documented_keys.py` asserts every `x["key"]` in `docs/` and
`examples/` exists in the dict the documentation names. Both sides derived: the
left by AST with alias resolution plus a text detector for prose and
unparseable fences, the right by introspecting live objects.

**Scope widened from the brief deliberately.** The brief named one markdown
file. Scoping there would have been site-fixing: the same class lives in
`examples/*.ipynb` in a worse form, because a stale key in a notebook is
executable code that raises. Both halves were live.

Three sites fixed: the docs line (with a note recording why the key must not
come back), and two notebook cells. `pct_severe` was renamed to
`pct_severe_excluding_deep` in 1.2.1 — the label was changed with it, since the
replacement means something different and "Severe" over a deep-inclusive figure
would have been a new error.

Boundaries are pinned rather than implied: a documented root this gate cannot
resolve FAILS unless listed with a reason, so a renamed attribute cannot take
its keys out of scope silently.

### S6 — the small list, and one decision

- **States count.** Both sites said 12; `Pipeline.sample(n=20)` spans **19**.
  Re-derived from the object the sentence describes — it is
  `core/pipeline._SAMPLE_PROJECTS`, not a CSV. Gated by deriving both claims.
  The count is n-dependent (`sample(n=5)` spans 5), so the gate says so.
- **`test_version.py`'s tautology.** `__version__` IS
  `importlib.metadata.version(...)` — `nmtcapp/__init__.py:42`. The test compared
  a value to itself, in the file whose subject is version integrity, and
  `test_pinned_constants`'s rule 1 names this exact test as the example. Now
  compared against `pyproject.toml`, an independently edited source.
- **`MAX_SDIST_SKIPS`** was never measured against anything. Now bounded by the
  count of test modules structurally capable of skipping in an sdist — a genuine
  lower bound derived from the tree.
- **`application.py`'s `"$%,.0f"`.** printf has no `,` flag. It raised
  `ValueError` inside logging on every `Application` construction at INFO;
  logging swallows its own formatting errors, so the message never appeared and
  a traceback went to stderr instead. Closed by checking **every** `%`-style
  logging call in the package.
- **The Sample Output box rendering as `<pre>`.** `_html()` escaped the Markdown
  body into a `<pre>`, so the published page showed its own source: an unlinked
  download list, and — the half that matters — the fictional-data warning as a
  literal `!!! warning` marker above four downloadable federal application
  documents. Now rendered.

**DECISION — the Streamlit pin: it stays an equality.**

The pin looks like the bug and is not. Streamlit Cloud deploys the app's SOURCE
from the branch and its LIBRARY from PyPI, so between merge and publish the two
*cannot* agree and every pin is a choice of which failure to take:

| pin | behaviour in the window |
|---|---|
| `==<this version>` | unresolvable → **total, loud outage** |
| `>=<this version>` | **also unresolvable** — a floor at an unpublished version has no satisfying release. Not a fix; the same failure spelled differently |
| `>=<last published>` | resolves to a library OLDER than the source beside it → **silent, per-page ImportError** — the exact defect gate 2 was built for |

**Ruling: prefer the loud total failure.** A CDE served a half-working page
cannot tell which half worked, and these numbers inform a federal filing. It is
also the only option under which the deployed library is provably the audited
artifact matching the deployed source. **Its failure mode, accepted
deliberately:** the app is down from merge until the PyPI upload lands, and needs
a manual reboot after.

**The actual hazard is the ORDERING, and it is written into the procedure.**
`scripts/release.sh` step 2 is "Merge to main" and step 3 is tag-and-publish.
Streamlit Cloud deploys from `main`, so the documented sequence *causes* the
outage; PR #12 was not a mistake anyone made. What removes the window is
deploying from a branch advanced AFTER the publish. That is a Streamlit Cloud
app-settings change — Jay's to make — and it is now recorded in
`scripts/release.sh` and `streamlit_app/requirements.txt` rather than
rediscovered.

### Recorded, not fixed

- **The workbook carries no methodology-notes block at all.** `noaa_note()`,
  `distress_definitions()`, `deal_economics_note()` and `impact_bands_note()`
  reach markdown, Word and PDF; Excel gets none of them. So S1's disclosure
  reaches three surfaces of four — not the familiar "corrected on three, missed
  the fourth", but a pre-existing structural gap: the workbook has never had the
  block. Adding one is a document change and belongs in its own round.
- **`AWARD_SIZE_TIERS` has no consumer** outside its own query function
  `get_award_size_percentiles()`, which nothing in the package and nothing in
  `docs/` calls. Five unsourced constants that score nothing. Deleting it is an
  API removal; it carries HOUSE rows naming it a deletion candidate.
- **`APPLICATION_VOLUME_TRENDS["trend_note"]` forecasts** — "Expect 30-35%
  acceptance in near-term rounds". The CDFI Fund forecasts no acceptance rate.
  Deletion candidate, ruled HOUSE.

---

## [1.4.0] — 2026-08-20

**MINOR. The non-metropolitan share stops being a guess, stops being a
benchmark, and starts naming what it is.**

`intelligence/geographic_analysis` computed the pipeline's rural share from a
**hard-coded twelve-state set** whose own comment called itself "(simplified)",
and the module four lines below it conceded *"(In production, this would use
proper CBSA codes from census data.)"* The dependency this package already
installs returns a per-tract OMB answer, and the adapter threw it away.

**A minor, not a patch, for two independent reasons**: the `nmtc-mapper` floor
rises from `>=0.4.2` to `>=0.5.0`, and user-visible computed values move on
three surfaces a CDE reads.

### THE FLOOR MOVES FOR A DIFFERENT REASON THAN THE ROUND WAS PLANNED ON

The brief for this round held that `EligibilityResult.is_non_metro` does not
exist below 0.5.0, so an unbounded `>=0.4.2` would `AttributeError`. **That was
checked and it is false.** The field exists in every release back to **0.3.4** —
0.3.4, 0.4.0, 0.4.1, 0.4.2, 0.4.3 and 0.5.0 were each installed and the
dataclass introspected.

**What changes at 0.5.0 is the TYPE, and it is worse than a missing field:**

| version | annotation | indeterminate branch |
|---|---|---|
| 0.4.2, 0.4.3 | `is_non_metro: bool` | `False` |
| **0.5.0** | `is_non_metro: Optional[bool]` | `None` |

Under 0.4.3 a tract the mapper cannot resolve reports as **not
non-metropolitan**, `geographic_analysis` reads that as a determination, and the
dollars go into the **metropolitan** bucket. **The third bucket empties silently
and the share is a complement again** — the exact defect R2 removes, re-entering
through the dependency, with no exception raised and not one changed line in
this repository.

A missing field fails loudly on the first project. This fails **quietly, and
into the wrong answer**. Had the floor been defended on the planned ground, the
gate written to hold it would have gone green against 0.4.3.

### THE PREMISE RULING — does a non-metropolitan share belong here at all?

Three answers, because the question has three parts.

**THE PER-PROJECT DETERMINATION BELONGS, and is understated by the brief that
asked for it.** Table A5 row (d), *"Located in a Non-Metropolitan County?"*, is
**required by the Fund** and this tool does not supply it — recorded as a gap in
1.2.1 and still open. Question 22(f) instructs the Applicant to *"indicate the
number and dollar amount of transactions that have already been identified in
Non-Metropolitan Counties, for which underwriting is completed or underway"*,
referencing Table A5. `PipelineProject.is_non_metro` is the field that makes
both answerable. It is carried, tri-state.

**THE AGGREGATE SHARE BELONGS AS AN UNBENCHMARKED CHARACTERISATION.** It is
raw material for drafting 22(f) and for deciding what to commit to in 22(c). It
is not an answer to either, and every surface that renders it now says so.

**THE BENCHMARK DOES NOT BELONG, and it is deleted.** `benchmarks.py` scored
`rural_pct` against `WINNER_GEOGRAPHIC_PATTERNS["rural_pct_mean"]` at weight
0.05 and folded the result into `overall_benchmark_score`. Four defects,
stacked:

1. **The CDE's side had no basis** — a QEI share over twelve state codes.
2. **The winner's side has none either, and this package already knew.**
   `data/historical_awards.py`'s own header records that the four
   *"Source: CDFI Fund Annual Reports"* comments — including the one over
   `WINNER_GEOGRAPHIC_PATTERNS` — cite a publication that does not exist, and
   that **"Every value under them is unsourced."** `0.18` is one of them.
3. **The winner mean is a complement too.** `rural_pct_mean` 0.18 and
   `urban_pct_mean` 0.82 sum to exactly 1.000 across a population of award
   winners. That is arithmetic, not measurement — the same structural defect as
   the figure being benchmarked.
4. **There is no question to benchmark.** See R3.

**Fixing (1) alone would have shipped a more authoritative version of the same
misleading comparison.** That is the outcome this ruling refuses.

### R3 — the denominator is LABELLED, not swapped, and Q22 was read to settle it

Retrieved from the instrument this round, hash confirmed identical to the
SHA-256 `renderers/_question_25.py:52` pins — 142 pp., 1,525,626 bytes,
`0280c6bc…12834f` — and text-extracted locally with `pypdf`. Printed p. 32
(PDF 59):

> **(c)** What is the minimum percentage of QLICIs that the Applicant is
> willing to commit to deploy in Non-Metropolitan Counties? `______%` ·
> *Numerical - Percentage*
>
> **(d)** What is the maximum percentage of QLICIs that the Applicant is
> willing to commit to deploy in Non-Metropolitan Counties? `______%`

**"Willing to commit to deploy", into a blank field, and the figure entered
*"shall become a condition of its Allocation Agreement with the CDFI Fund"*.**
It is the Question 25 shape one level down: a forward commitment about capital
the Applicant does not hold, not a measurement of the pipeline it does. Printed
p. 31 adds that *"Question 22 will not be evaluated and scored in Phase I."*

So swapping QEI for QLICI would move the figure closer to the **units** of a
commitment while leaving it a characterisation of a pipeline — more credible
and no more correct. **The basis stays QEI and every surface names it**, using
`renderers/_question_22`, which imports the denominator clause from
`_question_25` rather than retyping it.

**AN INCONSISTENCY IN THE INSTRUMENT, recorded so nobody "corrects" us toward
it.** The p. 31 NOTE says the range runs *"at or above the minimum indicated in
Question 22(b), but not more than the maximum percentage indicated in Question
22(c)"*. In the p. 32 table, **22(b) is a count of years (0-6)** and the
percentages are **22(c)** and **22(d)**. The NOTE also contradicts itself: its
Rural CDE sentence puts the 50% commitment at 22(c). The question table governs.
`docs/reference/methodology.md` had inherited the NOTE's letters and is
corrected.

### R4 — `non_metro_meets_minimum` deleted, and a name collision found underneath it

`win_probability.py:633` was `rural_pct >= 0.20`. **There is no 20% applicant
threshold.** The 20% is a Fund goal for *"all QLICIs made by Allocatees under
this Round"* and a bar on what an Allocatee **committed** to; Question 22 states
no minimum an individual Applicant must clear. **Consumers: none** — one write,
zero reads, in this package and its docs.

**AND THE LINE ABOVE IT WAS WORSE.** `non_metro_commitment_pct` **is a CDE
profile field.** `templates/cde_profile_sample.yaml:126` ships
`non_metro_commitment_pct: 0.22` — a CDE's own answer to Question 22(c) — and it
arrives in `_build_phase2_flags` through `CDEProfile.extra` → `cde_attributes`,
exactly like `has_favorable_fee_structure` two lines below, which **is** read
from `attrs`. Line 632 ignored it and wrote a computed pipeline share over the
top, **under the identical key and in different units** (the YAML is a fraction,
the flag was a percentage number). A CDE who declared 22% read back `7.0`.

**This is the fourth instance of this package discarding a column the CDE filled
in**, after `native_area`, `urban_rural` and the declared tract/distress pair.
The declaration now stands; the measured share is reported as
`non_metro_pipeline_qei_pct` with `non_metro_undetermined_qei_pct` beside it.
The word `commitment` no longer appears on anything this tool computed.

### R5 — the 18% traced, and then deleted rather than pinned

*"Winner rural mean: **18%**"* at `1_Pipeline_Analyzer.py:625` **does** trace to
`WINNER_GEOGRAPHIC_PATTERNS["rural_pct_mean"] = 0.18`, so it was pinnable. It is
deleted instead, per the premise ruling — pinning it would have made a
misleading comparison reproducible.

**THREE HAND-TYPED CONSTANTS SAT THERE, NOT ONE.** *"Winner median states: 7"*
and *"Winner mean HHI: 620"* were literals on the two adjacent lines and are
both keys of the same dict. Both are now interpolated. That takes the recorded
count of hand-typed numbers beside live figures from six to eight.

### R2 — the three-way split, and what happens to `_RURAL_STATES` and `_STATE_MSA_MAP`

`_RURAL_STATES` is **deleted**. Its worst property was not that the twelve were
wrong: `rural_pct` was `1 − urban_pct` where "urban" meant *"in a state absent
from the list"*, so **Alaska, Nebraska, Iowa, Oklahoma and thirty-four other
states were counted metropolitan by default — as was every project the tool had
failed to verify.** Nothing was ever determined to be metropolitan. Three of the
twelve (`MS`, `KS`, `NM`) were simultaneously assigned MSAs by `_STATE_MSA_MAP`
four lines below.

`_STATE_MSA_MAP` is **kept**, ruled separately. It feeds `msa_count`, `msas` and
the per-state MSA label — never the county determination — so deleting it as
collateral would remove the MSA figure from three surfaces for reasons that have
nothing to do with the defect. It is **still wrong** and is recorded rather than
repaired: one MSA per state means `msa_count` can never exceed `states_count`,
and a nineteen-state pipeline reports nineteen MSAs regardless of how its
projects are distributed. A real fix needs CBSA codes per tract, which
`nmtc-mapper` does not return. 1.4.x.

The replacement is three-way and is **not reducible to two**:

| `project.is_non_metro` | bucket |
|---|---|
| `True` | non-metropolitan |
| `False` | metropolitan |
| `None`, or never geocoded | **not determined** |

`None` is not `False`. The three shares sum to 1.0 for any pipeline with QEI,
and the undetermined slice is rendered on every surface — including in the donut
at zero, so the category stays a category.

### THE CLI SUMMARY NOW HAS A BASELINE, AND CAPTURING IT FOUND THE WORST CASE

`tests/cli_baseline/analyze.txt` captures `nmtcapp analyze` across five analyzer
states, replaying twenty recorded `nmtc-mapper` answers so no network is needed.
**43 lines move between `56573c0` and this commit, every one of them inside the
Geographic Diversity block, zero unexplained.** The `unavailable` state is why
it was worth building: with the CDFI Fund eligibility dataset unloadable and not
one project verified, `56573c0` printed

    Urban/Rural:     93% / 7%

— a confident two-way split for a pipeline about which the tool knew nothing.
No test in the tree rendered the summary in that state, so nothing could see it.
It now prints `0% / 0% / 100% not determined`, and
`test_the_degraded_states_do_not_report_a_determined_split` asserts it as a rule
rather than as a baseline.

### THE RENDERED BASELINE MOVED, AND THE BRIEF DID NOT EXPECT IT TO

The round was scoped on the finding that `rural_pct` reaches no generated
document. **That finding is correct and was re-verified.** What moved the
baseline is R1, not R2: `renderers/_question_25`'s basis note states, on all
four surfaces, that this package *"carries NOTHING for Non-Metropolitan
Counties"*. Carrying `PipelineProject.is_non_metro` made that sentence **false**
the moment the field landed.

**Leaving it was not an option available.** The note's own paragraph heading is
*"WHICH OF THE CDE'S QUALIFYING ROUTES ARE VISIBLE HERE"*, and the module was
written against exactly this direction of error: *"the 1.2.2 note's 'computes
neither figure' was true and unhelpfully pessimistic"*, and understating the
package pushes the CDE to **understate itself to a federal agency** — the false
negative this file's header ranks as the worst class of error in the package. So
`Q25_AREA_TYPES_MODELLED` goes 5 → 6 and Non-Metropolitan Counties joins the
provenance enumeration as TOOL-VERIFIED AND TRI-STATE.

> **111 insertions, 54 deletions** in `tests/rendered_baseline/`, measured
> `56573c0`..`fde3eca`, in `excel.txt`, `markdown.txt`, `pdf.txt` and
> `word.txt`.
>
> *Endpoint pinned in 1.5.2. This read `56573c0`..`HEAD`, and a `HEAD`
> endpoint in a shipped release note is a claim that silently re-targets on
> every subsequent commit: 1.5.2's own markdown movement re-pointed it to
> 126/59 and turned this paragraph into a false statement about 1.5.1 without
> anyone editing it. `fde3eca` is the commit it was actually measured at — tag
> `v1.5.1` — and it now says so. The 1.5.2 claim below carries `HEAD` for the
> same reason 1.5.1's did, and should be pinned to its own tag by the round
> that follows it.*
>
> **Remeasured four times.** 54/44 at 1.4.0; 82/49 after S1; 96/49 after B1 and
> F7; 108/52 after 1.5.1 T3; **111/54 after the audit round**. No figure in the
> baseline moved. The gate
> re-derives it against the CURRENT tree, so 1.5.0's
> round-provenance disclosure (S1) moved it: the one-sentence NOAA caveat
> became a paragraph on markdown, Word and PDF, and the PDF gained a page.
> The classification table below covers 1.4.0's lines; 1.5.0's are classified
> in its own entry.

**Every changed line classified, zero unexplained:**

| Class | Lines | +/− | Surface |
|---|---|---|---|
| Section B basis note — markdown and word render the whole note as ONE line each, so both changes land on one line per surface | 4 | +2 / −2 | markdown, word |
| `Q25 Basis Note` sheet — `A6` gains "6 of the 14"; `A8`/`A9` re-chunk at the sentence boundary the new text pushed past 800 chars. No row added | 6 | +3 / −3 | excel |
| The note itself, re-wrapped across the PDF column — "5 of the 14" → "6 of the 14" and the Non-Metropolitan Counties sentence | 28 | +17 / −11 | pdf |
| Page renumbering — the longer note pushes one page break, so `@@PAGE n` and `Page n` shift by one from page 21 onward | 58 | +30 / −28 | pdf |
| The new page's furniture — one CONFIDENTIAL footer band and one blank line | 2 | +2 / −0 | pdf |
| `Item`/`Value` extraction rows — none; no table gained or lost a row | 0 | +0 / −0 | — |
| **1.5.0 S1** — the round-provenance disclosure replaces the one-sentence NOAA caveat. Markdown and Word render the whole notes block as ONE line per surface, so both changes land on one line each | 4 | +2 / −2 | markdown, word |
| **1.5.0 S1** — the same disclosure re-wrapped across the PDF column, replacing three lines with twenty-three | 26 | +23 / −3 | pdf |
| **1.5.0 S1** — the new page's furniture: the longer note pushes one more page break, adding a `@@PAGE` marker, a CONFIDENTIAL footer band and a page number | 3 | +3 / −0 | pdf |
| **Fix round, B1** — the workbook's new `Round Provenance` sheet: a `@@SHEET` marker, a heading, a pointer and the note's four paragraphs, one per row. This row read "Excel: none — the workbook carries no methodology-notes block at all", which was the defect B1 closed | 7 | +7 / −0 | excel |
| **Fix round, F7** — the third certification obligation (prior Allocatees, Subsidiary CDEs) appended to the round-provenance note and re-wrapped across the PDF column, pushing the page furniture down by one line | 7 | +7 / −0 | pdf |
| **1.5.1 T3** — `readiness_weights_note()` added under the readiness callout, plus its blank line, and the cover row rewritten to carry `readiness_inline_qualifier()`. Markdown renders the note as ONE line | 4 | +3 / −1 | markdown |
| **1.5.1 T3** — the same note as one Normal-styled `P` paragraph after the readiness heading, and the cover-table row rewritten to carry the inline qualifier. (The label said `` `P\|Normal` `` until the 1.5.1 audit round: an escaped pipe inside a markdown table cell, which made this row invisible to `test_the_changelogs_baseline_class_table_adds_up` — a row excluded from the sum it was supposed to be checked by, in the gate written because a breakdown can be arbitrarily wrong so long as it adds up) | 3 | +2 / −1 | word |
| **1.5.1 T3** — the note re-wrapped across the PDF column (four lines) and the cover row re-wrapped from one line to three, now that the qualifier rides inside the value and the cell is a wrapping `Paragraph` rather than a bare string | 8 | +7 / −1 | pdf |
| **1.5.1 audit, F3** — the Summary Dashboard banner row rewritten to carry `readiness_inline_qualifier()`. T3 gave that qualifier to the Word, PDF and Markdown cover tables and left the workbook out, on the reasoning that Excel already disclosed at 48 characters; under a matcher that requires the READINESS disclosure rather than any house disclaimer, its nearest one was 633 characters away and on another sheet | 2 | +1 / −1 | excel |
| **1.5.1 audit, F4** — the geographic STRENGTH line rewritten to carry the same basis language its mirror weakness already had, and the geographic deduction notice added to Recommended Improvements. The baseline fixture is a four-state pipeline scoring 89.4 — docked 1.6 points and told nothing until this round | 3 | +2 / −1 | markdown |

**No figure moved.** Not one number in any of the four documents changed: the
diff is the basis note's prose, the count it interpolates, and the pagination
that prose displaced.

### Also in this round

- **Test doubles are built from the installed dataclass** (`tests/mapper_doubles.py`).
  Two files hand-listed `SimpleNamespace` stand-ins for `EligibilityResult` —
  the same "validates the mock, not the library" shape that let 0.5.0's removal
  of `is_nmtc_native_area` through every gate. Adding one read broke eight tests
  with `AttributeError` on the double; the fix is that the doubles cannot drift
  again.
- **`BENCHMARK_METRIC_WEIGHTS` no longer sums to 1.0, and that is correct.**
  `_weighted_score` divides by the weights actually present. The test that
  pinned the round total was measuring a coincidence: it went red on a
  mathematically identical benchmark, and would have gone green on a metric
  added without a weight — which scores 0.0 and drags the total down silently.
  It now asserts the weight keys and the metric keys are the same set.
- **`Constraints.min_rural_pct` removed. It was declared and never enforced** —
  `is_feasible` never read it, in any release, while two documentation pages
  listed it as a working constraint. Removing it changes no optimizer behaviour
  because it governed none.

### Found and NOT fixed

- **`core/application.py:181` logs `"allocation $%,.0f"`**, which is not a valid
  printf conversion in Python. **Every `Application()` construction raises inside
  `logging.Formatter` under any INFO-level configuration**; `logging` swallows it
  and prints a "Logging error" traceback instead of the record. Found by the CLI
  capture, which pins its handler at WARNING partly for this reason. It is in the
  1.3.2 queue the brief fenced off, and it is worse than "a formatting typo".
- **`nmtcapp/core/upload_handler.py:43` maps an `Urban/Rural` upload column to
  `urban_rural`, which `from_csv` never reads.** It was NOT wired into
  `is_non_metro`, deliberately: "Rural" is the CDE's own word and
  "Non-Metropolitan County" is an OMB county designation. Merging them would
  recreate, one layer down, the conflation this round removed.
- **`WINNER_GEOGRAPHIC_PATTERNS` remains unsourced** and is still read by
  `pattern_analysis.compare_to_winners` as a reference table. Removing the
  benchmark removed the place where an unsourced mean was *scored against* a
  CDE. The constants themselves are the separate `historical_awards` workstream.
- **`CITATION.cff` says `1.3.0`** and nothing gates it. Bumped to `1.4.0` here;
  the gate is not built.

---

## [1.3.1] — 2026-08-20, published 2026-08-20T02:52:57Z

**PATCH. The eight findings the 1.3.0 confirmation pass returned SHIP with,
plus four things a CDE reads on a screen and nowhere else.**

**THE DEFINING CONSTRAINT, AND IT HELD.** `tests/rendered_baseline/{pdf,
markdown,word,excel}.txt` are **byte-identical to `0643296`** — `git diff`
against them is empty. Nothing in this round touches a generated document.
Three changes came close enough to be worth naming: the frame constants moved
out of `pdf_builder` into `_frame_geometry` (G6), the three distress row labels
moved out of `section_b_outcomes` into `distress_table` (F2), and every
truncated-list call site moved onto one helper (F1). All three were made as
byte-for-byte moves and the baseline gate was run after each.

### Part 0 — the fix round: one false sentence about refusal, and four cheap things

A hostile audit returned SHIP conditional on one docs edit. It confirmed both
renderer diagnoses, re-derived `FLOOR=560` to the digit, and cleared
`section_b_outcomes.py`. Then it found a sentence the build round did not.
**The four baselines did not move in this round either** — verified by blob
hash against `0643296`, not by running the gate, and **no file under
`nmtcapp/` is modified at all.**

- **R1. The docs site published a false statement about the package's refusal
  behaviour, and the page's own build was the counterexample.**
  `docs/hooks/generate_sample_output.py` wrote *"The package refuses to score
  or generate against this identity outside demo mode"* onto the Sample Output
  page, and thirty lines below the sentence called `CDEProfile.sample()` →
  `Application.generate()`, publishing four filing-shaped documents for
  Riverbend at **Readiness Grade A, 86.6/100, $65,000,000**. Proven by
  execution both ways: `sample()` → `generate()` returns four formats with no
  exception; `from_yaml()` on the shipped sample raises `SampleDataError`
  naming the **CDE name** field. The mechanism is that `sample()` is a
  classmethod calling `cls(...)`, `__post_init__` does not check, and
  `generate()` does not check — **the sample path is unguarded, not
  misdirected.** The sentence now states the boundary that exists: the refusal
  sits on `CDEProfile.from_yaml()` (and so on `nmtcapp analyze --cde`, verified
  by running it) and on the Streamlit upload, and on nothing else.
  **Sharper than the audit's framing:** there is no CLI `generate` subcommand
  and no Streamlit generate path, so `Application.generate()` is the *only*
  way to produce a document at all — and it is the path with no guard on it.
- **R1 gate. `tests/test_docs_refusal_claims.py`, and what it cannot see.**
  Four tests: the guard's call sites are exactly
  `{nmtcapp/core/cde.py, streamlit_app/utils.py}` by AST walk; the unguarded
  path is executed and must succeed; the guarded path is executed and must
  refuse and name the field; and every sentence on eighteen published surfaces
  matching a refusal vocabulary must be registered with the basis it was
  checked on. **It does not parse English** — the broad version is not
  buildable, so what is built is a registry that turns a new refusal claim into
  a review event. It is blind to synonyms and to files outside its list, and
  says nothing about whether the refusal is correct policy. The registry
  immediately caught a fourth claim the manual sweep had missed (see below).
- **R2. The published quickstart taught the unguarded path.** `docs/index.md`
  opened with `CDEProfile.sample()` → `app.generate("./drafts/")` as the first
  code block a visitor reads. **Ruled: a caveat above the block, not a
  blank-template rewrite** — and ruled by execution rather than taste.
  `nmtcapp init` then `CDEProfile.from_yaml()` on the scaffolded file raises
  `ValueError: ... is missing 7 required fields`, so a blank-template-first
  quickstart's opening block **cannot run at all**. The quickstart's job is to
  work in sixty seconds; the safer shape does not work in any number of
  seconds. Caveat added; the working block kept.
- **R3. A gate justified its ruling by quoting a heading that exists nowhere.**
  `tests/test_truncated_lists.py` cited *"Recommended Actions"*; the real
  heading is *"Recommended Improvements Before Submission:"*. **The ruling
  survives** — checked against the rendered baseline, where the heading states
  no count — so only the citation was invented. **The prompt for this round
  said one site; there were two.** The second sits in the comment block with
  the quote split across a line break, so a whole-tree grep for the exact
  string does not find it — the same shape as the miss that produced the
  finding. Every other quoted heading in the four new test modules was verified
  against the surface it claims to quote; the rest hold.
- **R4. Three hand-typed "48"s in the round about hand-typed counts, and a
  fourth surface the gate could not see.** Derived, not assumed:
  `0643296` collects **1,097** unfiltered and **1,096** under `-m "not wheel"`;
  `30e8146` collects **1,144** and **1,143**. **Both deltas are 47, not 48.**
  Corrected in `CHANGELOG.md`, `.github/workflows/release.yml` and
  `tests/test_release_floor.py`. Separately, `CONTRIBUTING.md` said
  `# all 544 tests` — **stale by 600** — and `_CLAIM_SITES` covered only
  `README.md` and `streamlit_app/app.py`, so **the gate whose docstring claimed
  every surface stating a test count read two of three.** The miss was one
  absent `(?:all\s+)?` alternative in the pattern; it is now in both patterns
  and asserted by a sensitivity check on the exact line that shipped wrong.
- **R5. The 189-run under-check had no regression test, and now goes red.**
  `test_the_chrome_exemption_is_a_bound_and_not_a_skip` asserts the footer
  heights and the exempted runs **by calling `is_chrome_baseline` directly** —
  it never calls `check_pdf_frames`. Reverting the band selection to the exact
  1.3.0 height test left **all 24 gate tests green**, shown. The new
  `test_the_band_selection_asks_the_predicate_and_not_the_height` drives
  `check_pdf_frames` over a constructed one-run PDF where the two rules
  disagree (y=55 pt: below the frame bottom, not at a footer baseline) and
  asserts both directions. **With the revert re-applied it is the only test
  that fails — 1 failed, 24 passed** — then restored.
  **A figure this round could not reproduce:** the "189 of 1,091 runs" belongs
  to the base gate's pypdf-visitor extraction, not to HEAD's content-stream
  parser. On the base-rendered document at HEAD the two rules agree **exactly**
  (44 runs each, 0 mis-banded), which is precisely why the revert is invisible
  to every other test and why the disagreement has to be constructed.

### Part 0b — the docs-claim sweep

Nothing in this project had ever swept the documentation for claims about the
package's behaviour and **executed** them. Doing so found three more false or
misleading statements beyond R1:

- **`docs/index.md` said the quickstart block "writes the pipeline analysis
  summary to the terminal". It writes nothing** — 0 chars to stdout and 0 to
  stderr, measured. `generate()` logs at INFO to a logger the package never
  configures a handler for; the thing that prints a summary is
  `analysis.summary()`, which the block never calls. Corrected.
- **`docs/workflow/recommendations.md` said `quantified_improvement` "always
  contains a numeric estimate". The field is `str`** — annotated
  `quantified_improvement: str`, and the page's own sample output two
  paragraphs above shows prose. Corrected to say so.
- **`README.md`'s "The app keeps working; it never hard-blocks" is true for the
  documented failure and false for the rest** — found by the R1 registry gate,
  not by hand. Executed both ways on an unenriched pipeline: on
  `NMTCMapperError` all six operations succeed, status becomes `unavailable`
  and the banner renders; on **any other exception** from the data layer
  `analyze()` raises `RuntimeError` at `application.py:250-254`.
  `nmtc_mapper_adapter`'s own docstring says *"Unexpected exceptions
  propagate"*, so the behaviour is intended and the sentence simply does not
  scope it. **Registered with that basis and deferred to 1.3.2** rather than
  reworded here.

Claims run and found **true**: `Pipeline.from_csv` raises `FileNotFoundError`
and `ValueError` as `api.md` states; Markdown output really is available with
`docx`, `openpyxl`, `reportlab` and `matplotlib` all forced unimportable;
`_METHODOLOGY` is exposed on result objects; all four formats really are
generated fresh on every docs build. **True but not provable from outside on
this input:** the optimizer's no-regression guarantee — the sample pipeline
returns `alignment_score_after == alignment_score_before` at 0 iterations, so
the guarantee is untested rather than confirmed.

**Deferred, with reasons, not silently dropped:** `application.py:181` logs
`"allocation $%,.0f"`, which is not a valid `%` conversion, so **every
`Application(...)` raises a logging `ValueError` for any consumer who
configures INFO logging** — real, confirmed, and **pre-existing since the
initial commit `db4277e`**, so it is 1.3.2 rather than a runtime change inside
a docs-and-gates round. The published Sample Output page is also not
markdown-rendered at all: the hook writes `html.escape(...)` inside a `<pre>`,
so the `!!! warning` box a reader sees is literal source text. Also
pre-existing, also 1.3.2.

**FLOOR re-derived and unchanged.** Built the sdist, installed the tarball with
`[dev]` into a fresh venv, copied only `tests/`, `streamlit_app/`, `README.md`
and `pyproject.toml` out of it into a directory with **no `nmtcapp/`**, and ran
the job's exact invocation: **1,150 collected under `-m "not wheel"`, 25
skipped, 1,125 executed, half 562, rounded down 560** — identical on **3.9.25
and 3.12.13**. `MAX_SDIST_SKIPS` stays 28 but now sits **three** skips above
its measurement and two below the point the band goes slack, and the comment
says so instead of still claiming five and sixteen. The `3.9.12` recorded in
three places was a typo for `3.9.25`; no `3.9.12` was ever run.

### Part 1 — the gates

- **G1. The fetch-depth guard was the shape it was written to prevent.**
  `assert "fetch-depth: 0" in text` over the whole of `ci.yml`. Executed: the
  line commented out **passes**, and the line deleted from the `test` job and
  added to the `docs` job **passes**. Only outright deletion failed it. It
  parses the workflow now and asserts `fetch-depth: 0` on the `test` job's
  `actions/checkout` specifically; shown red three ways.
- **G1b. The "fourteen instances" tally is gone from five files.** It was
  hand-maintained and restated in `ci.yml`, `test_pinned_constants`,
  `test_qlici_basis`, `validation/consistency_check` and this file — five
  chances for one number to go stale, which is the defect the entry it points
  at is about. The pattern name does the work; the tally did not.
- **G2. The two PDF gates' self-tests were crossed.** The rendered checker had
  a vacuity proof and no sensitivity proof; the modelled checker had a
  sensitivity proof and no vacuity proof; and the module docstring said "tested,
  twice", which was true of the pair and false of either. Each now has both.
  The three `Table` failure modes are executed and the matrix pinned: mode 1
  (no `colWidths`, `str` cells) reaches both gates, mode 2 (no `colWidths`,
  `Paragraph` cells) correctly reaches neither, mode 3 (`colWidths`, tall row,
  no `splitInRow`) raises `LayoutError` at build time and reaches neither —
  written down so "the frame gates are green" is never read as "the table
  renders".
- **G3. The frame gate's false positive was real, and the diagnosis it came
  with was wrong.** Reproduced at 45 and 50 projects (page 5, the
  aggregate-impact bullet list) and absent at 20. It is NOT pypdf merging runs
  across visual lines — the `Tj` is a single positioned operation. Two
  independent faults, both in the measurement:
  1. **A unicode round trip that does not close.** ReportLab's WinAnsiEncoding
     puts `bullet` at code 0x7F where the PDF spec leaves the code unused. So
     ReportLab draws a bullet as byte 0x7F, pypdf decodes 0x7F to U+007F (DEL),
     and `pdfmetrics.stringWidth` cannot encode U+007F in winansi and charges
     0.761 em where the bullet it drew is 0.350. Three bullets on one line
     inflated it by 13.6 pt at 11 pt. **The line measures 420.00 pt exactly —
     the frame's inner width to the hundredth — and was reported at 434.15.**
  2. **The y coordinate was not a coordinate.** pypdf's visitor advances its
     text matrix by leading × font size rather than by leading, so continuation
     lines came back 165 pt low instead of 15. Runs deep in a wrapped block
     arrived at y = −1,109 where they are drawn at y = 77 — and since the band
     is chosen by height, every one of them was measured against the CHROME
     band, 18 pt wider each side than the frame they are laid into. **The gate
     was false-positiving and under-checking at once, and only the first was
     visible.**

  Fixed at the measurement, not the threshold: runs are read from the content
  stream through the PDF's own text-state machine and measured from raw bytes
  against code-indexed font widths. Findings at 20/45/50 projects: **1.3.0 →
  0 / 1 / 1; 1.3.1 → 0 / 0 / 0**, and the sizes are kept as a regression.
- **G4. The frame gate ran one fixture where the Excel gate runs three.** Both
  PDF gates are parametrised over `("nominal", "partial_unverified",
  "degraded")` now, off the same helper `test_excel_geometry` uses. What the
  parametrisation still does not cover is enumerated in the module: pipeline
  size (covered separately, nominal only), CDE-supplied text, page size and
  font, and the cover page's own frame.
- **G5. The absorbed-fragment counts were printed, not asserted — and the
  printed parent count was not even stable.** `wrapped_fragments` took its
  parent from an unordered `set`, so on one unchanged tree the same gate
  printed **8, 9, 10 and 13 across five `PYTHONHASHSEED` values** while
  reporting it as a fact. Hand-typing "14" would have shipped a flaky gate.
  Made deterministic (longest parent first), and the count replaced with the
  property the narrowing actually claims: **a wrap is one sentence seen through
  two geometries, so a fragment appears on a surface its parent does not.**
  Measured: all 91 N-WRAP fragments appear on the PDF and nowhere else; all 11
  parents appear on Word (6), Markdown (3) or Excel (2) and never on the PDF.
  Zero exceptions, which is what makes it assertable — and growth to 191
  passes if all 191 are wraps, while one invented sentence fails at any total.
  Both narrowings carry a proof that the refusal fires.
  `test_the_wrap_narrowing_cannot_absorb_a_new_claim` was read and does what
  its name says: three cases, against the real allowlist.
- **G6. The frame constant was duplicated and untied — and the planning note
  was wrong about it.** `FRAME_BOTTOM_INCHES` **does** exist, in
  `renderers/_frame_geometry`, and `CHROME_BAND_TOP_PTS` is derived from it in
  the renderer package rather than carried by the gate. What was true is the
  rest: `pdf_builder` hardcoded `0.9 * inch` at five sites (`:339`, `:341`,
  `:348`, `:350`, `:360`) and `inch` / `0.75 * inch` at four more, and nothing
  tied any of them to the module the gate measures against. All nine now read
  the constants, and `test_the_renderer_lays_out_against_the_constants_this_gate_measures`
  reads the frames back off a real `BaseDocTemplate` — not a grep — so it holds
  however the value is spelled.
- **G6b. The chrome exemption was a skip; it is a bound.** The footer band is
  18 pt wider each side than the body frame, and the gate handed it to anything
  drawn below `CHROME_BAND_TOP_PTS` — a height test, which gives the slack to a
  body flowable that lands low as readily as to a page number, and which G3's
  second fault was silently exploiting on every wrapped block. It is granted
  only to runs at a height the footer actually draws at now, and two things are
  asserted: every footer height is below the frame bottom, and every run
  granted the band is the footer.
- **G7. The FIX-2 accounting was wrong in more ways than reported.** The
  planning note said the table counts 10 where the tree says 16. It does — and
  **all five rows are wrong, and they sum to 194, which is the correct total.**
  Re-derived: 16 / 14 / 87 / 10 / 67 against 10 / 13 / 96 / 9 / 66. The prose
  was wrong too — "six distress row labels wrap"; four did.
  `test_the_changelogs_rendered_baseline_delta_matches_the_tree` did not catch
  it because **it parses the blockquote and was never given the table**: it
  asserts the total and the file set, and a hand-typed breakdown under a
  machine-checked total can be arbitrarily wrong so long as it adds up.
  `test_the_changelogs_baseline_class_table_adds_up` is the answer and is
  honest about its reach — it re-derives the one row that is a rule rather than
  a reading and pins the other four to the residual jointly. **And "nothing
  moved on the page" was false**: before B1 the Section B header row was drawn
  as part of a 17,197 pt table that ReportLab centres, putting `Item` at
  x = −8,293.7 pt against x = 95.0 after. See the corrected table in the 1.3.0
  entry.
- **G8. 1.3.0 was still marked Unreleased.** Closed with its real publish
  time, `2026-08-19T21:23:03Z`, read from the PEP 691 simple index
  (`nmtc_application_builder-1.3.0-py3-none-any.whl`, `upload-time`
  `2026-08-19T21:23:03.332923Z`) rather than from the CDN-cached JSON API.

### Part 2 — what a CDE reads

- **F1. A truncated list under an untruncated count, on four surfaces.** Swept:
  every `[:N]` in `nmtcapp/` and `streamlit_app/`, ruled site by site. Four
  were this defect — `intelligence/pipeline_analyzer:77` (the `nmtcapp analyze`
  block), `streamlit_app/pages/1_Pipeline_Analyzer:253`,
  `validation/eligibility_check:43` and `integrations/cdfidata_adapter:77` —
  and the correct pattern already existed at exactly one call site,
  `sections/section_a_business:42`, which four later call sites did not find.
  One statement now, `renderers/_disclosure.join_truncated`, with the existing
  " and others" suffix unchanged so no document moves; the exemplar reads it
  too. Gated syntactically over the tree (AST, so a docstring example is not a
  call site) **and** behaviourally on a pipeline with more unverified projects
  than the preview limit. Both go red on the restored defect.
- **F1b. A methodology disclosure cut mid-sentence, with no ellipsis.** Found
  by F1's sweep and sharper than F1. `intelligence/benchmarks:110` printed
  `methodology_disclosure[:140]` of a 352-character sentence, under the heading
  `Methodology:`. What survived read as a credential; what the cut removed was
  *"non-winner distributions are unknown"*, *"Scores reflect alignment with
  historical winners, not probability of selection"* and *"not as a prediction
  of funding outcomes"* — the whole of the disclosure's work.
  `optimizer/pipeline_optimizer:104` cut the same class at 120 characters and
  lost *"Alignment score ≠ win probability"*. **Truncating body text is a
  display decision; truncating a disclosure changes what the document says, in
  the direction that flatters the tool.** Both wrap now.
- **F2. The Streamlit distress metrics without their basis — and the planning
  note named the wrong metric.** The Deep/Severe metric already carries
  `Q25_QEI_BASIS_CLAUSE`; 1.3.0's B1 ride-along put it there. The two beside it
  did not: `LIC (standard)` and `Native area (CDE-declared)` printed a share of
  QEI with no denominator on its face, next to a metric that names its own. The
  claim that no Streamlit file imports `qualified_pct` is **confirmed** — every
  consumer is under `nmtcapp/renderers` or `nmtcapp/sections`. Fixed by
  CARRYING the document's own labels, extracted byte-identically into
  `tables/distress_table` and imported by both; no wording was composed. The
  gate's AST walk immediately found two more bare percentage metrics on the
  same page (`Rural share`, `High-priority sector %`), which **no document
  renders with a basis**, so there is nothing audited to carry — ruled with the
  reason and reported for 1.4.0.
- **F3. Three test counts on rendered surfaces, none of them right.**
  `streamlit_app/app.py:86` said `890+ tests`; `README.md:289` said
  `# 544 tests`; the tree collected 1,097 at `0643296`. This README has been
  wrong at 658, 544 and 890+. Both corrected to the derived count, and
  `test_a_published_test_count_is_the_one_the_tree_collects` re-derives it with
  `pytest tests/ --collect-only -q` in a subprocess — the same command a reader
  would run — rather than pinning a number.
- **F4. The `[output]` extra was invisible, and worse than reported.** Nothing
  a CDE following the advertised path ever named it. **And there is no CLI
  path to a document at all:** `nmtcapp` has three commands — `init`, `analyze`,
  `version` — and `analyze` prints a report and writes no file. `init`'s "Next
  steps" offers the notebook or `analyze`, and the notebook's `app.generate()`
  line is commented out with no mention of the extra. So a CDE could follow
  every instruction the tool gives and never produce a document. The skip
  message names the extra and the exact install command now (and not just the
  one library, which gets a reader to three of four formats and stops), `init`
  prints it, and the notebook says it beside `generate()`.

### Release plumbing

- **`FLOOR` was stale and the gate is what said so.** 1.3.1 adds 47 tests and
  `test_release_floor_is_derived_from_the_current_suite` went red on
  `FLOOR=530` before anything in `release.yml` was touched — **the first stale
  floor in this file's history caught by a check rather than by somebody
  re-reading the comment beside it.** Re-derived from a pristine clone with the
  job's exact invocation — built the sdist, installed the tarball with `[dev]`
  into a fresh venv, copied only `tests/`, `streamlit_app/`, `README.md` and
  `pyproject.toml` out of the tarball into a directory with no `nmtcapp/` in
  it, and ran from there, **not from inside the unpacked tarball**, which is
  the derivation error FIX-2 recorded:

  ```
  collected under -m "not wheel"  1,143
  skipped in the sdist              -23
  EXECUTED                        1,120
  half                              560
  rounded down                      560
  ```

  Identical on 3.9.25 and 3.12.13: both 1,120 passed / 23 skipped / 1
  deselected. **`MAX_SDIST_SKIPS` went 24 → 28** at the same time: the sdist
  skipped 20 at FIX-2 and skips 23 now, so the ceiling had **one skip of
  headroom left**, and a ceiling about to be crossed by its own measurement
  bounds nothing. All 23 are environment skips and each names its reason; the
  three new ones are `test_the_changelogs_baseline_class_table_adds_up` (needs
  a git checkout) and `test_truncated_lists`' two source-reading checks.

### Refuted

- **`FRAME_BOTTOM_INCHES` does not exist.** It does. See G6.
- **The frame gate's false positive is pypdf merging runs across visual
  lines.** It is not. See G3.
- **The Streamlit distress metric renders a percentage with no basis
  qualifier.** The distress metric carries it; the two beside it did not. See
  F2.
- **The FIX-2 table counts 10 where the tree says 16.** True, and incomplete:
  all five rows are wrong. See G7.

---

## [1.3.0] — 2026-08-19, published 2026-08-19T21:23:03Z

**MINOR, not PATCH, and for TWO reasons — the second was missing from this
entry until FIX-2.**

1. **S3 changes what an existing user's document says without their input
   changing:** an upload with no `qlici_amount` column used to print the
   project's QEI request under the heading **Total QLICI ($)**, and now prints
   `not supplied [CDE TO COMPLETE]`.
2. **B3 changes what an existing user's input MEANS.** `prior_awards: []` — the
   value the shipped scaffold tells a first-time CDE to write — used to load
   through `CDEProfile.from_yaml` and then fail `validation/completeness_check`
   with *"CDE profile missing required field: prior_awards"*. It now passes
   both. **A validator's verdict moved**, which is an accepted-input change and
   is the textbook reason a release is a minor rather than a patch. See B3
   below; it shipped in `ff49064` and this entry did not mention it.

Both are the same shape as 1.1.6 → 1.2.0, where `analyze` began exiting 2 where
it used to run. **The minor bump licenses no extra scope** — the deferred list
at the foot of this entry is unchanged.

### S1 — the basis note instructed a CDE to compute the wrong number

Rounds 1 and 2 of the 1.2.2 cycle removed six claims that **overstated** what
the CDFI Fund requires. This is the opposite, and **the first false negative in
this package**: a shipped instruction that causes a CDE to **understate its own
qualifying share to a federal agency**. Same class as `nmtc-mapper` 0.4.2
reporting 168 tracts ineligible when they statutorily qualified.

The shipped note quoted the *CY 2024-2025 NMTC Program Review Process* — a real
Fund sentence, correctly attributed — and told the CDE to compute a
deep-distress share of QLICIs and compare it to 20%. **Question 25 of the
Allocation Application shows that instruction wrong twice over:**

1. **The 20% is the top rung of a ladder, not a bar.** Question 25(b)(i)'s
   Response column is a dropdown reading *"0 / 5 / 10 / 15 / 20, if selected
   enter exact percentage 20-100% in 25(b)(ii)"*. A CDE that could honestly
   commit 10% read our note as a pass/fail threshold it misses.
2. **Question 25(b) is four area types.** Deep Distress, NMTC Native Areas,
   High Migration Rural Counties and U.S. Island Areas. A CDE with Native
   Area, High Migration Rural or Island Area QLICIs left them out of a
   numerator they belong in.

**Both errors push the same direction.**

The corrected note also carries what the summary compresses away: Question
25(a) is denominated in QLICIs *"in terms of aggregate dollar amounts"*, tested
**for each QLICI**; *"multiple indicia of distress"* is specifically **at least
two of items 6-12**, beside a **one of items 1-5** alternative; and *"A QLICI
that meets this commitment will also automatically meet the commitment made in
Question 25(a)."*

**And it says what the tool CAN see.** "Computes neither figure" was true and
unhelpfully pessimistic. The note now states that this package carries a
per-project field for **five of the fourteen** distinct area types Question 25
lists — a tool-verified distress level covering Severe and Deep Distress, plus
CDE-declared, unverified flags for NMTC Native Areas, High Migration Rural
Counties and U.S. territory — and **nothing** for Non-Metropolitan Counties,
Targeted Populations, or any of items 6-12. It says so in the same paragraph as
the sentence that denies it is an answer, because *five of fourteen* reads as a
partial answer and is not one: the commitment is a share of QLICI **dollars**,
this package weights nothing by QLICI dollars, and a flag that enters no
denominator contributes nothing to a share. That sentence is pinned
(`test_qlici_basis.REQUIRED_NOTE_CLAUSES`) so the field list can never render
without it.

The text moved to **`nmtcapp/renderers/_question_25.py`**, one authority read by
every surface. It had been four near-identical copies, of which the workbook's
was missing entirely — which is exactly how S4 happened.

**Refuted while writing it:** the brief for this round said the package "already
returns severe distress and non-metropolitan status". It does not return
non-metropolitan status. `PipelineProject` has no such field; the only
non-metro figure in the package is `geographic_diversity["rural_pct"]`, a QEI
share over a **hard-coded twelve-state list** (`geographic_analysis.py:16`), not
the OMB Bulletin 20-01 county definition Question 25 item 4 names. The note says
five of fourteen, not six, for that reason.

### S2 — two constants whose comments were known-incomplete

`SEVERE_DISTRESS_MIN_PCT` and `DEEP_DISTRESS_MIN_PCT` were classified **CITED**
in `tests/fund_attribution_allowlist.txt`, ruled correct against the Review
Process, and incomplete against the Application. Both comments corrected; both
allowlist entries re-ruled against the instrument. **Neither became a DEFECT** —
DEFECT means *the authority does not state it*, and the Review Process does
state both sentences. `EXPECTED_DEFECTS` stays **0**; no stop-and-report was
triggered.

Which is precisely why the gate's own documentation now says so, in
`tests/test_fund_attribution_source.py` and at the head of the allowlist:

> **`EXPECTED_DEFECTS = 0` means "no false attributions among those ruled". It
> does not mean "none remain". A gate is exactly as good as the DOCUMENT its
> allowlist was ruled against.**

Measured, not asserted: the 1.2.2 sweep ruled every entry against a seven-page
**summary** and went 6 → 0 honestly on that basis, and this round found two
false-negative defects underneath a green gate reading zero.

### S3 — the QLICI figure the CDE never supplied

`core/upload_handler` set `qlici_amount = qei_request` whenever an upload
omitted the column. Silently. That value rendered as **Total QLICI ($)** — the
CDE's own answer to the Fund's Table A5 row (h) — and satisfied the QLICI ≤ QEI
consistency rule by being exactly equal to the QEI it was copied from.

- **Provenance is carried, not re-detected.** `PipelineProject.qlici_amount_supplied`.
  The obvious cheap check (`qlici_amount == qei_request`) is true of both
  shipped samples, of `Pipeline.sample()`, of the pin fixtures and of the
  baseline fixture, and would misfire on a CDE whose figures legitimately
  match. `test_provenance_is_not_inferred_from_equality` is the gate.
- **It does cross a serialization boundary**, as the brief suspected.
  `load_uploaded_pipeline` writes a temp CSV and re-reads it through
  `Pipeline.from_csv`, so the flag rides the CSV as a column rather than being
  set on the way past. `test_the_flag_survives_the_temp_csv_boundary` pins the
  reason.
- **Warned at upload time**, in `upload_handler` (logger) and on the Streamlit
  uploader (read off the carried flag, not re-derived).
- **`consistency_check`: RULED NOT-CHECKABLE AND REPORTED, NOT SKIPPED.**
  *Rejected — skip silently.* `ValidationResult.passed` stays True either way,
  so a reader cannot tell "checked and passed" from "not checked at all"; that
  turns a trivially-passing check into an invisibly-absent one, which is the
  same defect one level down and harder to see. This module already refuses
  that shape — `CrossSurfaceCheckError` is *raised* rather than returned for
  exactly this reason. "A gate that cannot fail is also a green tick" is this
  package's most-repeated finding; this file is where the instances are
  recorded, and a tally of them used to be restated in four other files, where
  it could only ever go stale. Removed in 1.3.1 (G1).
- **The TOTALS row refuses to sum around it.** A not-supplied cell poisons its
  own column total and no other. An absent affordable-unit count is still NaN
  and still sums with skipna — those are different facts and do not share a
  rule.

**Refuted:** the brief said the defaulted figure renders "markdown, Word, PDF
**and** Excel". It renders on **markdown and Excel only**. `Total QLICI ($)` is a
column of `build_pipeline_table`, and only those two renderers publish that
table — Word and PDF print the six-column `build_pipeline_summary_table`, and
Word's landscape continuation names twelve columns of which QLICI is not one.
`grep -c "Total QLICI"` over the committed baseline returns **1, 0, 0, 1**.
Inventing a QLICI column for two surfaces that deliberately do not carry one, in
order to make a test pass, would have changed the shape of a federal
attachment; instead those two carry a **disclosure sentence** beside the caption
that already directs the reader to the workbook for "QLICI structure". So all
four surfaces disclose it — two in a cell, two in a sentence — and
`test_the_surface_split_is_still_what_it_was_measured_to_be` fails closed if a
renderer ever starts or stops publishing the column.

**Also refuted:** "every fixture in the package collapses the two".
`tests/test_qlici_basis._divergent_pipeline`, added by 1.2.1's FIX-3, already
diverges them — but it constructs `PipelineProject` objects directly, so it
never crosses the upload path where the defaulting happens and never renders a
document. Two new fixtures in `tests/test_qlici_not_supplied.py` close that:
an **upload** whose QLICIs differ from its QEIs (at three distinct ratios, so a
fixed ratio cannot hide a proportional-scaling defect), and an upload with the
**column absent**. Converting the remaining collapsed fixtures is 1.3.1.

### S4 — the Excel cell with no denominator

`Summary Dashboard!A12` read **"Deep/Severe Distress Concentration"** over a raw
float under a percent format: no denominator in the label, and **no basis note
anywhere in the workbook**. The one artifact of the four carrying neither half
of the 1.2.1 remedy, and the one a reviewer opens to copy figures out of. A CDE
copying that cell into Question 25 files a QEI figure against a QLICI
commitment.

1.2.1's CHANGELOG recorded *"the workbook contains no basis note anywhere: zero
occurrences of 'BASIS NOTE'"* as a verified fact. It was verified as the absence
of a **spurious claim**. It was also the absence of the **remedy**, and nothing
in the package could tell the two apart.

The label now names its basis and the workbook carries the S1 note, from the
same function Section B reads.

### The rendered baseline moved — for the first time this cycle

> **13 insertions, 4 deletions** in `tests/rendered_baseline/`, measured
> `63443cc`..`ff49064`, in `excel.txt`, `markdown.txt`, `pdf.txt` and
> `word.txt`.

**CORRECTED IN FIX-2, AND IT IS THE SIXTH STALE HAND-TYPED COUNT OF THIS
CYCLE.** This paragraph shipped as *"Seven insertions, five deletions"* against
a tree that yields 13 and 4, and its table listed `A27`, `A28` and `A30` rows
that do not exist in any commit of this branch — the note went onto its **own
worksheet**, not onto rows 27-30 of the dashboard, so the eight `Q25 Basis
Note!` lines the change actually added were entirely absent from a table headed
"every changed line classified, zero unexplained". It was produced by the very
commit whose own narrative is about the fifth stale count. The figures above are
now **derived from the tree** by
`tests/test_pinned_constants.test_the_changelogs_rendered_baseline_delta_matches_the_tree`,
which re-runs `git diff --numstat` between the two commits this claim names and
fails if either the counts or the set of moved surfaces disagrees.

**Every changed line classified, zero unexplained:**

| Surface | Lines | Changed line | Classification |
|---|---|---|---|
| excel | 1 −, 1 + | `A12` label gains `(a share of QEI, not of QLICIs — see the 'Q25 Basis Note' sheet)` | intended — **S4**, and this is the entry that was invisible before |
| excel | 8 + | `@@SHEET Q25 Basis Note` and `Q25 Basis Note!A1`, `A2`, `A4`–`A9` | intended — S4. A new worksheet, not new dashboard rows |
| markdown | 2 −, 2 + | Section B basis note label and body | intended — S1 |
| word | 1 −, 1 + | `T6\|R7` basis note body | intended — S1 |
| pdf | 1 −, 1 + | Section B basis note body | intended — S1 |

`Summary Dashboard!C12` — `|float|fmt=0.0%|0.8531073446327684` — is deliberately
**unchanged**. The value was never wrong; the label around it was, and that is
what moved. **S3 moves no baseline line**, correctly: the baseline fixture
supplies `qlici_amount`, so nothing about it is defaulted. **No dashboard row
was renumbered**, which is what the withdrawn `A30` row claimed.

### B3 — the scaffold told a CDE to write a value the validator rejected

**Shipped in `ff49064`; this entry did not mention it until FIX-2, and it is
the reason this release is a MINOR.**

`templates/cde_profile_template.yaml:26` reads

```yaml
prior_awards: []          # Prior NMTC allocations. Leave as [] if none.
```

`CDEProfile.from_yaml` accepted it. `validation/completeness_check`, which loops
over `REQUIRED_CDE_FIELDS` and rejects `val == []`, reported **"CDE profile
missing required field: prior_awards"**. The exception lived only inside
`from_yaml`, as a local named `blank_is_answer`, so the two modules disagreed
about the shipped scaffold.

**Why that is a blocker rather than a nuisance.** The tool's core audience is a
first-time CDE. It follows the scaffold, writes `[]`, loads without error, and
is then told its profile is incomplete — and the only field named is **prior
NMTC allocations, a scored track-record item**. The obvious way to clear the
error is to put something in the list. That is a validator applying pressure
toward a false statement about the applicant's own history in a federal filing:
the shipped-inputs rule running backwards, pushing a fabricated value in rather
than leaking one out.

The exception is now one module constant,
`core/cde.CDE_FIELDS_WHERE_EMPTY_IS_AN_ANSWER`, read by both.

### The workbook gained a worksheet, not four rows

`Q25 Basis Note` is a **new sheet**, positioned immediately after the Summary
Dashboard, carrying the S1 note in full. The dashboard's distress label points
at it **by sheet name** rather than at a row number nothing on screen names —
the 1.3.0 draft's pointer said "see the basis note below" and pointed fifteen
rows down, past the readiness block and under the footer, and whether "below"
was even visible depended on the reader's window, because the file stores no
window geometry at all. `tests/test_excel_geometry.test_the_basis_note_is_
reachable_by_name` pins the sheet name, its presence, and its position.

### Excel geometry: a rendered dimension no gate could see

1.3.0 S4 gave `Summary Dashboard!A12` a two-line label; the metrics loop set
`row_dimensions[row].height = 18` for every row, uniformly. Measured in Excel
16.112 at the shipped geometry, **A12 needed 30.0 pt and shipped 18.0**, so the
visible text ended mid-negation at *"(a share of QEI, not"* and the half that
never displayed was the pointer to the note. **The round's own remedy was
invisible on the surface it was written for.**

`tests/rendered_baseline/excel.txt` records cell coordinates, Python types,
number formats and values. Row heights, column widths and merge ranges appear
nowhere in it, so **a correct fix leaves that file byte-unchanged** and the
whole class is structurally unreachable from it. Third instance of the same
shape, after the interpolation mask that hid every printed constant until 1.2.1
and the value-only projection that hid B-3's number formats.

- **`renderers/_sheet_geometry.py`** — every constant measured in Excel 16.112
  against an autofit replica, with the raw runs in its docstring, because
  merged ranges (which every dashboard label is) do not autofit at all.
- **`tests/test_excel_geometry.py`** — re-derives every label's required height
  from the SHIPPED workbook: its actual string, its actual merged span, its
  actual font size. It reads nothing from the builder.
- **No sheet is excluded.** The first draft excluded the six DataFrame sheets
  on the reasoning that `_write_df_to_sheet` sets no heights. That reasoning was
  false — it set `height = 16` uniformly — and the same defect was live on six
  more sheets, including `Investor Commitments!G6`, a 351-character
  `[CDE TO COMPLETE]` instruction displaying one line of nine.

### The Review Process sweep — the durable output of this round

> **A summary document is a safe source for how the Fund SCORES and an unsafe
> source for what the Applicant is asked to COMMIT TO, because the thing the
> Applicant fills in is the Application.**

**135 mentions across 130 lines** of `nmtcapp/`, `streamlit_app/`, `docs/` and
`README.md`. *(75 across 71 when 1.3.0 shipped; 77 across 73 at 1.5.0, which
added one in `renderers/_round_provenance`'s re-check list. 1.5.1's first round
added ten more across ten lines — the T1 withdrawal string and its two
allowlist rulings, the T2 docs rewrite and the `why.md` removal, the About
page's two new Known Limitations, and the Part I disclosure. **1.5.2 adds four
more across four lines** — the readiness withdrawal note's pointer to the
engine that cites the Review Process, the About page's now-CITED Part I
reconciliation, and the two docs passages that record the withdrawal. **The
1.5.1 audit round added thirteen more across thirteen lines**, all in the B2 docs sweep and
the F4 disclosure: the `recommendations.md` rewrite, which now cites the Review
Process for what the engine ACTUALLY scores; `quickstart.md`'s corrected
description of the same engine; `visualizations.md`'s radar section, where the
dashed line is restored to the published Highly Qualified gate it was always
drawing; and the geographic deduction notice, which names the Review Process as
the place a CDE should look instead. None of the twenty-three cites the Review
Process for a substantive claim: every one either names it to DENY a bar or
points a reader at it as the document with the published referent. **The 1.6.5 docs-surface round adds two more across two lines** — `quickstart.md`'s Step 4, which was still publishing the scoring vocabulary retired in 1.1.1: its admonition now names the Review Process as what the score measures against, and the captured sample output carries the engine's own methodology note. The assessment paragraph, which states the section minimums, is ELIDED from that sample rather than adjudicated — the six rulings for that bar were made against the primary source, and the round that pasted the sample had not opened it. **1.7.0 (R1) is net +4 mentions across +3 lines**: three removed with `NON_METRO_MAX_COMMITMENT_FACTOR` and the old re-check item 6, seven added across six lines — the deletion note at that constant's former site, `_question_22`'s and `_question_25`'s provenance paragraphs naming which thresholds are still the Review Process's, the comment above `RECHECK_ITEMS` and the rewritten item 6 itself. Every one names the Review Process to say which round's it is or that CY 2026's has not been found, none for a bar. **1.7.2 (F2) adds thirteen across thirteen lines**, every one naming the Review Process as what the Win Alignment Scorer's score applies, where a struck sentence had said it measured winner patterns, **and its fix round 1 four more across four lines** (`data-sources.md` ×2, `limitations.md`, `why.md`), saying where the scoring weights or the sources come from; none for a bar.)* **13 cite the Review Process for a substantive claim** — a
percentage, a commitment, or a list of areas. Of those 13:

> **Corrected in 1.3.0 B1.** This paragraph shipped as *"72 mentions across 68
> lines"*, and **no tree in this repository has ever yielded 72/68**. Measured
> with the derivation now gated by
> `tests/test_pinned_constants.test_the_changelogs_review_process_sweep_matches_the_tree`:
> **75/71 on `03261c1`**, the commit that made the claim, and **67/64 on
> `63443cc`**, the pre-round base. The figure was neither the before nor the
> after. Nothing renders off it — it is a release note — but it was the sweep's
> own headline count, and a sweep that miscounts its own corpus is a sweep
> whose coverage claim nobody can check. The derivation is stated below so the
> next reader can re-run it rather than trust it:
>
> ```
> grep -rn --binary-files=without-match --exclude-dir=__pycache__ \
>      -oE "Review Process" nmtcapp streamlit_app docs README.md | wc -l   # mentions
> grep -rn --binary-files=without-match --exclude-dir=__pycache__ \
>      -E  "Review Process" nmtcapp streamlit_app docs README.md | wc -l   # lines
> ```

- **2 conflicted with the Application and are corrected here** — Question 25's
  85% and 20%, at `benchmark_thresholds.py:81/89`, `distress_analysis.py:64/92`
  and the three rendered notes.
- **1 was stale rather than wrong.** `docs/reference/methodology.md` and the
  Streamlit About page both still said the non-metro commitment's basis *"has
  not been checked against the Application's own question text"*. **1.2.2 round
  2 established it** — from the NOAA, recorded in `benchmark_thresholds.py` —
  **and left the "not checked" sentence live on two rendered surfaces.** Now
  settled a third way, from the instrument: Question 22 (printed p. 31) asks for
  *"a minimum percentage of **QLICIs** the Applicant is willing to commit to
  provide to Non-Metropolitan Counties"*. Both surfaces corrected, and both now
  also disclose that this tool's non-metro figure is a QEI share over a
  twelve-state heuristic rather than the OMB county definition.
- **10 hold.** For seven of them the Application says nothing at all, and each
  is a scoring or review behaviour — which is exactly what the Review Process
  *is* authoritative for. Grep counts over the 142-page Application:

  | Term | Hits in the Application |
  |---|---|
  | `90%` | **0** |
  | `95%` | **0** |
  | `Highly Qualified` | **0** |
  | `aggregate score` | **0** |
  | `40 out of` | **0** |
  | `track record of similar` | **0** |
  | `half of the priority` | **0** |
  | `70%` | 3 — **all three inside Question 25(a) item 6**, none a track-record threshold |

  The other three (Question 15's ladder, Question 23's "substantially all" with
  no percentage, Question 22's 20%/50%) were already ruled against the
  Application in earlier rounds and re-verified here.

**Found while sweeping — REPORT ONLY, nothing is wrong today.** Question 40
(printed p. 72) carries a **second, unrelated 85% that IS denominated in QEI**:
*"Will more than 85% of the QEI proceeds be invested/re-invested in QLICIs?"*
Nothing in this package cites it and no claim here is affected. It is recorded
because this package renders an "85% of QEI" distress proxy, and a reviewer who
knows Question 40 has a ready-made way to misread it.

### `_RURAL_STATES` — the 1.3.1 blocker, recorded here because it is not one yet

`intelligence/geographic_analysis._RURAL_STATES` is a **twelve-state set with no
defensible basis**, and the module says so itself: the line above it reads
*"States typically classified as non-metro / rural (simplified)"*, and the map
below it reads *"(In production, this would use proper CBSA codes from census
data.)"* An acknowledged placeholder, shipping as a live computation.

**Three of the twelve are simultaneously assigned MSAs by the same module.**
`MS`, `KS` and `NM` are in `_RURAL_STATES` and in `_STATE_MSA_MAP` — as Jackson,
Kansas City and Albuquerque. Every dollar in those states is counted rural by
one dict and metropolitan by the other, forty lines apart.

**WHY IT IS NOT A BLOCKER, stated correctly.** The 1.3.0 brief deferred this on
the ground that `non_metro_meets_minimum` is written into `flags` at
`win_probability.py:633` and read by no renderer and no Streamlit page. That
much is true — grep confirms exactly one write and no reads — **but it is not
the reason, because it is not what `_RURAL_STATES` feeds.** The set feeds
`rural_pct` (`geographic_analysis.py:69/96`), and `rural_pct` reaches **three
rendered surfaces**:

| Surface | Where |
|---|---|
| Streamlit Geographic tab | `1_Pipeline_Analyzer.py:527` "Rural share" metric, the urban/rural donut at 571, and the "Winner rural mean: 18% \| Your pipeline: …" line at 608 |
| `nmtcapp analyze` summary | `pipeline_analyzer.py:124` "Urban/Rural: X% / Y%" |
| Benchmark set | `benchmarks.py:242-247` "Rural % of QEI", against a winner mean |

The real reason it is deferred is narrower and had to be measured: **it reaches
none of the four generated documents.** Verified against
`tests/rendered_baseline/` — every occurrence of "rural" in all four artifacts
is *High Migration Rural*, which is a per-project CDE-declared/mapper field and
has nothing to do with this set. Nothing `_RURAL_STATES` computes is filed.

So it fails the harm criterion this cycle ranks by, and only that. It is live on
three screens a CDE reads, it is internally contradictory, and it is unsourced.
**1.3.1, and the fix is deletion or CBSA codes — not a thirteenth state.**

### Still deferred — unchanged by the minor bump

- **The denominator swap** from `qei_request` to `qlici_amount` on any share.
  Behind a written, hostile-audited methodology first.
- **Removing the `below_mkt` limb** from Product Flexibility scoring —
  disclosed in round 2, still arithmetically meaningless, still a scoring
  change.
- **The remaining collapsed fixtures** beyond the two S3 required — 1.3.1.
- **`_score_deep_distress`, `_score_product_flexibility`, `gap_pp`** — all
  three traced in the 1.3.0 audit and confirmed to render into no generated
  document. They shape advice, not the filing. Still wrong, still 1.3.1.

---

## FIX-2 — the same class, on the PDF, and the gate that could not see it

A confirmation pass on `ff49064` confirmed S1-S4 and B1-B3 and then refuted the
premise it was told to attack:

> **Geometry was not the last class of "correct in the source, wrong on the
> page." The PDF is the same class, worse, and invisible to every gate in the
> repo including the new one.**

### B1 — the PDF's key/value tables could not wrap

`renderers/pdf_builder._content_to_flowables` built every section key/value
table as `Table(data)` — no `colWidths`, and bare `str` cells rather than
`Paragraph`. ReportLab cannot wrap a string cell, so it sized each column to
the longest single line. Measured on the baseline fixture at `ff49064`:

| Page | Table width | Frame | What a CDE saw |
|---|---|---|---|
| 9 (Section D) | 691 pt | 432 pt | Every row label pushed off the left edge, and the caveat on **QEI Less CDE Fees** cut mid-word at the right — the number without the sentence saying what it is not |
| 5 (Section B) | **17,207 pt** | 432 pt | A header bar and four empty striped rows. **1.3.0's two reasons for existing rendered as an empty table.** |

**753 words rendered outside the printable band**, on those two pages, in a
document whose source text was correct throughout — measured by reading the
shipped file back and comparing each text run's device position against the
frame it was drawn in. **After the fix: zero, in all three analyzer states**
(nominal, partial-unverified, degraded).

The file had six `Table(` calls and five `colWidths` occurrences; this was the
one without, and it is the generic `table_ref` renderer every section key/value
table passes through. **The defect is older than this cycle** — off-page word
count went 753 at `ff49064` and the caveat has been cut on every PDF this tool
has generated since at least 1.2.1. Four passes over four rounds never rendered
a page and looked at it.

Three things were needed, not one:

- **`colWidths`** off `renderers/_frame_geometry.usable_width()`, the single
  statement of the text column that the four other call sites now also read.
- **`Paragraph` cells**, XML-escaped on the way in. A string cell is one line
  however wide it is.
- **`splitInRow=1`.** This is the part the brief did not know it needed. The
  ~4,000-character basis note wraps to roughly 1,000 pt and no portrait frame
  is 1,000 pt tall; ReportLab splits *between* rows by default and raises
  `LayoutError` on a single row taller than the page. **`colWidths` alone turns
  a silent overflow into a hard build failure.** Verified by execution before
  the fix was written.

**And no `repeatRows`**, which `_df_to_rl_table` does set: a repeated
"Item | Value" header above the continuation of one wrapped cell announces a
row that is not there, and interleaves those two words into any quoted list
that spans the break — which is how `tests/test_pinned_constants` first saw it.
Word's key/value tables do not repeat their header either.

**RULED: the note stays in a table.** A 4,000-character value in a two-column
key/value grid is a fair question, and the three other renderers do not agree
with each other about it — Markdown renders the dict as a `**key:** value`
definition list, Word as an autofit table whose rows break across pages, and
the workbook now puts the note on its own sheet. **Word is the surface to
match**: it and the PDF are the two *paginated* renderings of the same dict,
they are the two a CDE prints, and a reader comparing the .docx and the .pdf of
one filing should not find a table in one and a run of prose in the other.
Markdown's divergence is what a format with no page does, not a third option to
copy. `splitInRow` is what gives a ReportLab row the page-breaking behaviour a
Word row already has.

### B2 — a "do not submit" instruction that never displayed

`renderers/excel_builder` hardcoded `ws.row_dimensions[4].height = 28` on both
banner rows — **in the function the geometry fix edited, two rows above the
cell it fixed.** Measured on the shipped builder:

| State | Ships | Needs | Chars |
|---|---|---|---|
| partial-unverified | 28.0 pt | **75.0 pt** | 519 |
| degraded | 28.0 pt | **30.0 pt** | 168 |

The degraded arm clips at its **shortest possible message**, so no wording made
28 correct. What a CDE never saw, past the partial banner's first two lines:

> *"…Distress and targeting shares count only location-verified projects in the
> numerator but all pipeline QEI in the denominator, so each is a LOWER BOUND …
> **Do not submit until all project locations are verified.**"*

The row that exists to stop a CDE filing was the row that could not finish its
own sentence. Both heights now derive from the text, clamped at Excel's 409 pt
ceiling exactly as the Q25 note block below them already was.

**The round's own geometry gate detected both, and never ran them.** Nothing in
the suite had ever built the workbook with a banner. `tests/test_excel_geometry`
is now parametrized over all three analyzer states — nominal,
partial-unverified, degraded — and every check in it runs against each.

### B4 — the gate that would have caught the PDF, and three vacuity holes

`tests/test_excel_geometry.py` reads the workbook only. It cannot see PDF, Word
or Markdown, which is why B1 survived a round that existed to fix exactly this
class. **`tests/test_render_frame_geometry.py`** is the renderer-agnostic
answer, and it says on its face what it does and does not cover:

- **PDF, rendered.** The shipped file is re-opened and every text-showing
  operation's device position read back, measured against ReportLab's own font
  metrics. This is the page as a CDE sees it, including text no flowable
  produced — the running footer is drawn straight onto the canvas and is
  checked too, against its own wider band, because a gate that reports the page
  number as clipped on sixteen of twenty pages is a gate nobody reads.
- **PDF, modelled.** Every `Table` in the story is asked for its own width and
  compared to the frame it will be placed in. Exact, and it names the flowable
  rather than the coordinates of its debris.
- **Word: covered by mechanism, not by measurement**, and written down as
  weaker. Nothing in this repository can lay out a .docx. What is asserted is
  that no key/value table pins a column width, which is what makes Word fit it
  to the text column.
- **Markdown: out of scope, and not silently.** It has no frame; "outside the
  frame" has no referent. Recorded as a decision, with an assertion that the
  content whose PDF rendering was the defect is still present.

**Both new checks are shown red on their restored defects** — the shipped
`Table(data)` rebuilt on the real Section B content — and **neither can pass
vacuously**: an empty PDF fails on `measured > 0` rather than passing on
`not findings`, and that refusal has its own test.

**The three vacuity holes in the Excel gate are closed, each with a test that
proves it:**

1. **Zero sheets passed.** `assert not findings` is true of a workbook the gate
   never opened. It now asserts sheets exist and that at least one text cell
   was measured.
2. **All-unset heights passed silently.** `if not shipped: continue` skipped
   the cell without saying so, so a builder that stopped setting heights would
   have turned the gate off rather than red. Skips are now returned and
   asserted to be zero — the builder sets an explicit height on every row it
   writes, measured.
3. **A merged cell with `height = None` was skipped on a premise the module's
   own docstring contradicts in capitals** — *"MERGED CELLS DO NOT AUTOFIT …
   Excel's AutoFit is a no-op on a merged range, and every label on the
   dashboard is merged"*. Merged cells are now measured against the sheet's
   default row height, with one exemption stated and bounded: **one** line of
   the **default** font, which is what that height is calibrated for. A
   multi-line merged label, or one at a larger font, is reported.

### The two claim gates learned what a line break is

Making the PDF wrap turned four long unwrapped cells into 91 short visual
lines. **All 91 are contiguous fragments of lines already on the invariance
allowlist — verified, zero orphans — and no allowlisted line went dead**,
because Word and Markdown still carry the same sentences unwrapped.

The alternative was 91 new allowlist entries, and it was rejected: it measures
the renderer instead of the claim. The same Q25 basis note is **one** line in
Word, **one** in Markdown and **nine** in the PDF, and requiring nine rulings
for one sentence would put lines like `Areas; Federal Medically Underserved
Areas;` into the file whose own header reads *"READING THIS FILE IS THE
HIGHEST-VALUE REVIEW ON THIS PACKAGE"*. The file was already conceding the
point by hand — four of its entries are justified as *"Wrapped continuation
of …"* and one says outright that a narrowing *"misses it only because the PDF
extractor wraps the line away from its opening bracket"*. **N-WRAP** and
**N6** are that concession, derived instead of typed: a contiguous substring of
a line a human already ruled, strictly shorter than it and at least 20
characters, is the same ruling. Both gates print how many fragments they
absorbed, and both have a test that an invented claim is **not** absorbed.

`tests/test_qlici_basis` was widened the other way, to the **paragraph**, and
this is a correction rather than a loosening: in Markdown and Word the whole
basis note is one line, so *"does this line name QLICIs"* has always meant
*"does this paragraph name QLICIs"* on three of the four surfaces. The PDF
matched them until its cells wrapped. The block stops at a blank line, and
`test_the_paragraph_widening_cannot_excuse_a_bar_from_the_next_paragraph`
proves it.

`tests/test_pinned_constants` now strips the running header/footer from each
PDF page before matching. `_normalise` collapses whitespace so a pin survives a
**line** wrap; it could not survive a **page** wrap, because what interrupts
the sentence there is chrome rather than whitespace. A pin is a claim about the
document, not about the page it landed on.

### FIX-2's own rendered baseline movement

> **144 insertions, 50 deletions** in `tests/rendered_baseline/`, measured
> `ff49064`..`0643296`, in `pdf.txt` only.

**The largest baseline movement of the cycle**, and Markdown, Word and Excel
are byte-unchanged, which is the check B1 had to pass: it is a PDF layout fix
and it touched the PDF only. Every changed line falls into five classes:

| Class | Lines | + / − | Classification |
|---|---|---|---|
| `Item`/`Value` gain a leading space in extraction | 16 | +8 / −8 | consequential in extraction, NOT on the page — see the correction below |
| Section B's **four** distress row labels wrap | 14 | +10 / −4 | **intended — B1.** The longest was one 86-character line in a 194 pt column |
| The Q25 basis note wraps, over pages 5-7 | 87 | +84 / −3 | **intended — B1.** This is the remedy: 600 words that rendered off-page now render on it |
| Section D's three long values wrap | 10 | +7 / −3 | **intended — B1**, including the QEI-Less-CDE-Fees caveat that was cut mid-word |
| Page numbers +2 from page 6, and two blocks reflow across a break | 67 | +35 / −32 | consequential — the note now occupies two more pages |

**194 lines, zero unexplained.**

#### THIS TABLE WAS WRONG IN EVERY ROW, AND IT SUMMED (corrected in 1.3.1 G7)

As shipped, the five rows read 10 / 13 / 96 / 9 / 66. Every one of them is
wrong, and they **sum to 194** — which is the correct total, and is why nothing
caught it. `test_the_changelogs_rendered_baseline_delta_matches_the_tree`
parses the **blockquote** above and asserts the total and the file set against
`git diff --numstat`. It was never given the table. A hand-typed breakdown
under a machine-checked total can be arbitrarily wrong as long as it adds up,
and this one was: five hand-typed figures, each off, cancelling to the right
answer. **The seventh stale hand-typed count of this cycle, in the entry whose
own narrative is about the sixth.** `test_the_changelogs_baseline_class_table_adds_up`
is 1.3.1's answer and it is honest about its reach — it re-derives the
`Item`/`Value` row from the tree, because that row is the only one statable as
a rule, and asserts the remaining four sum to the residual.

**And "nothing moved on the page" was false.** It is true of the CENTRING —
the header cells were centred by `_rl_table_style` before the fix and after it,
which is what the sentence meant. It is not true of the cells. Before B1 the
Section B header row was drawn as part of a 17,197 pt table that ReportLab
centres on a 612 pt page, so `Item` was laid down at **x = −8,293.7 pt**; after
it, at x = 95.0. The page moved by 8,388.7 pt and this row said it did not.
The claim has been narrowed to what was actually established.

### The whole output surface, enumerated — REPORT ONLY, and the durable part

Four rounds have each found their defect inside the previous round's fix, and
this one exists to fix a defect found inside a fix. The premise worth attacking
was that **the four generated documents are the whole output surface**. They are
not: the CLI block, four Streamlit pages and the published docs site render the
same content through different geometry. Every one was generated and read, in
every state the analyzer can produce.

| Surface | State(s) checked | Result |
|---|---|---|
| PDF | nominal, partial-unverified, degraded | **B1. 753 → 0 off-page words** |
| Excel | nominal, partial-unverified, degraded | **B2. banner 28 pt against 75 and 30** |
| Word | nominal, partial-unverified, degraded | clean — nothing pins a column width |
| Markdown | nominal, partial-unverified, degraded | no frame; nothing can fall out of it |
| `nmtcapp analyze` block | all three | no clipping class. A terminal reflows, and the `:<30` paddings are minimum widths — a long label misaligns a column, it never loses a character. **But see F1.** |
| Streamlit, 4 pages | nominal, rendered in Chrome | **zero clipped elements**, measured as `scrollWidth > clientWidth` under a clipping `overflow`, walked through shadow roots. Zero horizontal page overflow. |
| Docs site, built `--strict` | nominal | zero clipped elements; the site's own sample PDF measures **0 off-page words** |

Two mechanism facts worth writing down, because they are what makes the
Streamlit result hold at widths nobody tested: `stMetricLabel` computes
`white-space: normal; overflow: visible`, so a metric LABEL wraps and cannot
clip at any width — which is why the Q25 denominator disclosure survives in
`Deep / Severe distress (a share of QEI, not of QLICIs)`. `stMetricValue`
computes `white-space: nowrap; overflow: hidden; text-overflow: ellipsis`, so a
metric VALUE is truncated at any width. **No value in this app currently
carries a disclosure**, and that is the load-bearing fact — see F2.

**F1 — the two screens name five unverified projects and say six.** REPORT
ONLY, 1.3.1. `intelligence/pipeline_analyzer.py:77` and
`streamlit_app/pages/1_Pipeline_Analyzer.py:253` both render
`", ".join(unverified_project_ids[:5])` under a count that is not truncated.
Executed on an eight-project pipeline with six unverified:

```
CLI :  6 project(s) could not be location-verified and remain
       UNVERIFIED (no tract assigned): PRJ-D03, PRJ-D04, PRJ-D05, PRJ-D06, PRJ-D07
DOC :  6 of 8 projects could not be location-verified (no census tract
       assigned): PRJ-D03, PRJ-D04, PRJ-D05, PRJ-D06, PRJ-D07, PRJ-D08.
```

`PRJ-D08` is absent from both screens and neither says the list was cut. The
list IS the actionable half — it is what tells a CDE which projects to go and
verify — and the two surfaces that drop it are the two a CDE reads before
generating anything. Same class as B2: a disclosure that is complete in the
source and incomplete on the page. Not fixed here because this round's remit is
B1-B4 and its baseline movement is already the largest of the cycle; the fix is
an `and N more` and a gate that the rendered ID list matches
`unverified_project_ids`.

**F2 — the Streamlit distress metric is a bare percentage.** REPORT ONLY,
1.3.1. `renderers/_disclosure`'s own header states the rule: *"For the partial
case every affected metric must carry its qualifier INLINE ... a separate
disclaimer paragraph can be stripped in editing; an inline qualifier cannot."*
The four documents obey it through `qualified_pct`. **No Streamlit file imports
`qualified_pct` or `unverified_qualifier`** — `1_Pipeline_Analyzer.py:376`
renders `fmt_pct(deep_severe_pct)` unconditionally, so in the partial-unverified
state the screen shows a bare share with the disclosure only in a `st.warning`
above the tab bar. The banner is on screen, so this is weaker than B2; it is
still the exact shape the module's own rule forbids, on the surface a CDE reads
first.

**F3 — two stale hand-typed counts on rendered surfaces.** REPORT ONLY, 1.3.1.
`streamlit_app/app.py:86` renders `✅ 890+ tests` and `README.md:289` reads
`# 544 tests, should all pass`. The tree collects **1,096**. Seventh and eighth
instances of this cycle's signature pattern, both on the first screen a
prospective user sees. The fix is not another digit — it is the treatment
`_sweep_census` already gets: derive it, or do not print it.

**Checked and NOT a defect:** the docs site's `v1.1.2` version badge. It is
mkdocs-material's `md-source__fact--version`, read from the repository's latest
GitHub *release*, and v1.1.2 is genuinely the newest tag. 1.2.0-1.3.0 have
never been tagged, so the badge is accurate about the repository and says
nothing false about the package.

### FLOOR and MAX_SDIST_SKIPS — the measurement behind them was wrong

`FLOOR=520` was correct at `ff49064`. **The measurement recorded beside it was
not.** `release.yml` documented *"1,068 collected, 11 skipped, 1,057
executed"*; the real figure at that commit is **18 skipped**. The 11 comes from
running the suite **inside the unpacked tarball**, which that workflow's own
comment forbids in capitals — doing so puts the tarball's source tree on
`sys.path` and un-skips nine checks that ask whether `nmtcapp/` sits beside
`tests/`. A floor derived from a run the job does not perform.

**That is worse than a stale digit, and it is why it is listed here rather than
as a footnote.** A digit that is stale gets remeasured. A derivation that is
merely plausible gets copied forward — which is precisely what happened to
`MAX_SDIST_SKIPS`, whose comment justified 20 as *"1.8x the measurement"*.
Against the real 18 it was 1.11x: a ceiling one skip above the thing it bounds,
tightened onto a number taken the wrong way.

Both are re-derived here, from a fresh sdist built from a pristine clone and run
with `release.yml`'s exact invocation, **identically on 3.9.25 and 3.12.13**:

|  | value |
|---|---|
| collected under `-m "not wheel"` | 1,096 |
| skipped in the sdist | 20 |
| **executed** | **1,076** |
| half | 538 |
| rounded down to ten | **`FLOOR=530`** |

All twenty are environment skips and each names its own reason: no git
checkout (4), no `nmtcapp/` source tree beside `tests/` (9), no `docs/` (4), no
`.github/workflows/` (3). **None is unconditional** — FIX-2 replaced the one
test that was about to introduce the first (a nominal-state parametrization
with no banner to check) with an assertion that no banner renders.

`MAX_SDIST_SKIPS` goes to **24**, and the ratio is gone from its comment
because a ratio was never the right way to pick it. The ceiling only changes
anything when it crosses a rounding boundary: at 1,096 collected the band's
lower bound is 530 for every ceiling from 17 to 36 and drops to 520 at 37. With
the measured 20 as the other end, the live range is [20, 36]. 24 sits four
above the measurement and twelve below the point where the band goes slack —
which is what 40 was doing before 1.3.0, and what made it an abstention rather
than a ceiling.

---

## [1.2.2] — round 2 of 2

**The six false Fund attributions round 1 ruled are fixed, on all 20 surfaces.
`EXPECTED_DEFECTS` goes 6 → 0.** They were inherited, not introduced here: every
one was live on PyPI and on the published docs site for the whole 1.2.1 cycle,
and round 1 ruled them without fixing any.

**Nothing reaches the public docs site until `mkdocs gh-deploy` is run by hand.**
CI's `docs` job proves the site *compiles*; it does not publish.

### The primary sources, all three retrieved and text-extracted locally

Round 1 had only the Review Process, which is why three of its rulings were
recorded as *could not establish*. Round 2 retrieved the other two. None was
fetched through a summarising model.

| Document | Bytes | Pages |
|---|---|---|
| CY 2024-2025 NMTC Allocation Application | 1,525,626 | 142 |
| CY 2024-2025 NMTC Program Review Process | 187,497 | 7 |
| CY 2024-2025 NOAA — 89 FR 92283-92292, 21 Nov 2024 | 72,819 (FR text) | 10 |

**The NOAA exists and round 1's brief was wrong to doubt it.** The Review
Process names it — "published in the Federal Register on November 21, 2024" —
and it was retrieved from the Federal Register's own API as document
`2024-27029`. The *CY 2026* NOAA is a different document and is still
unpublished; verified against the Federal Register through 2026-08-12, so the
rendered basis note that says so remains true.

Grep counts over all three, which is what the withdrawals rest on:

| Term | Application | Review Process | NOAA |
|---|---|---|---|
| "special targeting" | 0 | 0 | 0 |
| "bonus point" | 0 | 0 | 0 |
| "top tier" | 0 | 0 | 0 |
| "deployment rate" | 0 | 0 | 0 |
| "near-100" | 0 | 0 | 0 |
| "90%" | 0 | 3 | 0 |
| "priority point" | 5 | 4 | 2 |

### The two numeric coincidences, ruled explicitly

Both are real, published, correctly-cited Fund figures that a grep would offer
as a citation for a house constant. **Neither licenses one**, because each is a
different *kind* of quantity:

- **"up to 10 additional priority points"** (Application p.19) is a POINT COUNT
  belonging to two other criteria. `SPECIAL_TARGETING_BONUS_PCT` was a
  SHARE-OF-QEI trigger. Ruled: withdrawal, not citation.
- **"at least 95% of these proceeds as QLICIs"** (Review Process p.6) is a
  REINVESTMENT SHARE on purchased loans. `TOP_TIER_AGGREGATE_MIN` was an
  AGGREGATE POINT SCORE out of 100. Ruled: house, not citation. **This one the
  round-2 brief did not flag**; it was found by grepping every `95` rather than
  only the terms under suspicion.

### Fixed — the six

| Tag | Surfaces | Ruling | Basis |
|---|---|---|---|
| D1 | 6 | **Label + three-part disclosure.** Not withdrawal. | Application pp.20-21 |
| D2 | 3 | **Split into its two true halves.** The 70% is untouched. | Review Process p.7 II.A.4, p.4 |
| D3 | 4 | **House label.** Denominator unchanged; NOT re-based to 85%. | Application p.34 Q23 |
| D4 | **6** | **House label**, and two award predictions withdrawn. | Review Process p.3 Step 2 |
| D5 | 2 | **Withdrawal of the attribution.** | NOAA §V.B(b); Application p.132 |
| D6 | 1 | **Fixed by citation.** | IRC §45D(d); Treas. Reg. §1.45D-1(c)(5)(i) |

**D1 — and a round-1 reading corrected.** Round 1 recorded Question 15 as
"100% of QLICIs must take one of FOUR forms". That is the Review Process p.6
description of a *highly ranked* application — the top rung only. The
Application itself (pp.20-21) shows Q15 is a **single-select ladder**: "Choose
one of the following options. Check only one", at 50%/5 indicia, 33%/4, 25%/3,
15%/2. **Writing round 1's paraphrase into rendered text would have installed a
new misattribution while fixing the old one.** Every corrected surface states
the ladder. The disclosure does three things, not one: it says this sub-score is
not Q15's test, states what Q15 actually asks, and says the number is this
tool's own — because a line that only says what a number *isn't* leaves a CDE
assuming it is a near-miss proxy.

**D3 — why the denominator did not move and why 85% was refused.** Question 23
is a **Yes/No dropdown** (Application p.34) awarded five points for answering
Yes; the Fund's test is not a percentage at all, so this package grades a
continuous share against a binary question. Treas. Reg. §1.45D-1(c)(5)(i) does
put "substantially all" at 85 percent, but for the **deployment** test
(§1.45D-1(c)(1)(ii)), QEI cash into QLICIs. Re-basing would have swapped one
unstated number for another *while strengthening the appearance of a citation*.
**No denominator was changed anywhere in this release.**

**D5 — withdrawal, and now disproved rather than unlocated.** The NOAA settles
it affirmatively: under IRC §45D(f)(2) the Fund ascribes points for "one or
both of the statutory priorities", and "Applicants that meet the requirements of
both priority categories can receive up to a total of ten additional points."
Two priorities, ten points, both already scored separately here. A third
five-point award would make fifteen against a published maximum of ten. The four
categories are real but appear in the Application only inside the glossary
definition of a **Disadvantaged Business** (p.132) — inputs to the DBC priority,
not a criterion.

### Changed — the constant rename

Eight SECTION A constants carrying a false or unstated Fund attribution are now
`HOUSE_`-prefixed, so the compiler finds every consumer and no interpolated
surface can silently keep the old wording. This matters because
`streamlit_app/pages/4_About_and_Methodology.py` interpolates them **live** into
the methodology tables a CDE reads — which is how D4 stayed invisible.

`HOUSE_UNRELATED_ENTITIES_MIN_PCT`, `HOUSE_TRACK_RECORD_DEPLOYMENT_MIN`,
`HOUSE_TOP_TIER_AGGREGATE_MIN`, `HOUSE_TOP_TIER_SECTION_MIN`,
`HOUSE_SPECIAL_TARGETING_TRIGGER_PCT`, `HOUSE_SPECIAL_TARGETING_MAX`,
`HOUSE_PRODUCT_FLEXIBILITY_BELOW_MARKET_PCT`,
`HOUSE_PRODUCT_FLEXIBILITY_MIN_INDICIA`.

**No deprecated aliases**, because the reachability check came back negative:
none of the eight is in `nmtcapp/__init__`'s `__all__`, and
`benchmark_thresholds` is named nowhere in `docs/`, `mkdocs.yml` or `README.md`.

**Re-derived, and deliberately NOT renamed:** eight further SECTION A constants
are house figures by this package's own admission — the sub-score maximums
`PRODUCT_FLEXIBILITY_MAX`, `PIPELINE_CREDIBILITY_MAX`,
`TRACK_RECORD_STRENGTH_MAX`, `TRACK_RECORD_ALIGNMENT_MAX`, `HIGHER_DISTRESS_MAX`,
`DEEP_DISTRESS_MAX`, `COMMUNITY_OUTCOMES_QUALITY_MAX`,
`COMMUNITY_ACCOUNTABILITY_MAX`. They weight **real** Fund criteria and every
surface rendering them already carries the sub-score disclosure, so no false
wording hides behind them. Prefixing them is 1.2.3, as a decision rather than an
oversight.

### Added

- **`TRACK_RECORD_TO_PROJECTION_MIN = 0.90`** — the Fund's *other* 90%, added so
  it stops being confused with the house one. It shares a value with
  `HOUSE_TRACK_RECORD_DEPLOYMENT_MIN` and means something else, and the two now
  render in the same sentence five clauses apart. Pinned to the rendered string.
- **Non-metro provenance established.** The About page shipped a note saying
  "whether the non-metro commitment is QLICI- or QEI-denominated has not been
  checked". The NOAA states it expressly, **on QLICIs**: "at least 20 percent of
  their QLICIs (as measured by dollar amount) in Non-Metropolitan counties", and
  the Rural CDE definition at "at least 50 percent". Recorded at the constants.

**D4 — two surfaces round 1 never listed, found in round 2.** Its true count is
**six**, not four. Both were invisible to the gate for the same reason: they
name no authority token, the blind spot that let
`docs/reference/methodology.md:42` survive the release opened to sweep its
siblings, one detector further out.

- `streamlit_app/pages/2_Win_Alignment_Scorer.py` rendered **"Top Tier gate:
  95+ aggregate AND 45+ in each section"** directly beneath **"Highly Qualified
  gate: 85+ ..."**, in the same weight and the same shape. A CDE read a matched
  pair of CDFI Fund gates; only the first one was.
- `nmtcapp/intelligence/win_probability.py` ended its Top Tier explanation
  **"High probability of Phase 2 advancement; award may approach the maximum
  requested"** — an award prediction, resting on an invented gate, in a package
  that disclaims predicting selection on every other surface. It renders in
  `WinProbabilityScore.summary()`, a **pinned** surface, so unlike the other
  five D4 sites this one was reaching CDEs through the scored output rather
  than only through the methodology tables.

### Changed — the gate itself

**X1-EXCEPT gained a second limb, because round 2 broke the first one by
accident.** Rewriting six defect surfaces into disclosures produced strings that
*disclaim* this tool's threshold and *quote* the Fund's real one in the same
breath — and adding the words "publishes no" to two Streamlit blobs silently
exempted blobs that had been **adjudicated the release before**. A token list
could not keep up, so the rule is general: **a string that cites a document
location — a page, a question number, a statute section, a Part/Step, a Federal
Register cite — is asserting what that document says, and is reviewable however
much disclaiming surrounds it.** Measured before adopting: 8 strings move from
exempt to adjudicated, and all 8 are Fund quotations.

**`AUTHORITIES` gained the two tier names, and they earned their place by
finding something.** "Highly Qualified" is the CDFI Fund's **own name for its
own gate**, so a sentence stating a bar "required for Highly Qualified status"
attributes that bar to the Fund as surely as one saying so in words. "Top Tier"
earns it for the opposite reason: it is this package's **invented** tier, and
stating cut points for it is a provenance claim by omission. Measured before
adopting: 9 further strings become adjudicated, all nine genuine statements of
the gating thresholds — and the widening is what surfaced the two unlisted D4
sites above.

### Proofs

- **`EXPECTED_DEFECTS` 6 → 0**, all 20 DEFECT entries reclassified: CITED where
  the corrected text quotes a document and page, HOUSE where the number is this
  tool's own. **Zero is not a weaker pin than six** — the assertion is equality,
  so a seventh defect fails at 0 exactly as an eighth would have failed at 6.
  Proved by planting a `D7` row: `1 == 0` failed as intended.
- **Round 1's planted-defect proof re-run against the rewritten allowlist**, on
  the exact tabular row that once passed green — `| Planted Criterion | 5 | 60%+
  of QLICIs in planted areas |`, which the gate had classified as a *header* —
  plus a planted prose attribution. Both caught. A gate whose allowlist has been
  rewritten is a gate that has not been proven since.
- **Rendered baseline byte-unchanged**, all four formats. None of the six
  sentences renders on a packaged deliverable fixture, so this is the expected
  result and any movement would have been collateral damage.
- Allowlist: 56 → 76 entries; 24 dropped as dead, 44 added.
- Swept-constant census 158 → 160: `TRACK_RECORD_TO_PROJECTION_MIN` and its
  render-text constant. The eight renames are net-zero.

### Known, and NOT covered by this release

- **The below-market limb of Product Flexibility is still in the scoring
  arithmetic.** `win_probability.py:435` divides a QEI-weighted portfolio share
  by a per-loan rate-discount depth. That is dimensionally meaningless and no
  label makes it sensible. It is **disclosed** on every surface and **not
  removed**, because removing it moves scored figures and the rendered baseline.
  1.2.3, behind a written methodology.
- **The Special Targeting sub-score is still scored**, for the same reason. Only
  the Fund attribution is withdrawn.
- **The readiness score is a house heuristic carrying a limb its own author
  calls meaningless.** After this release the docs say so plainly — but a CDE
  deciding whether to file should read the Product Flexibility disclosure as
  what it is: this tool cannot answer Question 15, and a high sub-score there is
  not evidence of a strong Q15 answer.
- **What the gate still cannot see.** It scans string literals in `nmtcapp/`,
  `streamlit_app/` and `docs/**/*.md`. It does **not** see: `README.md`,
  `CHANGELOG.md`, `CITATION.cff`, docstrings surfaced through `help()`, the
  Excel/Word/PDF renderers' non-literal composition, or any claim assembled from
  fragments at runtime. `nmtc_calc_adapter.py:16`'s docstring — round 1 recorded
  it as reaching developers rather than CDEs — **that reasoning holds**: it is
  not published to the docs site (mkdocs runs no mkdocstrings) and is not
  rendered into any deliverable. Reported, not acted on.

---

## [1.2.2 — round 1 of 2]

**Gate only. No rendered wording changed, and the six false Fund attributions
this round ruled are still live on PyPI and on the published docs site.**

1.2.2 was scoped to close two claims that credit the CDFI Fund with thresholds
it does not state. The brief instructed: rule every threshold against the
primary source, and **if more than two turn up, stop and report before
fixing**. Seven turned up. This round therefore ships the gate that enumerates
them, so the fix round is scoped off a machine-readable list rather than off
anyone's hand-count.

### The primary source, retrieved rather than relayed

The CY 2024-2025 NMTC Program Review Process (7pp) was downloaded and
text-extracted locally, not fetched through a summarising model. Both readings
the brief rested on are **confirmed verbatim** — p.6 Part II.A.1 for Question
15, p.7 Part II.B.2 for Question 23. `Treas. Reg. §1.45D-1(c)(5)(i)` was
verified against eCFR: "substantially all" is at least 85 percent, reduced to
75 in the seventh year.

### Added

- **`tests/test_fund_attribution_source.py`** — a source-side attribution gate
  over `docs/**/*.md`, the Streamlit markdown-in-Python tables, and every
  string literal in `nmtcapp/` and `streamlit_app/`. It exists because the
  rendered-corpus gate cannot see a claim that fires on no fixture, and
  **neither sentence 1.2.2 was opened to close renders on any packaged
  fixture** — so neither the invariance gate, the attribution gate, nor the D1
  baseline had ever seen either one.
  - Two detectors. The tabular one matters: `docs/reference/methodology.md:42`
    contains no authority token at all, so a detector keyed on "CDFI Fund"
    misses the exact line this release was opened for.
  - f-strings are reconstructed before matching. `recommendations.py:326`
    splits its authority and its bar across different AST nodes and is
    invisible without this.
  - Fails closed separately on each half. `docs/` is absent from the sdist
    (`MANIFEST.in: prune docs`), so `mkdocs.yml` is the checkout marker:
    deleting `docs/` from a checkout fails **three** tests; an unpacked sdist
    skips two and passes.
- **`tests/fund_attribution_allowlist.txt`** — 56 entries, every one ruled
  against the retrieved primary source with the page or question it was read
  from. Six outstanding defects are tagged `D1`–`D6` and pinned.

### Fixed

- **`nmtcapp/data/benchmark_thresholds.py` declared its own first half "CDFI
  Fund Published Thresholds"** and "the explicit values the CDFI Fund uses to
  evaluate applications". That was false of at least four constants in it and
  was the provenance claim standing behind five of the seven defects.
  Comment-only; no value changed, no rendered output moved.
- **`tests/test_qlici_basis.py`** — the second walk loop asserted only
  `not hits`, which a walk over zero files satisfies. Its sibling has carried
  `scanned > 40` since 1.2.1. Added.

### Known defects, ruled and NOT fixed

| Tag | Claim | Surfaces |
|---|---|---|
| D1 | Product Flexibility "50%+ below-market OR 5+ indicia" — the 50% is the depth of the rate discount on one loan, not a portfolio share; equity and equity-equivalent are omitted; the share is QEI-weighted against a QLICI commitment | 6 |
| D2 | "90%+ deployment rate" — the Fund's 90% is a track-record-to-projection ratio, not a deployment rate | 3 |
| D3 | Unrelated Entities "90%" — the Fund publishes no percentage; the reg says 85% | 4 |
| D4 | "Top Tier" 95/45 rendered as a Fund gate — the Fund publishes one gate and nothing above it | 4 |
| D5 | Special Targeting "5 bonus points" — absent from the Review Process; the citation names a real section that lacks the claim | 2 |
| D6 | "CDFI Fund expects near-100% eligibility" — uncited; weakest of the six | 1 |

D2, D4 and D5 were not known to exist before this sweep. Every one of the six
was found on at least one surface no prior round had listed.

**Not established:** `SPECIAL_TARGETING_BONUS_PCT` and the Special Targeting
categories themselves. Neither the CY 2024-2025 Application nor the NOAA has
been retrieved; both are prerequisites for the fix round.

---

## [1.2.1] — 2026-08-15

Patch release. The financial tables, the shipped inputs, and a gate that could
not fail. No public API changes.

1.2.0's final audit returned **ship, not clean** — every remaining defect was
also present in 1.1.5 and not worsened by 1.2.0. This release is those defects,
plus six more found by running the published wheel from a clean venv after the
tag landed, plus what recomputing every derived figure in Appendix A and
Section D from the CDE's own inputs turned up.

> ### Two things that had survived three passes unestablished, now established
>
> **The attribution allowlist's 25-line diff has been audited.** It had never
> been. Every claim in it checks out against primary sources rather than
> against the previous round's note:
>
> - The two `CITED` rows were rewritten from "column headers 14 and 15" to
>   "columns O and P". BOTH descriptions are accurate — 14 and 15 are the
>   0-based positional indices the loader binds, O and P are the spreadsheet
>   letters — but a reader who opened the workbook at "column 14" would land on
>   N. **Verified by opening `NMTC_LIC_Eligibility_2016_2020.xlsb` directly**:
>   the NOTES sheet reads `Column O. Severe Distress` and `Column P. Deep
>   Distress`, and the criterion strings the rows quote carry the workbook's
>   own criteria exactly — every threshold, operator and separator.
>
>   **"Byte-identical" was the wrong word and is corrected here**, in a bullet
>   whose subject is fidelity. Read off the `.xlsb` the workbook's NOTES sheet
>   holds `Severe distress=LIC AND (Poverty>30%; MFI<=60%;Unemployment>=1.5)`;
>   the document renders `Severe distress = LIC AND (Poverty>30%; MFI<=60%;
>   Unemployment>=1.5)` — **three whitespace insertions**, around the `=` and
>   after the second semicolon, and three more in the Deep Distress line. The
>   substance is exactly right and no criterion, threshold or operator differs.
>   The claim about the substance was true; the claim about the bytes was not.
>   The rendered methodology note still introduces both lines with the word
>   *"verbatim"*, which has the same problem — recorded under **Known and left
>   alone** rather than changed here, because the fix moves a rendered line and
>   a pinned constant and this release's rendered diff is reserved for FIX-3. The amendment is correct and it is an improvement.
> - The corresponding docs page (`docs/reference/data-sources.md`) carries the
>   same correction, as a table keyed by letter. `gh-pages` still needs a
>   manual `mkdocs gh-deploy`.
> - The two new `HOUSE` rows and the new `PLACEHO` row were each checked
>   against the rendered document: the credit-price/fee-rate disclaimer renders
>   and does disclaim, the statutory 39% beside it carries its IRC §45D(a)(2)
>   citation inline, and the Section E clause renders inside a
>   `[CDE TO COMPLETE]` block.
>
> **A standing portfolio claim was backwards, and is corrected here.**
> `nmtc-mapper` **does** pin the CDFI Fund workbook's shape:
> `ELIGIBILITY_XLSB_COLUMN_COUNT = 16`, nine exact header strings at indices
> 0, 1, 2, 3, 5, 7, 13, 14 and 15, and `_validate_xlsb_header` raising
> `EligibilitySchemaError` with no bypass. **Verified by executing the guard**:
> it fires on a wrong header string and on a wrong column count.
>
> ### Found and left alone (FIX-2), with the evidence
>
> - **The shipped `pipeline_sample_strong.csv` fails its own eligibility
>   check.** Parked by the re-audit as a claim; now established by running the
>   real enrichment against the live CDFI Fund table (85,395 tracts):
>   `check_eligibility(...).passed is False`, on **PRJ-S012** (tract
>   26163515700, Detroit), **PRJ-S013** (18097353300, Indianapolis) and
>   **PRJ-S015** (29510118600, St. Louis) — three of twenty projects in tracts
>   that do not qualify as Low-Income Communities. Note it PASSES on the
>   unenriched path, with warnings, because eligibility is unknown there rather
>   than negative. Not fixed here: changing a shipped sample's tracts is an
>   input change, and choosing replacements is Jay's call.
> - **`styles.SECTION_META` is dead data and has already drifted.** Read by
>   nothing repo-wide. Its `max_words` values duplicate each section class's
>   `word_limit`, and the unit is wrong — the application enforces CHARACTERS.
>   Its `"E"` title now disagrees with `SectionEPriorAwards.title`. Filed
>   `KNOWN` in the pin registry rather than deleted: removing a public name is
>   not a patch-release change.
> - Other duplicated-list instances found by the G-5 sweep and NOT fixed, all
>   outside this pass's scope: the win-probability sub-score keys and nine
>   maxima retyped as magic integers in `streamlit_app/pages/
>   2_Win_Alignment_Scorer.py` (fail-silent through `.get(k, 0)`);
>   `upload_handler._CDE_FIELD_MAP` against the shipped `.xlsx`, whose parser
>   `continue`s past a drifted label so a scoring attribute silently never
>   arrives; `_BOOL_FIELDS` and the int/float key subsets hand-derived from
>   that map; `streamlit_app/utils._IDENTITY_KEYS` as a denylist, which
>   defaults a new key to "scoring attribute"; `excel_builder`'s retyped
>   currency-column list and distress labels; `markdown_builder`'s table of
>   contents against the headings it emits (already divergent, and its anchors
>   do not match the generated slugs); and `utils.TIER_COLORS`, whose keys
>   match no tier the model has produced since the tier vocabulary changed.
>
> **This package pins nothing about that file.** Its only reference to the
> workbook's structure is a comment. So the flagship is protected transitively
> — a re-published file with a changed layout fails inside the dependency
> before any verdict reaches an application — but the criterion TEXT this
> package quotes into the filing (`renderers/_methodology`) is a hand-typed
> copy of the workbook's NOTES sheet, pinned as a `QUOTE:` row against the
> rendered document and against nothing upstream. **The dependency guards the
> file; the flagship quotes it.** Recorded that way rather than the other way
> round, which is how the portfolio has described it for three rounds.

### The constant gate (new)

**Every published constant is now pinned to the string it prints.**
`tests/test_invariant_output.py` collapses every digit run to `N` before it
intersects, which is what makes invariance detectable at all — without it every
dollar figure varies per scenario and nothing is invariant. THE MASK IS CORRECT
AND WAS NOT WEAKENED. But it necessarily erases every constant the document
prints, so that gate was structurally blind to all of them. Measured on the
1.2.0 tree by mutating the rendered 85%/20% commitment to 55%/5%:

```
[baseline 85%/20%]  invariant=207  UNALLOWED=0  DEAD=0
[mutated  55%/ 5%]  invariant=207  UNALLOWED=0  DEAD=0
```

`tests/pinned_constants.txt` + `tests/test_pinned_constants.py` close it. Each
row asserts a literal string against a rendered artifact, carries a source (or
says HOUSE, and the rendered text must then say so too), and fails closed: an
empty registry, a stale pin, a missing source and an unadjudicated constant all
error. A coverage test sweeps `nmtcapp/data/` and requires every constant any
other module reads to be pinned or waived with a reason.

Verified by mutating each pinned constant one at a time: **17 mutations, 17
caught.** The invariant gate stayed green on 16 of the 17.

**Five constants were duplicated as display literals** and are now interpolated,
because a pin over a literal pins the typing rather than the value:

- `win_probability` printed "the 40-point minimum" and "the 85-point minimum"
  while gating on `HIGHLY_QUALIFIED_SECTION_MIN` / `_AGGREGATE_MIN`. Moving
  either constant would have changed which applications were gated out while
  the printed explanation named the old bar.
- `excel_builder.weight_map` hardcoded the readiness weights under keys
  (`eligibility`, `validation`) that do not match `ReadinessScore`'s component
  keys (`eligibility_quality`, `validation_pass_rate`), so `.get(comp, 0)`
  returned **0** for both. **The workbook printed Eligibility Quality 0.0% and
  Validation Pass Rate 0.0%, a Weight column summing to 65%, and two components
  declared weightless** — against a methodology appendix in the same package
  stating 25% and 10%. Found by recomputation, not by any audit.
- `section_a_business` typed the >=75% band; `data/schema.py` owns it.
- The methodology appendix was three hand-typed copies (Word, PDF, markdown)
  whose figures were all literals and which disagreed with each other about the
  names of the readiness components. It is now composed once in
  `renderers/_methodology` from `nmtcapp/data/`.
- `tables/pipeline_table` kept module-local copies of the credit price, credit
  rate and CDE fee rate, so Appendix A and Section D computed the same figures
  from two independent copies of the same three numbers.

`DEEP_DISTRESS_MIN_PCT` was **assigned twice on consecutive lines**; the mutation
harness found it when changing the first assignment moved nothing.

### Fixed — financial tables

- **Appendix A printed five invented columns as data.** The CY 2024-2025 NMTC
  Allocation Application was retrieved and read: the Fund's per-project pipeline
  attachment is **Table A5: Proposed Transactions** (Exhibit A, pp. 82-84), and a
  full-text search of all 142 pages returns **zero** occurrences of "QLICI B",
  "Senior Debt", "Subordinate Debt", "Annual Operating Budget" and "Investor
  Equity". The Fund collects one QLICI total (row h) and defines no tranches.
  So the five are **deleted**, not bracketed as `[CDE TO COMPLETE]`: bracketing
  preserves a form shape, and this one is not the Fund's. The CDE's own
  `qlici_amount` is printed whole as "Total QLICI ($)". The module docstring's
  claim to "mirror CDFI Fund CY2025 Excel template format" went with them.
- **A $15.15MM contradiction inside one document, which `check_consistency`
  passed.** Section D took nmtc-calc's leverage loan (the residual of QEI less
  investor equity); Appendix A sized it at a flat 80% of QEI from a module-local
  constant. On the shipped 20-project sample: Appendix A $98,000,000, Section D
  $82,846,750. Both now use the identity that is true of the structure the
  document describes — leverage + equity = QEI.
- **The two branches of `nmtc_calc_adapter` disagreed with each other**, so a
  user without nmtc-calc installed got a different Section D. `_compute_fallback`
  sized leverage at 80% of QEI where the library returns QEI less equity, and
  returned `avg_leverage_ratio` as a *fraction of QEI* (0.80) where the library
  returns leverage/**equity** (~2.09x) — one key, two incompatible quantities,
  a factor of 2.6 apart. Both branches now model the same structure.
- **`check_consistency` gained a cross-surface arithmetic check.** Any figure the
  document prints in more than one place must be one figure. The shared-figure
  list is derived by calling the renderers, not hand-written. Proven to fail:
  reintroducing the flat-80% leverage produces
  `Total leverage loans disagrees between surfaces of the same document:
  Appendix A (per-project total) $98,000,000; Section D (deal economics)
  $82,846,750 (difference $15,153,250)`.
- **"Net Subsidy to QALICBs" overstated by ~3.3x** — it was QEI minus CDE fees,
  97.5% of QEI, while the term of art means the QALICB's benefit net of the
  leverage loan it repays. **No replacement formula was substituted**: the
  CY 2024-2025 Application never uses the phrase (zero occurrences in 142
  pages), and the closest federal figure is an observation rather than a
  definition — GAO-10-334 reports that eight case-study CDEs "generally agreed
  that it is reasonable to expect that the CDE will leave about 50 percent to
  65 percent of the amount of tax credits investors can claim in QALICBs after
  the 7-year tax credit period". The row is renamed **"QEI Less CDE Fees ($)"**
  and says on its face that it is not the retained benefit. The published
  `total_net_subsidy` dict key is unchanged: this is a patch.
- **The Fund's Deep-only 20% bar rendered above a combined deep+severe figure.**
  Deep-only was computed on every run and reported nowhere. Section B now
  reports deep-only, severe-only and combined as separate rows, and the
  commitment row states that the 85% and 20% bars have different bases.
- **Cell formatting now reads the column, not the magnitude.** Every renderer
  decided currency by `value > 1000`, which is too eager (a non-currency float
  takes a dollar sign) and too timid (a share stored as a fraction is under the
  threshold, so Word and PDF printed "0.33" for 32.8% and Excel rendered it
  "0"). `renderers/_cell_format` formats by what the header declares. Appendix
  C's share is a float again, with a real `pct_cols` entry — it sorts and sums
  in the workbook, which 1.2.0 traded away as a stated cost.
- **Five of the six Excel sheets had stale format configs** — twenty column
  names that do not exist in the tables they format, not just the geographic
  sheet. An unmatched name silently formats nothing. `_write_df_to_sheet` now
  raises on a name it cannot find.
- The Excel Summary Dashboard showed a readiness Weight column with **no
  disclosure of any kind** — the only one of the four artifacts to print the
  weighting without saying whose it was.

### Fixed — citations and provenance

- **The distress-definitions citation was 0-based.** It read "columns 14 and 15";
  the Fund's own NOTES sheet labels them **"Column O. Severe Distress"** and
  **"Column P. Deep Distress"**. Verified by opening
  `NMTC_LIC_Eligibility_2016_2020.xlsb`. A reader checking columns 14 and 15
  would land on N and O. Corrected in the rendered methodology appendix, in
  `tests/attribution_allowlist.txt`, and on the published docs page
  `docs/reference/data-sources.md`. **The docs fix does not reach `gh-pages`
  without a manual `mkdocs gh-deploy`.**
- The statutory **39% credit rate** was the one deal-economics figure with no
  attribution anywhere in the document; the methodology note now states it and
  cites IRC §45D(a)(2).
- **`Native Area` is the CDE's own declaration** and every surface now says so.
  Traced from the rendered `Native Area: 10%` back to the `native_area` CSV
  column: it is not read from nmtc-mapper (which dropped `is_nmtc_native_area`
  at 0.5.0), not defaulted and not inferred. The CDFI Fund publishes no
  tract-keyed NMTC Native Areas resource — the four classes are Census AIANNH
  geographies whose GEOIDs cannot nest into `SSCCCTTTTTT`, and the determination
  is a spatial intersection against the CIMS map. Special Targeting scores it,
  so a wrong figure here is a scored figure.

### Fixed — the CLI summary block

Read the same way as the documents, which is where `Native Area` had been
sitting in plain sight for the whole cycle:

- The `(✗ target)` tick cited `TARGET_DISTRESS_THRESHOLDS`' 0.75 — a value
  `data/schema.py` labels a HOUSE HEURISTIC in capitals. Every rendered document
  got that disclosure in 1.2.0; this block did not.
- `Non-LIC` rolls unverified projects in with ineligible ones, so it is an
  **upper** bound while the distress shares beside it are lower bounds. It now
  says so.
- `Eligible` is a share of project count while everything under Distress
  Concentration is a share of QEI. Two denominators under one heading, neither
  stated; both labels now state their own.

### Fixed — shipped inputs and packaging

- **`3500 Troost Ave, Kansas City, KS` was wrong data, not a geocoder gap.**
  Troost Avenue is a Kansas City, **Missouri** street. The Census geocoder
  resolves the address to MO 64109, tract 29095017800, and refuses it when the
  state is given as KS — which is why a wrong-state row surfaced as "could not
  be verified". Corrected to MO in `pipeline_sample_strong.csv` and
  `Pipeline.sample()`, with the tract, because a Kansas GEOID on a Missouri row
  fails `consistency_check`'s own state-FIPS test.
- **`2800 Freedom Dr, Charlotte, NC` was a geocoder limitation.** Freedom Drive
  is real and 2700, 2801, 2810 and 2900 all resolve; only that exact even number
  is absent from the Census TIGER address ranges. Nudged to 2810.
- **`nmtcapp analyze` exit code, ruled on explicitly.** It stays 0 on a failed
  check — `analyze` is a report, not a gate, and refusing to print a report
  about a pipeline with problems is the opposite of useful — but the failure is
  now named on stderr with the rule stated, `--strict` exits non-zero, and the
  `--help` text says what the exit code means. The library and notebook paths
  behave the same way and return `ValidationResult.passed` for the caller.
- **The docs sample-output hook failed open.** Without the output extras it
  produced two of four formats and logged success under a `--strict` build,
  while `docs/workflow/output-formats.md` told the reader all four are generated
  on every build. It now raises. Demonstrated: the same partial toolchain that
  used to build green now exits 1 with
  `sample output is missing 2 of 4 formats: pdf, word`.
- **`[docs]` extra added.** `pip install -e ".[docs]"` emitted
  `WARNING: ... does not provide the extra 'docs'` and silently installed only
  the core; nothing anywhere pinned the docs toolchain.
- **CI builds the docs on every pull request** (`--strict`). It does not deploy:
  publishing to `gh-pages` is still a manual `mkdocs gh-deploy`, and that is
  stated in both contributing guides.
- **Refusal messages resolve their paths at runtime.** They named
  `nmtcapp/templates/...` as though the reader were in a git checkout. They now
  lead with `nmtcapp init <dir>` and give the resolved packaged path. The
  sample-identity guard itself is untouched and was re-verified: all three
  refusal cases fire, name which field matched, and near-misses still pass.

### Fixed — the gate around the fixes, which was narrower than this file said

A hostile audit of the paragraphs above found the fixes themselves correct and
the gate built around them incomplete. Three blockers, all closed here.

**The release pipeline could not ship this artifact.** `MANIFEST.in` is
`prune docs`, `release.yml` runs the suite from inside the tarball, and two
tests read files the tarball does not carry. Reproduced by building the sdist
from a pristine clone and running `release.yml`'s exact invocation:

```
2 failed, 931 passed, 4 skipped, 1 deselected     PYTEST EXIT CODE: 1
FAILED test_docs_hook_raises_when_a_configured_format_is_missing
FAILED test_every_consumed_constant_is_pinned_or_waived
```

CI was green throughout, because CI runs from a checkout. A tag on that
artifact would have failed the release job with nothing on PyPI — the Aug 6
failure mode by a different road. Both now skip explicitly, each with its own
written reason, mirroring `test_no_committed_generated_artifacts.py`. Not a
`try/except`: a skip is counted, and `FLOOR` subtracts skips from the executed
total, so a skip that starts firing shows up as a smaller number rather than as
green. After the fix: **943 passed, 11 skipped, exit code 0.**

The second failure was hiding a worse one. `_consumed()` walked
`nmtcapp/` with `os.walk`, which yields nothing — silently, without error — for
a directory that does not exist. In the sdist that made every constant look
unconsumed, so the sweep would have reported success having adjudicated none of
them. It failed only because `_module_constants()` opened `schema.py` first and
raised, an accident of ordering standing in for a guard. The roots now raise.

**The constant gate did not cover the class it was built for.** Three mutations,
none of them this release's, all survived with 937 green:

| Mutation | Before | After |
|---|---|---|
| `distress_table._ELIGIBILITY_SOURCE`: ACS 2016–2020 → 2011–2015 | 937 passed | **fails** |
| `styles.DISTRESS_DISPLAY`: swap the `deep` and `severe` labels | 937 passed | **fails** |
| `recommendations.py`: hardcoded federal 85% → 55% | 937 passed | **fails** |

The middle one is the reason the gate's scope changed. It leaves Section B's
narrative share correct — that reads the `distress_level` KEY — and relabels
every project in Appendices A, B and D, which read the LABEL. Reproduced on a
five-project fixture: **the narrative says 19.4% in Deep Distress and the
attachment's Deep rows sum to 47.2%**, in one filing, against a 20% federal bar.
Every gate stayed green: invariance masks digits and these strings have none,
attribution normalises digits, the cross-surface check compares five dollar
figures, and the pin registry had never considered a label dict.

It got through because **a key-to-printed-word mapping had never been a
candidate for pinning** — not because anybody skipped it. So the sweep no longer
asks which directory a constant lives in. It asks the artifact: *does any string
this constant holds appear in the rendered document?* A constant whose strings
appear must be pinned or waived by hand. A constant whose strings do not is
adjudicated by the fixture, on every run, and needs no written waiver — which
matters, because a hand-written "this does not render" is exactly the claim that
goes stale silently.

Widening `DATA_MODULES` to every module that renders was measured first and
rejected: 97 constants would each have needed a row, most saying "this is a
colour". The rendered-string sweep demands **19**, and 293 constants are swept
where 49 were (238 as this release shipped; restated at 1.6.2, at 1.6.4,
in the 1.6.4 fix round, at 1.7.0, twice at 1.7.1 and at 1.7.2 — the count is gate-asserted against the current tree, see those
entries). *(208 at 1.4.0; 1.5.0's `renderers/_round_provenance` adds the
round label, its status, the re-check list and the pinned-document facts; 1.5.2
adds `readiness_score._COMPONENT_BASIS`, the withdrawal note's per-component
basis labels, pinned on `markdown` and `cli_summary`. The 1.5.2 AUDIT ROUND
adds two more, both in `readiness_score` and both created by F1's second axis:
`_FUND_SCORED` and `_HOUSE_ONLY`, the two classes the deduction table is now
partitioned by. 1.5.3 adds two, both in `readiness_score`:
`NOTE_PROSE_WIDTH`, the single column every fixed-width rendering of the
withdrawal note is laid out to, and `_CONTINUATION_INDENT`, the column the
FUND: and BASIS: continuations share. 1.5.5 adds two, both in the new
`core/application_round`: `ROUND_UNSPECIFIED_VALUE` and
`ROUND_UNSPECIFIED_STANDALONE`, the two disclosures that render where the
`"CY2025"` default used to name a round the Fund has never run. Both are
WAIVED rather than pinned, because they render only when the CDE supplied no
round and every fixture in this suite supplies one; the waiver names
`tests/test_application_round.py::TestRenderedSurfaces`, which renders a
document from an Application with no round and asserts both strings against
it. 1.6.0 adds one, `upload_handler.CDE_PROFILE_COLUMNS_FOR_REQUIRED_FIELD`,
the map from each `REQUIRED_CDE_FIELDS` entry to the CDE Profile columns that
supply it. WAIVED rather than pinned: it holds INPUT-template column headers,
not output text, and `tests/test_cde_paths_agree.py` already asserts every
label in it against row 3 of both shipped workbooks — a stronger check than a
pin on a copy of itself. The same release NARROWS
`readiness_score._COMPONENT_BASIS` from `markdown,cli_summary` to
`cli_summary`, because T2 moved the deduction table off the generated
documents; the pin follows the claim rather than being relaxed to stay green.)*

> **Remeasured in 1.3.0, and again in FIX-2, and again in 1.4.0.** This
> sentence read **160** when 1.2.2 shipped, **183** at `ff49064` and **203**
> at `56573c0`, each true of its own tree. 1.4.0's five are
> `renderers/_question_22`'s constants, three of which are waived on the
> ground that they reach the CLI summary and the Streamlit Geographic tab
> rather than any of the six document renderers.
> `test_the_changelogs_sweep_figures_match_the_tree` asserts the figure against
> the tree *under test*, not against the tree the paragraph was written on, so
> a release that adds a constant to a swept module makes the sentence false and
> fails the gate — which is what happened here, twice, on purpose. 1.3.0 added
> nine (`renderers/_question_25`, eight, and `_cell_format.NOT_SUPPLIED_INPUT`)
> and FIX-2 adds ten more: eight in the new `renderers/_frame_geometry` and two
> in `renderers/_sheet_geometry` (`DEFAULT_ROW_HEIGHT`, `DEFAULT_FONT_SIZE`).
> **1.3.1 adds ten more and the gate went red on the old figure, which is the
> whole point of it:** four in `renderers/_frame_geometry` (`FOOTER_RULE_INCHES`,
> `FOOTER_TEXT_BASELINE_INCHES`, `CHROME_TEXT_BASELINES_PTS`,
> `CHROME_BASELINE_TOLERANCE_PTS` — G6), three in `tables/distress_table`
> (`LIC_ROW_LABEL`, `NATIVE_AREA_ROW_LABEL`, `HMR_ROW_LABEL` — F2), two in
> `core/application` (`OUTPUT_EXTRA`, `OUTPUT_EXTRA_INSTALL` — F4) and one in
> `renderers/_disclosure` (`LIST_PREVIEW_LIMIT` — F1).
> The figure is a property of the tree and is remeasured with it; the
> paragraph's subject, that the sweep is derived rather than hand-listed, is
> unchanged.

> **Corrected in FIX-2 (G-1).** This paragraph shipped saying **133**, and three
> sites in `tests/test_pinned_constants.py` said the same. All four figures were
> measured on `324e9cd` — the artifact the hostile audit rejected — and carried
> forward without being remeasured; the branch head held 149. The same round's
> other published scope figures were wrong the same way: *outside `data/`* read
> 77 and was 93, *with `streamlit_app/`* read 108 and was 124, *`FMT_*`* read 8
> and was 7, and the distress-label pin count read twelve and was nine. A
> hand-typed count inside a gate is a claim like any other, and none of these
> could fail. Every scope figure is now derived by `_sweep_census()` on the tree
> under test, the module's prose may state none of them (a structural guard
> fails on the claim shape, not on the digit), and
> `test_the_changelogs_sweep_figures_match_the_tree` fails this very sentence if
> it drifts from the tree again.

Two structural holes closed with it: the consumer scan now includes
`streamlit_app/`, and a subscripted pin adjudicates **one** key — through
1.2.1-rc it stripped the subscript, so pinning `NMTC_PROGRAM_CONSTRAINTS
[credit_rate]` silently adjudicated every other key including any added later.

A seventh surface (`RecommendationSet.summary()`, reachable through the public
`app.recommendations()`) and an eighth (`excel_cell_formats`) are now gated. The
second is not text: openpyxl returns `6000000` whether the cell prints
`$6,000,000` or `600000000.0%`, so every `FMT_*` number format was
invisible to every text-based gate. They are now pinned to the column they
format.

Five pin rows named modules the package does not have (`_statute.`,
`_workbook.`) — prose labels for quotations, which no sweep could ever match,
sitting outside the derivation while looking like they were inside it. They now
carry a `QUOTE:` prefix and a test fails on any name with no constant behind it.

**`check_consistency` passed vacuously, in shipped code.** Forcing
`_shared_figures` to return `{}` produced `issues == []` and `passed == True`.
The non-empty guard existed only in the test file. In a CDE's hands there is no
test file. It is now in the validator — and not as a numeric floor: a floor of
4 against 5 pairs lets one drop silently, and re-deriving it from today's count
is how a floor stops being evidence. The check is set equality against the
declared groups, and the declared set is itself derived — every currency column
`pipeline_table` publishes and every dollar row Section D renders must be
compared or excused with a reason.

A missing column now raises instead of hitting a `continue`; that fail-silent
filter is the same shape that cost Word a column below. And the docstring
claiming the pairs were "DERIVED FROM THE RENDERERS, NOT HAND-LISTED" was true
of the values and false of the map — corrected, with the coverage genuinely
derived. `pipeline_table.CURRENCY_COLUMNS` was declared in 1.2.1 saying it
existed "so a column rename cannot silently drop a figure out of the check", and
was then imported by nobody while this module retyped the same names; it is now
read.

The check also compared five dollar figures between two surfaces while its
docstring promised "any figure printed in more than one place". **Total QEI is
printed in Appendices A, C and D as well as Section D; Jobs Created in A and D.
None was compared.** Both are now, and the claim is narrowed to what the code
does with the remaining gap stated.

### Fixed — live text a CDE reads

- **Word's Appendix A silently dropped the Native Area column.** `word_builder`
  asked for `"NMTC Native Area (Y/N)"`; the table renders `"NMTC Native Area
  (CDE-declared, Y/N)"` — the heading 1.2.1 widened so every surface would say
  whose declaration the flag is. `[c for c in landscape_cols if c in
  full_df.columns]` dropped it without a word: **11 columns rendered where the
  comment claimed 12, and this file's "every surface now says so" was false for
  Word's Appendix A, which had stopped saying anything.** The filter is gone;
  an unmatched column raises.
- **The High Migration Rural sentence credited the CDE with a tool-corrected
  figure.** Section A read "Per the flags supplied in this CDE's own pipeline
  submission…" over a share the mapper had overwritten: the CDE declared 36.2%,
  `_prefer_determinate(False, True)` returned `False`, and the document filed
  12.6% as the CDE's own. **The mapper is right; the sentence was wrong about
  its own author** — the mirror image of the Native Area defect fixed in this
  same release. The two flags now carry separate attributions and the HMR
  clause says which authority governs. A sweep of the join that produces this
  defect — a field that is both a CDE-supplied column and adapter-assignable —
  returns exactly two, `is_high_migration_rural` and `is_opportunity_zone`, and
  is now a test rather than a one-off search.
- **A fabricated definition of a federal designation was deleted from live
  recommendation text, and this file did not mention it.** `recommendations.py`
  told a CDE which targeting category to pursue and named one as

  > Persistent Poverty Counties (100+ years at ≥20% poverty)

  **There is no federal designation measured over 100 years.** A Persistent
  Poverty County is measured over THREE DECADES — consecutive decennial
  censuses plus the current ACS — so the parenthetical was wrong by more than
  threefold, in a sentence advising a CDE where to source projects. A CDE
  reading it would look for a century of data that does not exist, or would
  repeat the definition in its own application.

  It was **deleted rather than corrected to 30**: this tool does not determine
  the designation, holds no county list, and cannot cite one, so substituting a
  number nobody here checked against a primary source would have relocated the
  defect rather than removed it. The sentence now points at the authority that
  publishes the list, which is what the CDE has to consult anyway.

  **Recorded here in FIX-2 (G-6).** The deletion shipped in 1.2.1 with a
  fifteen-line note in the source explaining exactly this, and no line at all
  in the release notes — so a CDE holding a 1.2.0 draft containing the
  fabricated definition was never told to remove it. If you have a draft
  generated before this release, delete that parenthetical from it.

- **`RecommendationSet.summary()` printed "below the 85% CDFI Fund threshold"
  from a hardcoded literal.** Every federal figure in `recommendations.py` is
  now interpolated — the 85% and 20% distress bars, the 40/85/45 gating points,
  the 70%/90% track-record bars, the DBC and unrelated-entity bars, and every
  section and sub-score denominator. The 90%/98% "competitive threshold" was
  neither federal nor sourced; it is this package's own winner-pattern band, and
  the sentence now says so.
- **The docs site still described withdrawn output.** `output-formats.md`
  listed "Net subsidy to QALICB" as a row the document contains; it is `QEI Less
  CDE Fees ($)`. `pipeline-analysis.md` carried the same phrase. The attribution
  and fabrication gates render artifacts into a temp directory and never look at
  `docs/`, exactly as they never looked at `examples/sample_output/`. Both pages
  fixed, and a scan of every `.md` page for claims this repository has already
  established to be wrong is now part of the suite. **`gh-pages` does not update
  until `mkdocs gh-deploy` is run by hand.**
- **Section E promised detail it did not have.** "…including states served,
  sectors financed, and outcomes achieved" printed directly above rows reading
  `States: N/A. Sectors: N/A.` Neither field is collected by the CDE profile
  scaffold, and outcomes are a placeholder two subsections below. The sentence
  now names only what the awards carry, and `N/A` — which reads as a value the
  CDE supplied — is replaced by an explicit not-collected marker.
- **`expected_units_built=None` rendered as "0 affordable units",** a supplied
  zero where nothing was supplied, on a field feeding a Community Outcomes
  measure. Same class as the `"Quarterly"` governance default removed in 1.2.0.
  Absent values now render as an em dash, matching the tri-state flags already
  used elsewhere; a real `0` still reads as `0`.
- **An invalid sector rendered as though it were a recognised one.** `retail`
  passed validation with a stderr warning nobody reads and printed as "Retail"
  in Appendix D beside seven Fund categories. **The list is a suggestion on the
  way in and a contract on the way out**: the project still loads — raising
  would reject pipelines that work today, and a patch release is not the place
  — and the rendered cell now marks the sector as unrecognised.

### Fixed — the registry and the bookkeeping

- **Three waivers were wrong by the registry's own definition.**
  `TOP_TIER_AGGREGATE_MIN` and `TOP_TIER_SECTION_MIN` were waived as rendering
  "only when a fixture reaches Top Tier", which waived the fixture rather than
  the constants. A second fixture now reaches the branch — and asserts it did —
  so both are pinned to the tier label they decide. `TARGET_SECTORS`' waiver
  admitted the constant reaches `cli_summary`; its reason is rewritten to what
  is actually true of it. The `DISTRESS_LEVELS` waiver identified its rendered
  twin and stopped there, which is a forwarding address rather than a waiver —
  and the twin was unpinned on every surface at the time. It now says what is
  pinned instead.
- **Thirteen allowlist entries were filed `SOURCED` over an internal defect ID,
  and five more over an assertion that no source exists.** Not one is a false
  statement. But `SOURCED` is the shelf a reviewer skims past assuming somebody
  can go and read the cited thing, and "1.2.1 B-3" is not readable outside this
  repository. Two categories added: `HOUSE` (this package set it, and the
  rendered line admits that) and `UNSOURCED` (no primary source exists, and here
  is the research establishing that) — the latter a *stronger* claim than a
  citation, because it asserts a negative somebody had to go and check.
- **Two pins passed incidentally.** `IRC §45D` appears inside the compliance-
  period and credit-rate sentences that are separately pinned, so the row could
  not fail on anything those two did not already catch; `/100 < 85)` is six
  characters of punctuation. Both are re-anchored to the sentence a CDE reads.
- **`FLOOR` derived itself from stale counts.** `release.yml` said `FLOOR=440`
  from "collected 896 / executed 892" — the 1.2.0 numbers. 1.2.1 collects 954
  and executes 943 in the sdist, so by the file's own rule the floor is **470**.
  The gate still functioned; its derivation had stopped being evidence, in a
  file whose whole premise is that its numbers are.
- **`50 / 50 / 10` existed twice, independently.** `win_probability` hardcoded
  `"max_available"` beside the constants it gates on, which is why the waivers
  for `BUSINESS_STRATEGY_MAX` and its two siblings were *factually true* — a
  duplication recorded in the release that removed five others. All three are
  read now, and the waivers became pins.

### Fixed — three defects THIS RELEASE INTRODUCED, and the gate that finds them

Not inherited. Each was created by the previous fix in this same release, each
one level deeper into the same sentence of Section B, and every gate stayed
green through all three. None of them shipped. This file omitted all of it.

```
B-5's fix  ->  B-1: an exclusive bucket rendered under an inclusive label
B-1's fix  ->  B-3: a year rendered as 2,019
B-1's fix  ->  FIX-3: an honest QEI label rewritten into a QLICI bar assertion
```

- **B-1 — one filing stated both 0.0% and 85% severe distress.** B-5's fix
  split the 85%/20% bars onto their own rows and gave the new row the
  **exclusive** severe bucket under the **inclusive** words "QEI in Severely
  Distressed Tracts", against an Appendix B whose per-project flag counts deep
  as severe. On a pipeline whose distressed tracts are all deep, Section B read
  0.0% while Appendix B flagged every one of them "Yes" — one filing, two
  answers. The subset premise was verified against the Fund's own workbook
  rather than inferred: `NMTC_LIC_Eligibility_2016_2020.xlsb`, columns O and P,
  all 85,395 tracts — 8,061 deep, 13,121 severe-not-deep, **zero**
  deep-but-not-severe. The bucket is renamed `pct_severe_excluding_deep`, so
  the name says what it holds.
- **B-3 — prior-award years rendered as `2,019`** on markdown, Word and PDF.
  B-1's cell-format unification correctly gave the currency columns their
  dollar signs and gave a year a thousands separator on the way past.
  `_cell_format` now declares an IDENTIFIER column class in its own contract.
  Excel had rendered `2,019` since at least v1.2.0, from the magnitude
  auto-detect rather than from 1.2.1.
- **FIX-3 — the QEI shares were relabelled as answers to the Fund's QLICI
  bars.** See the section below.

**The gate: a ~3,250-line rendered-output regression baseline.** Every other
gate in this package asks whether a rendered line is ENTITLED to be there — the
invariance gate asks whether it was derived from the input, the constant gate
whether a published value prints as pinned, the attribution gate whether a
claim carries a citation. **None asked what CHANGED**, and all three defects
above were found by a human reading the output. A byte-diff of all four formats
between v1.2.0 and the branch head, from one fixed fixture, showed two of them
in ninety seconds. Nobody had ever diffed this package's output against its own
last release.

`tests/test_rendered_output_baseline.py` is that diff, kept: one fixed
fully-populated fixture, all four formats projected to text (including Excel's
number formats, because the year defect *is* a number-format defect and the
cell value 2019 is correct either way), normalised for timestamps, temp paths
and the run date only, and diffed line by line against
`tests/rendered_baseline/`. A changed line fails. Regenerating is a separate
deliberate command (`python -m tests.regen_rendered_baseline`) whose output
belongs in the same commit — a gate that writes its own expected output on
failure can never fail. It fails closed on a missing format, an empty
extraction, an absent or suspiciously short baseline, and a fixture that stops
populating a field.

The first 743-line diff was classified in full: 556 intended fixes across 13
distinct changes, 166 consequential reflow, and the two defects above.

### Fixed — the Fund's distress commitments are measured on QLICIs (FIX-3)

**The document told a federal agency the CDE clears a bar this package does not
measure.** The CY 2024-2025 NMTC Program Review Process, "Targeting Areas of
Higher Distress (Question 25)", commits an applicant to *"at least 85% of its
**QLICIs** in specified areas of severe distress and/or areas characterized by
multiple indicia of distress"* and *"at least 20% of its **QLICIs** to 'Deep
Distress' areas"*. Both are shares of **QLICIs**.

Every share this package computes is a share of **QEI**:
`analyze_distress_concentration` buckets and divides `qei_request` and reads
`qlici_amount` never. `qlici_amount` is a required CSV field that reaches
exactly one rendered figure — the "Total QLICI ($)" column of Appendix A — plus
the `QLICI <= QEI` consistency rule. **It feeds no percentage, no score and no
bar.**

**The arithmetic is inherited; the claim was not.** 1.1.5 and 1.2.0 both render
*"QEI in Deep/Severely Distressed Tracts"* — an honest label on an honest
number. B-1's fix rewrote it into a bar assertion without touching the
denominator, on three rows plus two new ones naming the CDE:

```
was:  QEI in Deep Distress Tracts (the 20% bar's own basis)           52.2%
      <CDE> — measured against the 20% Deep Distress bar              52.2%
```

On an 8-project pipeline where only the QLICIs vary, that files 25.0% against a
bar the CDE misses at 9.5%, in a sentence naming the CDE, on all four surfaces.
**Nothing published is wrong and this never shipped.**

- The two `bar's own basis` labels now name their own denominator, and the two
  `measured against the …` rows — exact duplicates of the rows above them whose
  only added content was the assertion — are **deleted**. No share row carries
  a bar percentage at all.
- The commitment row becomes a **BASIS NOTE** stating both mismatches on its
  face: the denominator (QLICIs, not QEI, so no figure above answers either
  commitment) and the numerator (the 85% covers severe distress **or multiple
  indicia**, and this package computes no multi-indicia measure at all, so even
  the QLICI-denominated share would be incomplete against it). It replaces
  *"Read each against its own row above"*, which instructed the reader to make
  exactly the comparison the bases do not support.
- **The same assertion was live in a second file.** `recommendations.py` told a
  CDE *"Only 40% of QEI is in severe distress or multi-indicia distress tracts
  — below the 85% CDFI Fund threshold for full credit"* and subtracted a QLICI
  bar from a QEI share to state a gap in percentage points. It fires on no
  fixture in the package, so no rendered gate had ever seen it. Both findings
  now name the denominator and frame the gap as the distance to **this tool's
  own QEI-based proxy**, which is what it measures.
- `docs/reference/methodology.md` presented both sub-score thresholds as
  "85%+ / 20%+ of QEI" with no mention of QLICIs, and documented a `pct_deep`
  fallback removed in 1.2.1. Both corrected; a basis note added.
- The Streamlit benchmark caption printed the 85%-of-QLICIs bar under a chart
  axis reading "% of QEI"; it now says the two are not comparable.
- `_disclosure.unverified_banner`'s docstring justified the full-pipeline
  denominator as *"it matches the basis the Fund scores on"*. The **shape**
  matches — aggregate over everything, not over the geocoded subset — the
  **basis** does not, and this was the sentence the rendered labels were
  written from. `DISTRESS_SHARE_SEMANTICS`, which the pins consult, said the
  same thing and now says "proxy".

**Two new gates.** `tests/test_qlici_basis.py` pins the corrected text and adds
the general rule: **a rendered line may state one of the Fund's bar percentages
only if the same line names that bar's denominator.** Run against the baseline
at `128436f` it returns twelve hits — the four Section B rows, in each of the
three text formats. It also scans `RecommendationSet.summary()` and the
`nmtcapp analyze` block, which the rendered baseline's fixture cannot reach
because that fixture scores full credit on both distress sub-scores.

**THE EXCEL WORKBOOK IS NOT COVERED BY THIS FIX, AND THAT IS KNOWN.** The
BASIS NOTE lands on markdown, Word and PDF. `excel.txt` is byte-unchanged, and
the reason recorded for that — "Excel does not render this subsection" — is
true of the **subsection** and false of the **figure**. `Summary Dashboard!A12`
reads `Deep/Severe Distress Concentration` and `C12` carries the share as a raw
float under a `0.0%` number format. **The label names no denominator, and the
workbook contains no basis note anywhere**: zero occurrences of "BASIS NOTE",
"a share of QEI" or "not of QLICIs" across all sheets, and its only "QLICI" is
Appendix A's `Total QLICI ($)` column heading. **A CDE copying that cell into
Question 25 would file a QEI figure against a QLICI bar** — which is the exact
harm FIX-3 exists to prevent, on the surface most likely to be copied from.
Two things follow. The cell is invisible to the rendered gate by construction:
the baseline stores it as `|float|fmt=0.0%|0.8531073446327684`, so a scan keyed
on the string "85%" cannot see it, and the label carries none of the framing
words the rule requires. And the figure is not wrong — it is an accurate share
of QEI — so nothing here is a false statement; it is an **unlabelled** one.
**Not fixed in this release** (adding a note to the workbook moves the Excel
baseline, which this patch does not regenerate) and **first in the 1.2.2
queue**, ahead of the denominator swap: it is the shortest path from this
package to a wrong number on a federal application.

**And a fixture whose two denominators actually differ.** Every fixture in the
package sets `qlici_amount == qei_request` — both shipped samples,
`Pipeline.sample()`, the pin fixtures, and the baseline gate's own fixture.
That is why four passes missed this. **A fixture that collapses two distinct
inputs cannot exercise the distinction, and no gate built on it ever will.**
`test_the_two_denominators_actually_diverge` is the first one where they do, and
it fails closed if they ever collapse again.

### Changed — the release floor is derived by a test, not typed

`release.yml`'s sdist job asserts that the tarball's suite executed tests rather
than shipping every module and deselecting the lot. Its threshold was a
hand-typed `FLOOR=470`, **stale for the third time in one cycle** — `440`
carried forward from 1.2.0, then `133` typed in three places, then 470 derived
from `954 / −11 / 943` when a fresh run of the same job gives
`1,022 / −15 / 1,007`. Every one of them was wrong in the safe direction, which
is why nothing ever announced it: **a floor that is too low is not
conservative, it is a gate that has stopped asking anything.**

`FLOOR=500`, and `tests/test_release_floor.py` now parses the assignment, runs a
fresh collection of the same suite under the same marker expression, and fails
when the number drifts out of the band the workflow's own stated rule produces.
Grow the suite without re-deriving and CI says so.

Deriving it inside the step was considered and rejected, and the rejection is
recorded in the workflow: the floor exists to catch a marker change or an `-m`
expression that deselects the suite, and a threshold computed from the same
deselected run moves down with it and can never fail. The reference count has to
come from somewhere the deselection cannot reach.

### Found by mutation

Six mutations, run against the finished gate. Five are killed by a pin; the
sixth was killed by a fix it exposed.

`_PIPELINE_COLUMNS` — the list `word_builder` and `consistency_check` both name
columns against, and which a reader of the module treats as the schema —
**governed nothing but the empty table.** The populated table's columns came
from a row dict, so swapping two entries of the declaration passed 954 tests.
They agreed by coincidence, with nothing checking that they did. The declaration
is now authoritative, a disagreeing dict raises, and the full header run is
pinned in order.

### Known and left alone

Reported rather than fixed, with reasons, in the 1.2.1 branch notes: the 25
invented GEOIDs (two of which were corrected as a consequence of the address
fix), `data/historical_awards.py`, round parameterization and the `"CY2025"`
default, `TOP_TIER_*` as an invented tier (now disclosed as this tool's own
label wherever it prints, but not removed), the readiness weights' attribution,
the sector→NAICS mapping, `geographic_analysis`'s hardcoded `_RURAL_STATES` and
one-MSA-per-state map, the `urban_rural` CSV column that `from_csv` never reads,
`DISTRESS_LEVELS` (a dead constant), and three addresses in
`pipeline_sample_weak.csv` that do not resolve (two verified as bad data, one as
a TIGER range gap).

Two further items, both recorded for the next release rather than patched:

- **Table A5 row (d), "Located in a Non-Metropolitan County?", is required by
  the Fund and this tool does not supply it** — despite column B of the
  eligibility workbook it already downloads and loads carrying the OMB
  designation. That is a real gap in the per-project attachment and a feature,
  not a patch fix.
- **Thirteen sub-scorers in `win_probability` cap at hardcoded literals**
  (`min(15.0, …)`) rather than at the section maxima beside them. It is why the
  eight sub-score maximum constants are waived rather than pinned: a pin on the
  denominator alone would freeze half of a pair whose other half is typed.
  Removing them changes scoring behaviour, which a patch is not the place for.
- **The `Opportunity Zone` columns carry no basis statement.** Like High
  Migration Rural, the flag is CDE-supplied and adapter-overwritable, but unlike
  it the headings credit nobody, so there is no false attribution to fix — only
  an absent one to add. Renaming the column would move a pinned heading, so it
  is recorded rather than done here.

Recorded by FIX-3, all of them **1.2.2** and none of them patch-safe:

- **FIRST IN THE QUEUE — the Excel workbook's distress figure carries no
  denominator and no basis note.** `Summary Dashboard!A12` /
  `C12`: `Deep/Severe Distress Concentration`, the share as a raw float under a
  `0.0%` format, with nothing in the workbook naming what it is a share of and
  no basis note on any sheet. **A CDE copying that cell into Question 25 would
  file a QEI figure against a QLICI bar.** The number is correct as a share of
  QEI; what is missing is the label. It is ranked first because it is the
  shortest path from this package to a wrong number on a federal application,
  and because Excel is the surface a CDE is most likely to copy from. It also
  cannot be caught by the gate FIX-3 added: the baseline stores the cell as
  `|float|fmt=0.0%|…`, so a scan keyed on the rendered "85%" cannot see it.
  Deferred only because writing the note moves the Excel rendered baseline,
  which this patch deliberately does not regenerate — **not** because it is
  judged low-risk.
- **`intelligence/recommendations.py:41` asserts an invariant its own module
  breaks, and a gate leans on it.** The module header states *"EVERY FEDERAL
  FIGURE IN THIS MODULE IS INTERPOLATED, NOT TYPED (1.2.1 L-3)"*. Line 232
  types both figures in *"The CDFI Fund awards full credit for CDEs offering
  50%+ below-market products OR documenting 5+ indicia of flexible terms"* as
  literals; `PRODUCT_FLEXIBILITY_BELOW_MARKET_PCT` and
  `PRODUCT_FLEXIBILITY_MIN_INDICIA` exist in `benchmark_thresholds` and are not
  imported there. **This is not cosmetic**: `test_qlici_basis.py`'s source scan
  detects bars in two ways, and one of them — `_BAR_TOKENS_IN_SOURCE` — looks
  for the constant NAMES precisely because the header says every federal figure
  is written that way. A typed federal figure is visible to that scan only if
  its literal value is one of the two distress bars; 50%, 5, 70% and 90% are
  not, so they are outside the gate entirely. Recorded here rather than fixed
  because interpolating the two constants changes a rendered recommendation
  string, which moves pins this patch does not regenerate. Fixing the header
  claim and the typed figures should travel together, and the sentence itself
  needs review on its merits — the CY 2024-2025 Review Process states the
  Question 15 threshold as *"100% of its QLICIs"*, with "at least 50%
  below-market" describing a rate discount rather than a share of products.
- **The denominator itself.** Switching the distress shares from QEI to QLICIs
  moves every scored figure, including the Community Outcomes sub-scores —
  `_score_higher_distress` and `_score_deep_distress` divide a QEI share by a
  QLICI bar, and that is now stated in a comment beside each. It is a
  methodology change that needs to be written down and hostile-audited before
  it is made, not a patch.
- **There is no multi-indicia measure at all.** The Fund's 85% covers severe
  distress **or** areas characterized by multiple indicia of distress — the
  Question 25 list of twelve. This package computes nothing for the second
  half, so even a QLICI-denominated severe-distress share would be incomplete
  against that bar. A missing methodology, not a bug.
- **`core/upload_handler.py:246-247` sets `qlici_amount = qei_request` when the
  column is absent.** *This is the mechanism that hid FIX-3 for four passes*:
  it silently substitutes one CDE input for another, so the two denominators
  agree on every pipeline uploaded without the column and the distinction can
  never be observed. **A warning would be patch-safe** — it changes no accepted
  input, no parsed value and no rendered figure, only what the CDE is told
  while it happens. **The substitution itself is not**: removing it makes
  previously-accepted uploads fail validation, which is an accepted-input
  change. Recommended for 1.2.2: keep the default, warn on it, and say in the
  warning that the substituted value is not the CDE's own QLICI total.
- **Every fixture in the package collapses the two fields.** Both shipped
  samples, `Pipeline.sample()`, the pin fixtures and the rendered baseline's
  own fixture all set `qlici_amount == qei_request`. The general rule, worth
  stating because it generalises well past this defect: *a fixture that
  collapses two distinct inputs cannot exercise the distinction, and no gate
  built on it ever will.* Fixing the fixtures moves the rendered baseline, so
  it belongs with the denominator work rather than here;
  `tests/test_qlici_basis.py` carries a divergent fixture of its own in the
  meantime.
- **Six more shares are computed on QEI, and how many of them the Fund defines
  on QLICIs COULD NOT BE ESTABLISHED here.** `pct_native_area`,
  `pct_high_migration_rural`, `pct_persistent_poverty`, `pct_us_territories`,
  `pct_below_market_rate` and `pct_unrelated_entity` all divide `total_qei`
  (`distress_analysis.py:179-184`). What the package itself records: only
  `pct_unrelated_entity` has a bar whose basis is written down here at all —
  `UNRELATED_ENTITIES_MIN_PCT`, annotated "90%+ **QEIs** to unrelated entities"
  — and the other five have no bar in `benchmark_thresholds` beyond the shared
  `SPECIAL_TARGETING_BONUS_PCT` 10% trigger, whose basis is likewise unrecorded.
  **No primary source was available in this pass**: no copy of the CY 2024-2025
  Allocation Application or Review Process is checked into the repository or
  cached on this machine, and the count must not be asserted from recollection
  in a file whose subject is fidelity. **None of the six currently renders
  beside a bar, so none is a live false claim today.** But if more than the two
  distress commitments turn out to be QLICI-denominated, **1.2.2 is a wider job
  than a single denominator swap** — establish the count against the
  Application's own question text, per share, before scoping it.
- **The rendered methodology note introduces the workbook criteria with the
  word "verbatim"** over text carrying three whitespace insertions per line.
  See the corrected bullet at the top of this release. The substance is exact;
  the word is not. Changing it moves a rendered line and a pinned constant, and
  this release's rendered diff is reserved for FIX-3.

---

## [1.2.0] — 2026-08-14

Integrity release: the section generators no longer write fabricated statistics,
fabricated CDFI Fund attributions, or false compliance assertions into documents a
CDE submits to a federal agency. Packaging is fixed so `nmtcapp init` works for
users who installed from PyPI.

**Minor, not patch.** Three changes here break a caller, and a version string is
where a pinned user sees that — not a CHANGELOG they may never open. See Breaking.

### Breaking

1. **`community_need_documentation` is removed from the public API.** It was
   exported in `nmtcapp.integrations.__all__`. There is no deprecation shim: a stub
   that raises is still an importable name for a function whose only behaviour was
   fabrication. Community need is now the CDE's to document — Section B emits a
   `[CDE TO COMPLETE: ...]` placeholder. Callers must delete the import.
2. **`nmtcapp analyze <csv>` now exits 2 where it previously ran.** It requires
   `--cde <path>` and `--requested-allocation <dollars>`. A scripted caller relying
   on the old bare form breaks and must pass both flags, or `--demo` to keep running
   against the shipped fictional profile (labelled DEMO MODE on every screen).
   The old behaviour silently scored the user's real pipeline against a fictional
   CDE and an invented $55,000,000.
3. **Native-area rendering changes from `N` to `—` for undeclared projects.** With
   the mapper read deleted (see below), a geocoded project whose pipeline sheet has
   no `native_area` value now keeps `is_native_area = None`, so
   `tables/pipeline_table.py` renders `—` and `tables/distress_table.py` renders
   `—` where both previously rendered `N`/`No`. That is the honest value: nothing
   ever determined it. **Aggregate counts are unaffected** — `distress_analysis.py`
   and `tables/geographic_table.py` both test `if p.is_native_area:`, and `None`
   and `False` are equally falsy. The one count that *does* change is a correction:
   a CDE who declared `native_area = Y` previously had that overwritten with `False`
   and is now counted. Verified by execution, not reasoning.

Templates also relocate into the package (`nmtcapp/templates/`); anything reading
them from the repo root must update its path.

### Disclosure

1.1.5 removed fabrication from the eligibility **adapter**. It did not touch the
**section generators**, which are the part that produces the submitted text. Drafts
generated with 1.1.5 or earlier could contain, with no indication that any of it was
invented:

- An HMDA lending-disparity paragraph in Section B asserting denial rates "exceed 30%"
  with "racial disparities of 2.3×", cited to "HMDA 5-year data, 2018–2022". No HMDA
  call was made on that path; both figures were string literals and the citation was
  for data never fetched. The accompanying tract count was `len()` of a five-key
  bucket dict, so it read "5 census tracts" for every pipeline of every size.
- Two distress thresholds printed under the CDFI Fund's name — "CDFI Fund Competitive
  Minimum 50.0%" and "CDFI Fund Target 75.0%". Neither appears in any CDFI Fund
  publication. The published CY 2024-2025 bar for full Community Outcomes credit is
  **85%** (Application FAQ #79), a value this package already held correctly in
  `benchmark_thresholds.SEVERE_DISTRESS_MIN_PCT` while printing the wrong one.
- Unconditional clean-compliance claims in Sections C and E ("zero compliance
  violations or performance defaults to date"; "All compliance obligations have been
  met"). These were emitted **even for a CDE whose own profile declared prior
  reporting issues** — the field was collected from the user and consulted by no
  section generator.
- Section D labelling the pipeline QEI total as the amount requested, so one document
  carried the CDE's real request on its cover page and a different figure in Section D.

**If you generated drafts with 1.1.5 or earlier, re-generate them on 1.2.0 and review
Section B, C, D and E before submitting.**

**Two things will look different on a re-generated draft even though nothing about
your pipeline changed:**

- **Your Opportunity Zone column may change from "No" to "—".** nmtc-mapper 0.5.0
  made `is_opportunity_zone` `True`-or-`None`: the OZ designation list is
  2010-tract-based while the eligibility table and geocoder are 2020-basis, so a
  non-match and a genuine non-designation are the same observation and cannot be
  told apart. The old "No" was a confident negative the data never supported. This
  happens with **no action on your part** — the dependency floor `>=0.4.2` resolves
  to 0.5.0 on a fresh install. A project you declared as an OZ in your own upload
  keeps its "Yes"; only tool-determined values move. Eligible-tract counts and
  distress verdicts are unchanged between 0.4.3 and 0.5.0 — verified across all
  85,395 rows of the eligibility table.
- **Section A no longer carries a "Historical Distress Rank" row, and the executive
  summary no longer places you in a "tier" of past applicants.** See below.

### Corrected attribution — a cited publication that does not exist

Through 1.1.5 and until late in 1.2.0, every generated application's methodology
note carried:

> IMPACT BENCHMARKS: CDFI Fund Annual Reports, FY2018–FY2023. Average jobs per
> $1MM QEI: 12.0 FTE. Top quartile: ≥20.0 FTE per $1MM.

**There is no such publication, and no such figure.** A primary-source pass
established four independent grounds, any one of them fatal:

1. **The cited series does not exist.** The NMTC "annual report" is OMB
   collection 1559-0027 — the Awardee/Allocatee Annual Report (Institution
   Level Report + Transaction Level Report) that allocatees *file to* the CDFI
   Fund through CIIS. Its OMB supporting statement states that the confidential
   and proprietary information it collects will not be published. The Fund's
   actual NMTC publication series is the *NMTC Public Data Release … Summary
   Report*, which is cumulative FY2003–FY2023 — not a set of annual reports,
   and not an FY2018–FY2023 span.
2. **No jobs-per-dollar figure is published, in any denominator.** The Fund
   reports job counts and dollar counts separately and never divides them.
3. **No distribution is published**, so labelling 20.0 a "top quartile"
   asserted a population percentile nothing supports — the same
   threshold-is-not-a-percentile error that removed three comparative labels
   elsewhere in this release.
4. **The span is impossible even in principle.** Actual job figures stop at
   FY2020 activity; FY2021–FY2023 in the current data release are projections.

The three rendered methodology notes (Markdown, Word, PDF) now state that
5 / 12 / 20 FTE per $1MM QEI are **this tool's own screening bands**, that the
CDFI Fund publishes no jobs-per-QEI benchmark, and that they are not a federal
figure and must not be cited as one — the same treatment given the ≥75%
deep-distress band, so the two read as one policy. Two further assertions of a
"CDFI Fund average" (in the readiness score's strengths and recommendations)
are relabelled the same way, and "top quartile" is gone as a label for the 20.0
band.

**The numbers were not re-cited.** Two derivations land near 12.0 and both are
traps: the plausible ones count transient construction FTEs, which is not what
a reader of "12 FTE per $1MM" assumes, and the one published per-dollar figure
in the record converts to roughly half of 12.0 with 12.0 sitting on its
best-case endpoint. All are derived, not published. Substituting one would
relocate the error rather than fix it. `jobs_per_million_qei_low/avg/high`
survive unchanged as house bands — `validation/readiness_score._impact_score`
is their only reader, and that score already declares itself an unsourced house
heuristic on the face of every methodology note.

`data/schema.py`'s module header also claimed "Historical NMTC allocation award
analysis FY2018–FY2023" as a source. Same phantom span; removed.

**How this was found, because the mechanism matters more than the instance.**
The attribution gate added earlier in this release did not catch it — it
*recorded* it. Six allowlist entries were marked `PROVENANCE UNVERIFIED` and
queued rather than approved, which is what turned an invisible fabricated
citation into a question one research pass could settle. That is the gate
working as designed. Those six entries are now gone rather than downgraded: the
claims were withdrawn, so the clauses no longer render. Three surviving entries
carry a new `DOCUMENT RETRIEVABLE, CONTENT NOT LOCATED` marker — the weaker
sibling of the same defect, queued the same way.

### Fixed — seven unsubstantiated claims removed from generated applications

A hostile re-audit of this branch returned DO NOT SHIP. Seven claims reached a
document a CDE signs and submits, none of them supported by anything the CDE
supplied. All seven are fixed; four had been invisible to every gate.

1. **`sections/section_a_business.py` — "All N projects have completed preliminary
   underwriting review."** Unconditional, in the subsection where deployment
   capacity is scored. `grep -ril underwrit nmtcapp/` finds no underwriting field
   on `PipelineProject`, in the CSV templates, or in `upload_handler`. This is the
   claim this same release removed from Section C, recording at
   `section_c_management.py:61-70` that it told the Fund "it ran a review it does
   not run" — the remediation was applied there and not here. Now a
   `[CDE TO COMPLETE]` covering timeline and diligence status.
2. **`renderers/_disclosure.py` — the unverified-projects banner claimed
   eligibility-dependent figures "reflect verified projects only."** They do not.
   An unverified project has `distress_level = None` so it never enters the
   numerator, but `distress_analysis.py:41` sums **every** project into the
   denominator. Measured: a pipeline whose only verified project was 100% of
   verified QEI and severely distressed reported **48.3%**.
   **The sentence changed, not the arithmetic**, and deliberately: the
   full-pipeline denominator matches the basis the Fund scores on (CY 2024-2025
   Allocation Application, Question 25(a) — "at least 85% of its QLICIs (in terms
   of aggregate dollar amounts)"), and a verified-only denominator would
   **overstate**, in the direction that flatters the applicant — one verified
   deep-distress project out of twenty would file "100%". These figures are now
   described as the lower bounds they are. `markdown_builder.py` and
   `readiness_score.py` carried the same false sentence and are fixed too.
   Note the document carries two denominators on purpose: the eligibility *rate*
   uses a verified-only denominator and says so on its face.
3. **`renderers/word_builder.py`, `renderers/pdf_builder.py` — the methodology note
   printed SEVERE distress's thresholds under the DEEP label.** It read "Deep
   distress = poverty rate >30% or unemployment >1.5× national average. Severe
   distress = LIC plus additional qualifying factors", credited to "CDFI Fund NMTC
   Program guidance and the NMTC Allocation Application Review Process".
   Verified against the Fund's **own NMTC LIC Eligibility workbook** — the `.xlsb`
   this package downloads and loads — columns 14 and 15 read verbatim:

   > col 14 `Severe distress=LIC AND (Poverty>30%; MFI<=60%;Unemployment>=1.5)`
   > col 15 `Deep distress=LIC AND (Poverty>40%; MFI<=40%;Unemployment>=2.5)`

   So a CDE reading the old note was told a 32%-poverty tract is "deep distress";
   the Fund's deep bar is 40%. Both definitions had also dropped the
   median-family-income limb and the "AND LIC" term. **Both tiers are the Fund's
   own and both are kept** — they are separate columns in the Fund's data file and
   separate fields in `nmtc-mapper`, so collapsing them would desynchronise the
   package from its own dependency. The classification *data* was never wrong; only
   the printed legend was, which is its own lesson.
4. **`sections/section_a_business.py` — "guides our market selection toward
   persistent-poverty counties and high-migration rural communities."** Asserted for
   every CDE, including pipelines where no project carries either flag and pipelines
   whose tracts were never verified — while `persistent_poverty` and
   `high_migration_rural` are both per-project columns the CDE fills in. The tool
   asserted the targeting and ignored the declaration. Now renders only what was
   declared, attributed to the declaration, and a placeholder when nothing was. The
   same line also appended "…" to missions it had not truncated.
5. **`sections/section_c_management.py` — `board_meeting_frequency` defaulted to
   `"Quarterly"`.** Not a fallback string: an answer to a governance question the
   CDE was asked and did not answer, printed in a governance table in the section
   where management capacity is scored, indistinguishable from a supplied value.
   Every sibling row defaults to `"N/A"`; this one now matches.
6. **`sections/section_a_business.py` — "within 12 months of award announcement."**
   A literal. No CDE supplies a closing timeline.
7. **`sections/section_a_business.py` — "in markets where conventional capital is
   systematically absent."** An assertion about credit conditions in the CDE's
   markets, which this tool retrieves no data for — while Section B's placeholder
   tells the CDE in as many words that it "does not compute, retrieve or verify
   community-need statistics of any kind".

### Fixed — the tool invented the NAICS code it filed

**`renderers/styles.py:SECTOR_NAICS` is deleted.** The pipeline table printed a
column headed "Sector (NAICS)" whose value was `SECTOR_NAICS.get(p.sector, p.sector)`.

- **No NAICS input exists.** `PipelineProject` has no `naics` field and
  `pipeline_template.csv` has no `naics` column. No CDE ever supplied one.
- **A sector label does not determine a NAICS code.** `small_business` is a *size*
  classification; it mapped to `"722/336 – Food Services / Manufacturing"`, asserting
  every such project is a restaurant or a transportation-equipment manufacturer (336
  is Transportation Equipment Manufacturing, not manufacturing at large).
- **The parentheticals are invented.** 531 is "Real Estate", not "Real Estate (Mixed
  Use)" or "(Residential)" — and two sectors mapped to the same code, separated only
  by the invented parenthetical. 221 is "Utilities"; 624 is "Social Assistance".
- **It degraded silently.** An unrecognised sector fell through to the raw string, so
  `retail` printed under a column headed "Sector (NAICS)".

A NAICS code identifies the QALICB's industry to the Fund and follows the allocation
into CIIS/AMIS compliance reporting. The column now renders the CDE's own sector
label under **"Sector (as supplied)"**. If a NAICS code is required, it is the CDE's
to supply; this tool does not have it.

### Changed — the invariance gate compares meaning, not bytes

`tests/test_invariant_output.py` intersected **raw** rendered lines, so interpolating
any CDE value into a sentence made it invisible. It now masks interpolated values
first — CDE and project names, cities, addresses, sectors, dates, and all digits —
then intersects. **The mask vocabulary is generated from `SCENARIOS` rather than
hand-written**, so it cannot drift from the fixtures.

Two narrowings, both measured rather than assumed:

- **Matching is word-bounded.** Substring matching spliced tokens into real words:
  "QALICB" contains Alabama's `AL`, "CONFIDENTIAL" contains `ID` and `AL`, and
  `<SECTOR>` contains `OR`, so the mask re-masked its own output.
- **Bare two-letter state codes are not masked**; full state names are. `ID` is a
  whole word in the column header "Project ID". Masking them moves the count by one
  line, and that line is a state-summary table row carrying no proposition.

`_is_prose` also drops from five words to **four**: `**Board Meeting Frequency:**
Quarterly` is 38 characters and four words, which is how blocker 5 stayed invisible.
Three words was measured (223 lines) and rejected as dilution.

`tests/invariant_allowlist.txt` grows **116 → 207** entries as a direct result, with a
new `DERIVED` category for a fixed sentence frame whose every figure comes from the
CDE's own inputs. **That growth is the point** — the new entries are not new output,
they are output that was always there and never had to be justified. Two fail-closed
tests assert the mask still masks and still discriminates; each of the five
previously-missed blockers was re-planted and confirmed to turn the gate red.

### Coverage — how much of the output the gates actually adjudicate

**Stated as a number, because the honest denominator is the point.**

The invariance gate compares rendered lines across four disjoint scenarios. It used
to compare them byte-for-byte, which meant interpolating any CDE value into a
sentence hid the sentence from it. It now masks interpolated values first. Measured
on the four fixtures the gate actually runs:

| | lines |
|---|---|
| Structurally-invariant prose lines (things the tool says about every CDE) | **207** |
| Adjudicated on `tests/invariant_allowlist.txt`, each with a justification | **207** |
| Visible to the gate *before* this release's mask and threshold fixes | 126 |
| Structurally-invariant lines that were therefore **invisible** | **81** |

Four of the seven blockers below lived in those 81.

**What is still ungated, stated plainly.** Both gates key on invariance or on
attribution triggers. Neither can see a claim that *varies with the input and is
still wrong* — a threshold labelled as a percentile, a computed value described as a
comparison, a denominator that is not what the sentence says it is. Rendering eleven
diverse scenarios in all four formats yields **448 distinct prose templates**, of
which **287 (64%) are input-varying** and therefore outside both gates by
construction. That surface has not been line-by-line adjudicated.

Two of this release's blockers came out of it (the distress denominator, and the
invented NAICS code), and it is where the next one will be. Read generated output;
do not assume a green suite means the document is true.

*(A figure of "1,917 input-varying lines" circulated in earlier reviews. It does not
reproduce — it summed per-scenario counts without taking the union, inflating the
number roughly fourfold. The distinct-template counts above are the ones to use.)*

### Changed — fabrication removed

Any claim the tool cannot substantiate from the CDE's own inputs is now an explicit
`[CDE TO COMPLETE: ...]` placeholder naming the evidence required, rather than a
softened assertion. An unfinished application must look unfinished.

- **`sections/section_b_outcomes.py`** — the HMDA community-need paragraph is replaced
  by a placeholder containing no percentage, no ratio and no citation. The two
  fabricated CDFI Fund threshold rows are replaced by a single row sourced from
  `benchmark_thresholds.SEVERE_DISTRESS_MIN_PCT` and explicitly labelled CY 2024-2025
  (the CY 2026 NOAA is unpublished, so nothing is presented as a CY 2026 requirement).
- **`sections/section_c_management.py`, `section_e_prior_awards.py`** — compliance
  history now derives from the CDE-supplied `has_prior_reporting_issues` via the shared
  `sections/base._compliance_statement`. Where the CDE declared issues, the text
  contains no clean-history claim at all; where unsupplied, a placeholder. The field is
  narrower than a clean compliance record, so even a declared `False` yields only the
  narrow statement plus a placeholder for the full history. The fabricated "within 18
  months of award" deployment figure (a `# Rough heuristic` in `cdfidata_adapter`) is
  dropped. "Requires {board_members} vote" — which rendered a board headcount as an
  investment-committee approval threshold, e.g. "Requires 9 vote" — is now a placeholder.
- **`sections/section_d_capitalization.py`** — "Allocation Requested" renders
  `application.requested_allocation`; the pipeline total appears as a separate
  "Total Pipeline QEI" row. Investor-relationship and investor-count assertions become
  placeholders. `$0.83`, `2.5%`, `0.39` and `0.80` are sourced from
  `schema.NMTC_PROGRAM_CONSTRAINTS` and labelled market assumptions, not CDFI Fund
  parameters.
- **`sections/section_a_business.py`, `renderers/word_builder.py`,
  `renderers/pdf_builder.py`** — three further surfaces labelled the pipeline QEI total
  "Total QEI Requested"; all now read "Total Pipeline QEI". These were found by the new
  gate, not by reading.
- **`data/schema.py`** — `TARGET_DISTRESS_THRESHOLDS` loses its "derived from CDFI Fund
  published award data" header and is relabelled as house heuristics. The keys are
  retained because five call sites across `readiness_score.py`, `eligibility_check.py`
  and `distress_analysis.py` consume them as internal scoring bands. `max_non_lic`
  (0.10) is **deleted** — it had zero consumers and the statutory rule is the
  substantially-all test, not a 10% non-LIC ceiling.

### Fixed — `analyze` was broken at the declared dependency floor

- **`integrations/nmtc_mapper_adapter.py` no longer reads
  `EligibilityResult.is_nmtc_native_area`.** nmtc-mapper 0.5.0 removed that field,
  and `nmtc-mapper>=0.4.2` resolves directly to 0.5.0, so every geocodable project
  raised `AttributeError` and `nmtcapp analyze` failed outright on any real pipeline
  CSV. Measured across clean installs: the field is **present at 0.4.2 and 0.4.3,
  gone at 0.5.0**.

  Deleting the read is not a compatibility patch — it fixes a live defect at *every*
  version. `PipelineProject.is_native_area` is the **CDE's own declaration**, read
  from the `native_area` CSV column (column 17 of the shipped template) and the
  "Native Area (Y/N)" upload column. At 0.4.2/0.4.3 the mapper's field existed but
  was **always `False`**, so enrichment overwrote a CDE's correctly-supplied `True`
  with a fabricated negative. This is the third instance of the package discarding a
  user's own column (`urban_rural` in `intelligence/geographic_analysis.py` is
  another). The floor stays `>=0.4.2`; **no upper cap is added**.
- **Enrichment no longer erases a CDE declaration with an indeterminate value.**
  `is_high_migration_rural` and `is_opportunity_zone` are *also* CDE-supplied CSV
  columns. 0.5.0 made `is_opportunity_zone` `True`-or-`None` on **every** path (the
  designation list is 2010-tract-based while the eligibility table and geocoder are
  2020-basis, so a non-match and a genuine non-designation are indistinguishable),
  and turned the distress/non-metro booleans tri-state on its indeterminate
  branches. A straight assignment would have overwritten a CDE's correct `True` with
  `None`. The adapter now prefers the determinate value.
- **Not affected, checked:** this package never reads `poverty_rate`, `ami_ratio`,
  `unemployment_rate` or `tract_found` off a result, so 0.5.0's `None`-vs-`NaN`
  two-kinds-of-missing change on those fields is unreachable here.
  `NMTCMapper.data_source == "cdfi_fund"` and
  `check_address(address) -> EligibilityResult` are unchanged at 0.5.0, so the
  provenance check and the call site survive.

### Changed — unverified data no longer renders as a confident negative

- **`tables/impact_table.py`** — `None` rendered as "No" for Native Area, HMR and OZ,
  and as "Pending" for Distress Level. This was the third of three tables; the fix
  applied to the other two in 1.1.5 was described as general but was not. Now matches
  `distress_table._flag` and `pipeline_table._yn_flag`.
- **`tables/distress_table.py`** — the per-row "Data Source" and "ACS Vintage" columns
  stamped the CDFI Fund citation on **every** row, including rows whose eligibility was
  never determined. Unenriched rows now say so.
- **`renderers/word_builder.py`, `renderers/pdf_builder.py`** — the methodology
  appendix asserted "CDFI Fund NMTC Eligibility Table … 2016–2020 ACS 5-Year Estimates"
  unconditionally, including on runs where the download failed. Both now branch on
  eligibility status, as `markdown_builder` already did.
- **`validation/eligibility_check.py`** — the eligible-QEI percentage counted `None` as
  ineligible, reporting "Only 0% of QEI is in eligible tracts" on a pipeline where
  nothing had been verified. It now uses `is True`/`is None`, reports against a
  verified-QEI denominator with the unverified share named, and emits an explicit
  "could not be verified" warning when nothing was checked.
- **`intelligence/win_probability.py`** — `_map_tier_legacy` mapped the withheld
  sentinel "Not Rated — eligibility data unavailable" through a `"marginal"` default,
  manufacturing the rating the scorer deliberately refused to assign. The default is
  now `"not_rated"`.
- **`intelligence/recommendations.py`** — `_overall_assessment` had no partial guard
  (unlike `_build_peer_comparison`) and printed a "Not Qualified (n/100)" verdict with
  hardcoded `/50` and `/100` denominators on degraded runs where 25 of 100 base points
  were unavailable.

### Changed — CLI

- **`nmtcapp analyze`** now requires `--cde <path>` and `--requested-allocation
  <dollars>` and **refuses** (exit 2) without them. It previously substituted
  `CDEProfile.sample()` and an invented $55,000,000, silently scoring the user's real
  pipeline against a fictional CDE and producing ratios against a number nobody
  entered. 1.1.5 fixed this for the Streamlit upload path and left the CLI behind.
  `--demo` runs on the shipped fictional profile and labels every screen as a demo.

### Fixed — packaging

- **`nmtcapp init` now works from a wheel.** Templates moved from the repo root to
  `nmtcapp/templates/` and are declared as `[tool.setuptools.package-data]`.
  `pyproject.toml` previously declared no package data, and `MANIFEST.in` governs only
  the sdist, so **no wheel ever published by this project contained the templates** and
  `nmtcapp init` failed with "Cannot locate the templates directory" for every user who
  installed from PyPI — the on-ramp `README.md` advertises. `_get_templates_dir` is now
  a single `importlib.resources` lookup. Verified end to end: built wheel, installed
  into a clean venv, ran `nmtcapp init`.
- **`README.md`** — the pipeline-template link was relative and 404'd in the PyPI long
  description; it is now absolute to GitHub.

### Removed

- **`integrations/hmda_adapter.py` and `community_need_documentation`** — removed
  entirely, with the `hmda-analyzer` dependency. The adapter could not reach real HMDA
  data by any code path: the *success* branch called `hmdaanalyzer.load_sample()`
  (synthetic data), and `generate_disparity_report()` returns a `str` in every published
  version — verified against the installed 0.3.0, whose signature is annotated `-> str`
  — so the `.get()` raised `AttributeError` into a bare `except` that supplied the
  literals `0.28` and `2.1`. `_build_narrative` rendered those literals as application
  prose. Nothing in the document-generation path consumed it. Option (a), rewiring it to
  `load_from_api`, was rejected: it would rebuild the tool-generated community-need
  narrative that this release deliberately hands back to the CDE. **This removes a
  public API symbol in a patch release** — a deliberate exception, because the symbol's
  only output was fabricated.
- **`cra-scraper`** — dependency and its two documentation references removed. Zero
  imports repo-wide, in any release; declared and never used.

### Dependencies

- `nmtc-mapper>=0.3.4` → **`>=0.4.2`**. 0.3.4 was the *import* floor (first version
  exporting `NMTCMapperError`, `EligibilityDownloadError`, `data_source`). 0.4.2 is the
  *correctness* floor: 0.3.1–0.4.1 report 168 census tracts as not NMTC-eligible when
  they statutorily are, and 0.4.2's loader moves 35,167 → 35,335 eligible of the same
  85,395 tracts — a delta of exactly 168, re-verified against the installed 0.4.2.
- `requires-python = ">=3.9"` is unchanged.

All floor changes are tightenings that **do not move the resolved set on a fresh
install today**; no working environment changes as a result of this release.

### Testing

- **New gate `tests/test_no_fabricated_output.py`** — generates a complete application
  in all four formats (markdown, docx, xlsx, pdf) under two pipelines (fully enriched,
  and every eligibility field `None`), extracts the text **back out of the PDF and DOCX**
  and asserts none of the removed fabrications appear. Asserting against the rendered
  artifact rather than the source is deliberate: a gate that greps `.py` files cannot see
  a fabrication reintroduced through a different string. The denylist is parametrized, so
  `empty_parameter_set_mark = fail_at_collect` turns an emptied list into a collection
  **error** rather than a silent pass — verified by emptying it. Each removed fabrication
  was reintroduced one at a time and the gate confirmed red in all four formats on both
  pipelines before being reverted.
- **New contract gate `tests/integrations/test_mapper_contract.py`** — introspects the
  **installed** nmtc-mapper and asserts every attribute the adapter reads off an
  `EligibilityResult` or an `NMTCMapper` actually exists. The attribute list is
  derived from the adapter source by AST walk, never hand-copied, and an empty
  derivation is a collection **error**.

  This gate exists because the whole suite stayed green while `analyze` was broken:
  the test doubles in `test_no_fabrication.py` and `test_partial_unverified_exports.py`
  constructed `is_nmtc_native_area=False` themselves, so **the tests validated the
  mock, not the library**, and `test_no_fabricated_output.py` renders from
  pre-enriched pipelines and never touches a real `EligibilityResult`. Those three
  doubles no longer construct the dropped field. Proven in the failing direction:
  reading a removed field, reading a bogus mapper attribute, an emptied derivation,
  and re-assigning `project.is_native_area` each turn it red.
- `tests/integrations/test_no_fabrication.py` extended to assert the HMDA adapter stays
  removed and that neither `hmda-analyzer` nor `cra-scraper` is re-declared.
- Suite: **709 → 897 collected, 896 run under `-m "not wheel"`, all passing.**
  `release.yml`'s `FLOOR` is **440**, re-derived from the count the CI step actually
  measures: the sdist job runs 896 and skips 4 (the committed-artifacts gate, which
  needs a git checkout), so 892 execute; half is 446, rounded down to 440.
  *An earlier draft of this entry said "709 → 861" and "FLOOR 350 → 430". Both were
  wrong — the suite was 894 and the floor was already 440. A release note that
  misstates the artifact it ships with is the same defect class one level up, which
  is why it is corrected here rather than quietly overwritten.*

---

## [1.1.5] — 2026-07-11

Data-integrity release: the eligibility adapter no longer fabricates application content.

### Disclosure

The adapter previously substituted a hardcoded 20-tract table when live eligibility
data failed to load, and assigned a fabricated deep-distress tract (17031838200) to
projects whose geocoding failed. Both paths produced fabricated application content —
eligibility, distress levels, and census tracts that did not come from the CDFI Fund
dataset could appear in analyses, scores, and generated application documents without
any indication that they were not real. If you generated drafts with 1.1.4 or earlier
while offline or while the CDFI Fund download was failing, re-run them on 1.1.5.

### Changed
- **`nmtcapp/integrations/nmtc_mapper_adapter.py`** — full rewrite of the failure
  semantics. The hardcoded fallback table is deleted. The adapter now catches only
  typed `nmtcmapper.NMTCMapperError` failures and enters an explicit degraded mode:
  `pipeline.eligibility_data_status = "unavailable"` with the underlying error
  retained for display, and all eligibility fields left `None` (unverified).
  Unexpected exceptions propagate. The `redirect_stdout` suppression around mapper
  construction is removed (0.3.4's progress output is informative; its failures raise).
- **Provenance check** — even on the happy path, a mapper whose `data_source` is not
  `"cdfi_fund"` (e.g. `NMTCMapper.from_sample()`) is refused: sample data can never
  flow into a real application.
- **Geocode failures are per-project honest** — a project whose location cannot be
  verified gets `geocode_success=False`, no census tract, eligibility fields `None`,
  and an explicit "location could not be verified" marker. It is treated as
  UNVERIFIED, never as ineligible and never given a substitute tract.
- **Degraded scoring is explicit and partial** — when eligibility data is unavailable:
  readiness scores exclude `eligibility_quality` and `distress_concentration` and are
  labeled "score computed without eligibility verification (4 of 6 components)";
  composite alignment scores exclude the distress component (4 of 5 components); the
  CDFI Fund framework score excludes Higher Distress Targeting and Deep Distress
  Commitment (25 of 100 base points) and assigns no tier.
- **Degradation disclosure — exactly these surfaces** (both full-unavailable AND
  partial-unverified, where individual projects failed location verification):
  all four export formats (Word, PDF, Excel, Markdown) render a banner naming the
  unverified project IDs, with inline per-metric qualifiers ("67% (2 of 6
  unverified)" in the same cell/line as the figure); the pipeline analyzer summary;
  the `ReadinessScore` object (`partial=True` with a distinct unverified note —
  including when ALL projects are unverified while the dataset loaded fine); and the
  Streamlit pages (analyzer banner, scorer/optimizer partial tags, partial-labeled
  radar). Section A/B narratives render degraded phrasing instead of asserting
  unverified "N% of QEI" figures as fact, and the Markdown methodology note never
  cites a data source that did not load. A never-enriched pipeline defaults to
  `eligibility_data_status="unenriched"` (fail-closed), not "ok".
- **Optimizer before/after on one component basis** — the with/without-eligibility
  basis is computed once from the full input set and shared by every scoring call
  (before, greedy ranking, local search, after). Previously a mixed pipeline scored
  "before" without the distress component but an all-verified "after" subset with
  it, so the reported improvement was measured across two different scales.
- **`dimensional_scores` on fixed structural maxima** — section scores normalize
  against 50/50/10 regardless of a degraded `max_available`, so a degraded Community
  Outcomes 20/25 reads 40.0 (points earned of the structural section), not 80.0.
- **Uploads previously scored against sample CDE attributes while claiming
  zero-defaults** — uploaded pipelines scored against `CDEProfile.sample()`
  attributes (3 prior awards, 76% track-record alignment, third-party validation, …)
  while the analyzer page told upload users that missing CDE fields were "defaulted
  to 0/False". Uploads now get a neutral profile (no prior awards, empty scoring
  attributes), making that disclosure literally true; the sample profile is demo-only.
- **Tables never fabricate or downgrade** — the distress table's poverty-rate column
  is "See ACS" unconditionally (no more ">30%"/">20%" figures inferred from the
  distress label under a CDFI Fund data-source citation); unverified tri-state flags
  (native area, HMR, opportunity zone, severely-distressed) render "—"/"Unverified",
  never "No"/"N".
- Dependency floor raised: `nmtc-mapper>=0.3.4` (fails loud on data-load failure
  instead of serving sample data).

### Known Issues
- Upstream nmtc-mapper 0.3.5 known issue: the geocoder swallows transport errors and
  surfaces geocode failure as an "ineligible"-shaped result with
  `geocode_success=False`. Mitigated on the flagship side: the adapter checks
  `geocode_success` and treats those projects as unverified, not ineligible.
- Deferred to a later release: the distress breakdown's non-LIC bucket absorbs unverified
  projects (unverified counts in denominators; distinct unverified bucket pending);
  sample-data provenance and shared sample instances (`Pipeline.sample()` /
  `CDEProfile.sample()` return pre-verified fixtures marked "ok" and share module
  state; n=25 sampling); Streamlit AppTest coverage for the page-level banners and
  partial tags.

---

## [1.1.4] — 2026-06-22

Release-infrastructure release. No functional or behavioral changes to the application.

### Added
- CI workflow (`.github/workflows/ci.yml`): runs the test suite on push/PR across Python 3.9–3.12.
- Release workflow (`.github/workflows/release.yml`): tag-triggered, builds wheel + sdist,
  tests the built wheel in a clean venv across 3.9–3.12, and publishes to PyPI via OIDC
  Trusted Publisher (PEP 740 attestations). All actions SHA-pinned; a tomllib guard fails
  the release if the git tag and pyproject version disagree.

### Changed
- `scripts/release.sh` no longer uploads to PyPI; publishing is CI-only. It now runs a
  local pre-flight (tests + build) only.

### Notes
- 1.1.4 is the first release published via CI from a tagged commit. Earlier releases 1.1.0
  and 1.1.3 were published pre-CI from a local working tree and have no corresponding git
  tag; that historical gap is accepted and not reconstructed. Tagging discipline starts here.

---

## [1.1.3] — 2026-05-14

Bug-fix release: xlsx upload, CSV encoding fallback, and column name alignment for the
Pipeline Analyzer. The v1.1 template download-and-upload round trip now works end-to-end.

### Fixed

**Critical — xlsx upload broken (Bug 1)**
- **`streamlit_app/pages/1_Pipeline_Analyzer.py` / `nmtcapp/core/upload_handler.py`** —
  Uploading the v1.1 `.xlsx` template failed with `"Pipeline CSV missing required columns"`
  because `pd.read_excel(..., sheet_name="Pipeline")` defaulted to `header=0`, reading
  the title row ("Pipeline — NMTC Application Builder v1.1 | One row per project") as
  the sole column header and leaving all 28 real columns unnamed.
  Fixed by reading the Pipeline sheet via openpyxl directly (same pattern as CDE Profile
  sheet), detecting the v1.1 3-row preamble (title / section banners / column headers)
  by checking cell A1, and using row 3 as the header row.

**Critical — column name drift between template and parser (Bug 3)**
- The upload handler contained a dead alias mapping that expected column names
  (`qei_millions`, `total_project_cost_millions`, `jobs_created`) that exist in neither
  the xlsx template ("QEI ($M)", "Total Cost ($M)", "Jobs Created") nor the CSV files
  (`qei_request`, `total_project_cost`, `expected_jobs_created`). This meant that even
  after fixing Bug 1, a template upload would still fail column-name validation.
  Fixed by adding `_XLSX_PIPELINE_COL_MAP` — a complete display-name → snake_case mapping
  for all 28 Pipeline sheet columns — and multiplying the `QEI ($M)` / `Total Cost ($M)`
  columns by 1,000,000 to convert from the template's human-readable millions to the
  parser's raw-dollar convention.

**High — CSV encoding failure on Windows-1252 files (Bug 2)**
- `pd.read_csv()` defaulted to UTF-8, causing `"'utf-8' codec can't decode byte 0xd2"`
  when users uploaded a CSV exported from Excel on Windows (default cp1252/Windows-1252
  encoding). Fixed with a `utf-8 → utf-8-sig → cp1252 → latin-1` fallback chain; a
  `logging.WARNING` is emitted when a non-UTF-8 encoding is used.

### Changed

- **`nmtcapp/core/upload_handler.py`** (new module) — `load_uploaded_pipeline()` and all
  its helpers (`_read_pipeline_sheet_from_wb`, `_read_csv_with_encoding_fallback`,
  `_parse_cde_profile_from_wb`, `_XLSX_PIPELINE_COL_MAP`) extracted from the Streamlit
  page into this importable module so they can be unit-tested without a Streamlit runtime.

- **Sidebar help text** — updated to reflect that the `.xlsx` template can be uploaded
  directly (no "save as CSV" step), and that CSV files must use the snake_case column
  names from `pipeline_template.csv` with raw dollar values (not millions). UTF-8 and
  Windows-1252 encodings are both noted as accepted.

- **Download button tooltip** — updated from "Edit, save as CSV, then upload" to
  "Fill in your projects, save, and upload the .xlsx directly."

### Added

**Tests**
- `tests/test_template_roundtrip.py` — 3 tests verifying the primary user journey:
  (1) loading the v1.1 template, adding 3 data rows, saving as xlsx bytes, passing to
  `load_uploaded_pipeline`, and asserting a `Pipeline` with 3 projects;
  (2) correct QEI / cost / jobs values after $M → raw-dollar conversion;
  (3) CDE Profile sheet parses to a non-empty dict without error.
- `tests/test_csv_encoding.py` — 5 tests verifying that cp1252-encoded CSVs (smart
  quotes, accented characters, byte 0xd2, trademark symbols) parse correctly, and that
  UTF-8 and UTF-8-with-BOM files still work.

---

## [1.1.2] — 2026-05-13

Documentation and visualization correctness release: all user-visible references to the old 5-dimension model replaced with the current CDFI Fund CY 2024-2025 framework.

### Fixed

**Critical — broken visualizations (C1, H7)**
- **`plot_readiness_radar`** (`nmtcapp/visualization/maps.py`) — `_DIM_MAP` updated from five old objective keys (`distress_concentration`, `geographic_diversity`, `impact_intensity`, `sector_diversity`, `pipeline_quality`) to the three current CDFI Fund section keys (`business_strategy`, `community_outcomes`, `priority_points`). All axis values were previously 0.0; now render correctly. Benchmark reference lines updated to HQ section minimums (BS/CO: 80/100, PP: 70/100). Title updated to "CDFI Fund Section Score Radar". Tier colors updated to `Top Tier / Highly Qualified / Not Qualified`.
- **Streamlit Pipeline Optimizer before/after chart** (`streamlit_app/pages/3_Pipeline_Optimizer.py`) — Replaced broken grouped bar chart (which looked up old objective keys in the new CDFI Fund `dimensional_scores` dict, producing all-zero bars) with: (a) a 3-metric display of CDFI Fund section scores before optimization when `win_score` is in session state, and (b) the optimizer dimension delta chart that was already working correctly as the fallback.

**Critical — stale documentation (C2, C3)**
- **`docs/workflow/win-alignment.md`** — Full rewrite. Previous 174-line document described the old 5-dimension model (Distress 35%, Impact 25%, Geographic 20%, Sector 15%, Pipeline 5%) with stale code examples. New document is a workflow companion to `docs/reference/methodology.md`, covering: basic usage, reading `WinProbabilityScore` output fields, tier classification logic with code examples, CDE attribute supply (YAML vs. inline dict), graceful degradation table, sub-score drill-down pattern, and Phase 2 flags.
- **`docs/index.md`** — Three targeted edits: "five analyses… distress concentration, geographic diversity…" → CDFI Fund CY 2024-2025 three-section framework; Win Alignment Scoring card updated to "Not Qualified / Highly Qualified / Top Tier"; methodology disclosure updated to reference published criteria rather than "historical winner patterns".

**High — stale content and broken notebook (H1–H8)**
- **`CITATION.cff`** — `version` updated `1.0.0` → `1.1.2`; `date-released` updated `2025-05-09` → `2026-05-13`; abstract rewritten to describe CY 2024-2025 scoring framework.
- **`docs/installation.md`** — Version comment `# "1.0.0"` → `# prints the installed version` (version-agnostic; no update needed on each release).
- **`README.md` quickstart comment** — `66/100 [competitive]` → `90/100 [Highly Qualified]` (actual output from `CDEProfile.sample()`). Also updated `score.competitive_tier` to `score.tier` in the print statement.
- **`README.md` "The Solution" paragraph** — Replaced "every dimension the CDFI Fund scores: distress concentration, geographic diversity…" with CDFI Fund CY 2024-2025 three-section framing.
- **`README.md` "What It Does" bullet** — Replaced "5-dimensional score (0–100) against CY2020–2024 winner patterns" with current CDFI Fund section framework.
- **`README.md` notebook table** — Updated notebook 03 description from `5.5 → 65.9 → 79.1/100 — weak→competitive` (old model scores) to `16 → 90 → 96/100 — Not Qualified → Highly Qualified → Top Tier` (actual executed output).
- **`examples/03_intelligence_and_optimization.ipynb`** — Fixed code bug in 7 cells: `result_weak.pipeline_result` and `result_improved.pipeline_result` (attribute does not exist on `PipelineAnalysisResult`) → `result_weak` and `result_improved` directly. Executed all 27 cells; 16/17 code cells have saved outputs (import cell has none, as expected). Arc confirmed: Not Qualified (16/100) → Highly Qualified (90/100) → Top Tier (96/100).
- **`templates/cde_profile_sample.yaml`** — Calibration comments corrected: Community Outcomes `45/50` → `47/50`, Priority Points `7/10` → `9/10`, Aggregate `~88/100` → `~90/100`.

### Added

**Tests**
- `tests/test_radar_chart_keys.py` — 4 tests asserting: (1) `dimensional_scores` has exactly the 3 CDFI Fund section keys, (2) old 5-dimension keys are absent, (3) radar chart axis values are non-zero for the sample pipeline, (4) `plot_readiness_radar` source does not reference old dimension keys. This is the structural test that would have caught the C1/H7 regression.
- `tests/test_sample_score.py` — 2 smoke tests asserting `CDEProfile.sample()` composite score is within ±2 of 90 and tier is Highly Qualified or Top Tier. Catches future scoring drift without a README update.
- `tests/test_sample_yaml_score.py` — 5 smoke tests asserting `cde_profile_sample.yaml` section scores (BS: 43/50, CO: 47/50, PP: 9/10, aggregate: 90/100) are within ±2 of documented values. Catches drift between YAML calibration comments and the scoring model.

---

## [1.1.1] — 2026-05-13

Patch release: fix `__version__` mismatch and add packaging guard tests.

### Fixed

- **`__version__` mismatch** — `nmtcapp.__version__` now reads from package metadata via `importlib.metadata` instead of a hardcoded string, eliminating the `1.0.0` / `1.1.0` drift introduced in the 1.1.0 release.
- **Version sync test** — `tests/test_version.py::test_version_sync` asserts `nmtcapp.__version__ == importlib.metadata.version("nmtc-application-builder")`; fails immediately if the two diverge again.
- **Wheel completeness test** — `tests/test_wheel_completeness.py::test_wheel_completeness` builds the wheel from source, installs it in an isolated venv, and imports every public submodule; run with `pytest -m wheel`.

---

## [1.1.0] — 2026-05-12

Methodology realignment: scoring framework replaced with CDFI Fund's published CY 2024-2025 Review Process criteria.

### Changed

**Scoring framework — `nmtcapp/intelligence/win_probability.py`**
- Replaced 5-dimension winner-pattern alignment model (Distress 25%, Geographic 20%, Sector 15%, Impact 25%, Pipeline 15%) with the CDFI Fund's published two-section framework
- `WinProbabilityScore` now reports: Business Strategy (0–50 pts), Community Outcomes (0–50 pts), Priority Points (0–10 pts), aggregate base score (0–100), aggregate with priority (0–110), tier classification, and gating notes
- Tier classification: **Not Qualified** (< 85 aggregate or either section < 40) → **Highly Qualified** (85–94, both sections ≥ 40) → **Top Tier** (≥ 95, both sections ≥ 45)
- `WinProbabilityModel.score()` accepts an optional `cde_attributes` dict for CDE-level inputs (product flexibility, track record, board composition) that are not derivable from pipeline data alone
- Old `composite_score`, `dimensional_scores`, `competitive_tier` fields retained for backward compatibility

**Recommendations — `nmtcapp/intelligence/recommendations.py`**
- `Recommendation` dataclass gains a `citation` field — each recommendation now cites the specific CDFI Fund Review Process section it addresses
- Valid categories updated: `business_strategy`, `community_outcomes`, `priority_points`, `pipeline`
- Engine dispatches to section-specific recommendation generators when a `WinProbabilityScore` is available; falls back to pipeline-level analysis otherwise

**CDE profile — `nmtcapp/core/cde.py`**
- `CDEProfile` gains an `extra: Dict` field; `from_yaml()` captures unknown YAML keys into `extra` so new scoring attributes can be added without changing the schema
- `CDEProfile.sample()` updated for Riverbend Community Capital to include CDFI Fund scoring attributes (products, track record, governance) targeting the Highly Qualified tier (~87–88/100)
- `Application.score_win_probability()` passes `cde.extra` as `cde_attributes` automatically

**Thresholds — `nmtcapp/data/benchmark_thresholds.py`**
- Added CDFI Fund CY 2024-2025 published thresholds: `HIGHLY_QUALIFIED_AGGREGATE_MIN=85`, `HIGHLY_QUALIFIED_SECTION_MIN=40`, `TOP_TIER_AGGREGATE_MIN=95`, `TOP_TIER_SECTION_MIN=45`, `SEVERE_DISTRESS_MIN_PCT=0.85`, `DEEP_DISTRESS_MIN_PCT=0.20`, `DBC_PRIORITY_YEARS_MIN=5`, `DBC_VOLUME_PCT_MIN=0.70`, `UNRELATED_ENTITIES_MIN_PCT=0.90`
- Legacy winner-pattern thresholds retained for `HistoricalBenchmarks` backward compatibility

**Streamlit demo — `streamlit_app/pages/2_Win_Alignment_Scorer.py`**
- Replaced 5-dimension radar chart with stacked horizontal bar showing all 9 CDFI Fund sub-criteria (4 Business Strategy + 5 Community Outcomes)
- Added aggregate gauge with tier zone color coding (Not Qualified / Highly Qualified / Top Tier)
- Added section minimum status badges and tier badge
- Recommendations panel now displays CDFI Fund citation per recommendation

**Methodology documentation**
- `docs/reference/methodology.md` — fully rewritten: sub-score formulas, gating thresholds, Phase 2 considerations, and "what is not modeled" disclosure
- `streamlit_app/pages/4_About_and_Methodology.py` — updated to reflect the new framework
- `templates/cde_profile_sample.yaml` — updated for Riverbend Community Capital with new scoring fields

**Demo notebook — `examples/03_intelligence_and_optimization.ipynb`**
- Rewritten to walk through Not Qualified → Highly Qualified → Top Tier arc
- Each stage shows CDFI Fund section scores, gating notes, and the specific attribute changes required to advance tiers

### Added

- `distress_breakdown` dict now includes both `pct_deep_or_severe` (combined) and `pct_deep` (deep-only) keys, supporting separate Deep Distress Commitment scoring

**`Pipeline.from_csv()` crash-safety hardening**
- Blank required numeric fields (`total_project_cost`, `qei_request`, `qlici_amount`, `expected_jobs_created`) now raise a friendly `ValueError("'field_name' is required but was left blank")` instead of a raw `cannot convert float NaN to integer` traceback
- Blank required string fields (`project_id`, `state`, etc.) now raise a friendly error instead of silently producing `"nan"` string values
- `expected_jobs_retained` left blank now defaults to 0 instead of crashing
- Comment rows (lines where `project_id` starts with `#`) are silently skipped — uploading `pipeline_template.csv` (which contains inline documentation comments) no longer triggers a confusing parse error
- Empty files / header-only files now raise: `"No project rows found. The file contains only column headers or comments. Please add your project data rows before uploading."`
- Added `_required_str()`, `_required_float()`, `_required_int()`, `_int_with_default()` private helpers

**Tests — `tests/test_csv_robustness.py`** (19 new tests)
- `TestBlankRequiredNumericFields` (6): blank jobs_created, total_cost, qei, qlici, jobs_retained defaults, missing jobs_retained column
- `TestBlankRequiredStringFields` (4): blank project_id, blank state, error includes row ID, bad row in multi-row file
- `TestCommentRowsAndEmptyTemplates` (5): single comment skipped, multiple comments skipped, comment-only → no-data error, empty header-only → no-data error, actual `pipeline_template.csv` file triggers no-data error (not a raw crash)
- `TestValidCsvStillParses` (4): good row, strong sample, weak sample, v1.0 CSV without flag columns
- Sub-score formulas documented in `docs/reference/methodology.md` with explicit disclosure that within-section point weights are this tool's interpretation (the CDFI Fund does not publish exact sub-criterion point values)

**Template v1.1 — `templates/pipeline_template.xlsx`**
- Rebuilt as a 4-sheet Excel workbook: **CDE Profile**, **Pipeline**, **Instructions**, **Valid Values**
- **CDE Profile sheet** (Sheet 1): 30 columns covering CDE identity + all CDE-level scoring inputs (Business Strategy, Community Outcomes, Priority Points, Phase 2 flags). One data row per CDE; Y/N, state, org-type, and application-round dropdowns.
- **Pipeline sheet** (Sheet 2): 28 columns — all prior fields retained plus 7 new fields:
  - `qalicb_name` — QALICB legal entity name (was synthesised automatically, now explicit)
  - `closing_target_date` — target closing date (was in CSV template but missing from xlsx)
  - `native_area` (Y/N) → `pct_native_area` → Community Outcomes Special Targeting sub-score
  - `high_migration_rural` (Y/N) → `pct_high_migration_rural` → Special Targeting
  - `us_territory` (Y/N) → `pct_us_territories` → Special Targeting
  - `persistent_poverty` (Y/N) → `pct_persistent_poverty` → Special Targeting
  - `below_market_rate` (Y/N) → `products_below_market_pct` → BS Product Flexibility sub-score
  - `unrelated_entity` (Y/N) → `unrelated_entities_pct` → Priority Points Unrelated Entities
  - `opportunity_zone` (Y/N) — informational
- **Instructions sheet** (Sheet 3): field-by-field documentation, scoring framework summary, graceful-degradation table, methodology disclosure
- **Valid Values sheet** (Sheet 4): dropdown source lists for all validated fields
- Brand styling: navy `#1B438C` section banners, section color coding per category, frozen header rows, sample data rows

**`PipelineProject` v1.1 — `nmtcapp/core/pipeline.py`**
- 4 new optional boolean fields: `is_us_territory`, `is_persistent_poverty`, `is_below_market_rate`, `is_unrelated_entity`
- `from_csv()` reads the new flag columns (`us_territory`, `persistent_poverty`, `below_market_rate`, `unrelated_entity`, `opportunity_zone`, `native_area`, `high_migration_rural`) with Y/N/yes/no/true/false/1/0 parsing via `_optional_bool()`
- `to_dict()` includes all new flags

**`analyze_distress_concentration()` v1.1 — `nmtcapp/intelligence/distress_analysis.py`**
- Returns 4 new QEI-weighted percentage keys computed from per-project flags: `pct_us_territories`, `pct_persistent_poverty`, `pct_below_market_rate`, `pct_unrelated_entity`

**`WinProbabilityModel` v1.1 — `nmtcapp/intelligence/win_probability.py`**
- `_score_product_flexibility()`: falls back to pipeline-derived `pct_below_market_rate` when `products_below_market_pct` is absent from `cde_attributes`
- `_score_special_targeting()`: reads `pct_persistent_poverty` and `pct_us_territories` from pipeline distress breakdown as fallback when not in `cde_attributes`
- `_score_unrelated_entities()`: falls back to pipeline-derived `pct_unrelated_entity` when `unrelated_entities_pct` is absent from `cde_attributes`

**Streamlit Pipeline Analyzer v1.1 — `streamlit_app/pages/1_Pipeline_Analyzer.py`**
- Accepts v1.1 xlsx template: reads CDE Profile sheet with openpyxl (version-agnostic) and passes all 19 scoring attrs to the Win Alignment Scorer via `CDEProfile.extra`
- Computes pipeline-derived CDE-level pcts from per-project flags during file parsing and merges into `cde_attributes`
- Graceful degradation: when CDE Profile fields are absent, displays "not provided — sub-score defaulted to X" info panel before running analysis
- `get_or_create_app()` gains optional `cde_extra` parameter for injecting user-supplied CDE attributes

**Tests — `tests/test_template_fields.py`**
- `test_template_has_all_methodology_fields`: 11 assertions verifying the xlsx has all 4 sheets with the correct columns, sample data, and scoring flags
- `test_scoring_engine_inputs_match_template`: 5 assertions verifying the canonical scoring-engine attr key set matches the template, WinProbabilityModel reads all keys, distress analysis surfaces all pipeline-derived keys, and pipeline fallbacks work correctly for `below_market_rate` and `unrelated_entity`
- 16 new tests for template field alignment; total suite: 637 passing (up from 602)

---

## [1.0.0] — 2025-05-09

Initial public release. Four weeks of development, 544 tests passing.

### Added

**Week 1 — Core Foundation**
- `Pipeline` and `PipelineProject` classes with CSV ingestion and 20-project sample data
- `CDEProfile` class with YAML loading and sample data
- `Application` orchestration class — single entry point for all functionality
- Eligibility validation, completeness check, and consistency check
- Readiness scoring (0–100, grades A–D) across 5 weighted dimensions
- NMTC eligibility enrichment via `nmtc-mapper` with offline fallback
- Deal economics computation via `nmtc-calc` with manual fallback
- `PipelineAnalyzer` — distress, geographic, sector, and impact sub-analyses

**Week 2 — Output Renderers**
- `WordApplicationBuilder` — full NMTC application draft in `.docx`
- `ExcelApplicationBuilder` — multi-sheet workbook with dashboard, pipeline, and impact tables
- `PDFApplicationBuilder` — formatted PDF via ReportLab
- `MarkdownApplicationBuilder` — clean Markdown output for version control workflows
- Shared `styles.py` color palette and typography constants used across all renderers
- `Application.generate()` — produces all four formats in one call

**Week 3 — Intelligence Layer**
- `WinProbabilityModel` — 5-dimensional alignment scoring against CY2020–2024 winner patterns
- `HistoricalBenchmarks` — 9-metric tier comparison with methodology disclosure
- `RecommendationEngine` — quantified, prioritized improvement actions per dimension
- `PipelineOptimizer` — greedy construction + swap-based local search, no LP/MIP solver
- `OptimizationConstraints` — QEI budget, state diversity, sector, and eligibility constraints
- `analyze_winning_patterns()` and `compare_to_winners()` for pattern analysis
- Three executed example notebooks demonstrating full workflow

**Week 4 — Polish + Distribution**
- `nmtcapp.visualization` module — 5 publication-quality chart functions (300 DPI PNG)
  - `plot_pipeline_map` — project distribution on continental US map
  - `plot_distress_heatmap` — QEI by state with distress-level color coding
  - `plot_sector_distribution` — sector mix vs. winner patterns
  - `plot_readiness_radar` — 5-dimensional radar vs. competitive benchmark
  - `plot_winner_alignment` — pipeline metrics vs. winner p25/p50/p75
- `nmtcapp.cli` — `nmtcapp init`, `nmtcapp analyze`, `nmtcapp version` commands
- `templates/` — `pipeline_template.csv`, `pipeline_sample_strong.csv`,
  `pipeline_sample_weak.csv`, `cde_profile_template.yaml`, `cde_profile_sample.yaml`
- MkDocs documentation site with 13 pages deployed to GitHub Pages
- Streamlit interactive demo app (4 pages: Analyzer, Scorer, Optimizer, Methodology)
- Polished README with badges, architecture diagram, and honest limitations
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CITATION.cff`
- GitHub issue and PR templates
- Version bumped to 1.0.0; PyPI classifiers updated to Production/Stable

### Fixed

- `objectives.py` — distress scoring used wrong level strings (`"deep_distressed"` →
  `"deep"`, `"severely_distressed"` → `"severe"`), causing distress score to always be 0
- `sector_analysis.py` — `max_single_sector_pct` was missing from output dict, causing
  `win_probability._score_sector` to always apply a maximum concentration penalty (score = 0)
- `nmtc_mapper_adapter.py` — suppressed nmtcmapper's raw `print()` 404 messages using
  `contextlib.redirect_stdout`
- `pipeline_optimizer.py` — added no-regression guarantee: reverts to full pipeline if
  optimized subset scores lower than input
- `test_optimizer.py` — `test_eligible_only_filters` was mutating shared `_SAMPLE_PROJECTS`
  objects, causing cross-test `is_nmtc_eligible` contamination

---

## [0.2.0] — 2025-04-30

Weeks 1–3 development release (internal).

- Intelligence layer: `WinProbabilityModel`, `RecommendationEngine`, `PipelineOptimizer`
- Output renderers: Word, Excel, PDF, Markdown
- Core pipeline analysis and validation

## [0.1.0] — 2025-04-15

Initial development release (internal).

- Core `Application`, `Pipeline`, `CDEProfile` classes
- Basic validation and readiness scoring

---

[1.1.3]: https://github.com/Jaypatel1511/nmtc-application-builder/releases/tag/v1.1.3
[1.0.0]: https://github.com/Jaypatel1511/nmtc-application-builder/releases/tag/v1.0.0
[0.2.0]: https://github.com/Jaypatel1511/nmtc-application-builder/releases/tag/v0.2.0
[0.1.0]: https://github.com/Jaypatel1511/nmtc-application-builder/releases/tag/v0.1.0

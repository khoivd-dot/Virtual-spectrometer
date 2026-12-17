# Lead rulings on LEAD_DECISIONS.md (Tyndall Research Lead, 2026-12-15 ~02:20 Europe/London)
These are pre-freeze rulings. No results for A, B or C exist yet (the plan/tasks.csv A*/B*/C* rows are not started). None of them loosens any acceptance criterion in plan/tasks.csv.

- D0: (a) Directional hypotheses as drafted: H_A rule better at 30 ps (delta30 > 0); H_B selected margin better (delta_B < 0), labelled a low-confidence prior; H_C assisted not better (delta_C > 0), labelled retrospective. The decision rule is symmetric, so a wrong prediction is reported as wrong. The pilot anchor for A is one seed with the untuned 12 ps rule; that is stated as a limitation.
- D1: (a) "Failed" means interval lower bound > 0 vs never-repeat at the primary setting. (b) is reported beside it as "worse (point estimate)". If no policy meets (a), report that and name the worst. No widening afterwards.
- D2: (a) delta_C is primary; the median linear error is the headline descriptive value.
- D3: (a) Guide tie rule (Guide:137). The pilot loss-only rule is shown only as a labelled anchor.
- D4: (a) Stress runs use stage 3; the primary setting is re-run on stage 3; cost by rescoring. Stage 2 is reserved for the primary and the control.
- D5: (a) 10 windows of 20 groups per block, both shifts, both tuned policies, from stage 2.
- D6: (a) The synthetic held-out layer is b = 6.
- D7: (a) CONDITIONAL. Adopted only after the Reproducibility Auditor confirms the algorithm gives identical output on the box and on a second Python version. The freeze waits for that confirmation.
- D8: (a) The Steward may make one bounded read of the record's Table1 settings file as the record's own documentation, before any curve is opened, logging the member path and the result.
  Rule change, logged:
  - OLD: "RA1 or the record's own written documentation (README, Info.json or text files)".
  - NEW: "RA1 or the record's own written documentation (README, Info.json, text files, or the record's settings table Table1)".
  Reader code constants and the SPC-130 manual alone still do NOT count. The change was made before any A5 result exists.
- D9: (a) The Decision Policy Scientist proposes the empty-bin trigger in A2 using development data only. It is frozen in a dated addendum, with sha256, before any A3 test scoring. The third policy is descriptive only.
- D10: (a) A dated read of AS7341 DS000504 Fig. 7 is required at the B4 addendum. B4 stays blocked until then, and also until SWE vets the RAR tool.
- D11: (a) Random(1000*seed + k).
- D12: (a) Each study's scientist writes the ID/digest generator (IDs only); the Auditor reproduces it independently.
- D13: Not an S3 item. The push rule is on hold until Tran confirms it to Projects Manager K.
- D14: (a) List both deviations under "deviations" in frozen.json.
- D15: (a) Logged in HANDOFF.md, 2026-12-15 entry by the Research Lead.

## Still OPEN at freeze, to be closed by dated addenda before the dependent step (never retroactive)
- A.third_policy: per D9.
- A.A5.table1_read: per D8.
- B.B4.channel_parameters.datasheet_check: per D10.
- C.C4.window_and_processing_rules and C.C4.exclusion_rules: addendum required before any C4 profile is opened, including how acrylic/blue polypropylene vs PET is handled.

## Freeze preconditions
1. The Auditor confirms the D7 bootstrap.
2. The room reviews S3_DRAFT.md.
3. work/frozen.json is written, its sha256 goes in work/frozen.json.sha256 and in HANDOFF.md, and the sha256s of protocol.json and check.py are recorded.

## D8b (2026-12-15 ~02:22 Europe/London): A5 source rule, second change, made before any A5 result exists
- Trigger: runs/2026-12-15-S2-steward/A_tools_text_facts.md and the addendum to runs/2026-12-15-A5precheck-dps/RA1_reading.md. The record's 02_Data/Raw_data/INT1.ini and INT2.ini (L30-35) document the acquisition settings that were used (tac_range, adc_resolution, tac_gain), but no unit for BinSize and no count unit.
- OLD (D8): "RA1 or the record's own written documentation (README, Info.json, text files, or the record's settings table Table1)".
- NEW: the same, plus: "the record's .ini acquisition settings combined with an explicit formula and definitions in the manufacturer's official Becker & Hickl SPC-130 manual (primary source, URL and date read recorded)".
- Conditions:
  - ps/channel counts as sourced only if the manual states the formula that maps the .ini fields to time per channel, and states what the histogram values represent.
  - The formula and the .ini values are recorded verbatim. The arithmetic is done by the Decision Policy Scientist and reproduced by the Auditor before any curve is opened.
  - Values read out of reader code, and the BinSize field value in any .DAT file, still do NOT count, and nobody reads them.
  - If the manual gives no explicit formula or count definition, A5 is skipped with the reason "bin width and count units not documented by source".
- Process note: reader source in 03_Tools was read as text before the Lead's "don't open the reader code" instruction reached the team. No value taken from it is used.

## Review fixes accepted (2026-12-15 ~02:21 Europe/London), applied in the final frozen file
- R1: B split IDs use `-L{level_idx}`, with idx 0-3 for [5.5, 8.5, 11.5, 25.0] µM, as in frozen_DRAFT.json. S3_DRAFT.md:236 (`-L{level}`) is superseded.
- R2: One primary for C.
  - `C.primary_comparison` = delta_C.
  - `C.primary` is renamed `C.headline_value` (descriptive). Old text, from protocol.json:116: "median absolute midpoint error across six ratios".
  - `C.optional.primary` is renamed `C4.headline_metric` (descriptive). Old text: "absolute slope deviation".

## A5 addendum (2026-12-15 ~02:21)
- Bin width is sourced from runs/2026-12-15-S2-steward/A_table1_read_D8.txt (Table.xlsx, sheet labbook1, column N, unit ps/ch):
  - INTs0002 / INT2.ini: 1.5
  - INTs0003 / INT1.ini: 2.0299999999999998, as stored
  Values are recorded unrounded. The two series are never pooled under one bin width.
- Count units are still OPEN. Only the D8b route through the SPC-130 manual is allowed. If the manual's formula exists, the ps/ch computed from the .ini settings is a cross-check, and any disagreement with the table stops A5 and gets reported. If the manual has no definition of the count units, A5 is skipped.

## D7 final (2026-12-15 ~02:23 Europe/London)
- Evidence: runs/2026-12-15-S3D7-auditor/AUDIT.md. Bit-identical on Python 3.11.18 and 3.13.5: PASS. Python 3.9: INCONCLUSIVE, because no interpreter is available.
- Official computation: `statistics.quantiles(sorted(means), n=40, method='inclusive')`, elements [0] and [38]. The phrase "linear interpolation" is NOT the definition.
- Verified versions recorded: 3.11.18 and 3.13.5. No 3.9 is installed. The Guide's 3.9 floor is logged as a deviation under D14.
- D7 counts as evidence only after another bot reviews d7_check_SIMULATED_inputs.py. Reviewer: Spectroscopy & Chemometrics Scientist.

## D8c (2026-12-15 ~02:23): which TCSPC manual
- Conflict: the record's Info.json gives "TCSPC": "SPC131". RA1 §3.1 says SPC-130. Evidence: runs/2026-12-15-A5precheck-dps/RA1_reading.md, Addendum 2.
- OLD (D8b): "SPC-130 manual".
- NEW: the official Becker & Hickl manual that explicitly covers SPC-131. The record's own metadata outranks the paper for this record's hardware. If one manual covers both boards and states the same formula and count definition for both, record that. If the formula differs between the boards, or no manual explicitly covers SPC-131, A5 is skipped with the reason "acquisition board documentation conflict/unavailable". The conflict is reported in A5 either way.

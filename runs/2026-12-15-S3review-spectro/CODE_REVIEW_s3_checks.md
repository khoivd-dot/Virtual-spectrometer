# Code review: runs/2026-12-15-S3-auditor/s3_checks.py
Reviewer: Spectroscopy & Chemometrics Scientist. Date: 2026-12-15 ~02:27 GMT. Nothing edited.
Script sha256: a73cbef40bcdb6befa6fd63d5841636a675b7c523f51f0890a38b21e09af1389 (64 lines)
Verdict: PASS for the claims it supports, with notes.

## Rerun
`python3 runs/2026-12-15-S3-auditor/s3_checks.py` from workspace root -> s3_checks_rerun_out.txt,
sha256 befc943e572bc2652a4e617a1f2480cdeeed37469791c0af202254c6ac498507, byte-identical to s3_checks_out.txt. BAD=1 (D8c cite 67-73 > 70 lines).

## Notes (none blocking)
1. Output shows 20 acceptance rows ("acceptance count 20 vs 20"); tasks.csv has 20 data rows. The room post said 21; correct AUDIT.md prose if it says 21.
2. Line 19 silently skips non-64-char digest values. Skipped: 'plan/tasks.csv and HANDOFF.md' (points to freeze_pre_state.sha256 / freeze_post_state.sha256), so those were not rehashed by this script.
3. Lines 32-37 skip R2-renamed keys without comparing them. Manual check: frozen C.headline_value.old_text_protocol_json_116 == protocol C.primary ('median absolute midpoint error across six ratios') and C.C4.headline_metric.old_text_protocol_json_139 == protocol C.optional.primary ('absolute slope deviation relative to the eight-point slope'). Both exact.
4. Lines 45-49 rebuild seeds from hard-coded constants (51000, 61000, range(4), k=1..3), not read from frozen.json. Constants match protocol.json seed_formula and stages {train:0, development:1, test:2, sensitivity:3}.
5. Line 58 checks only that a cite's upper line is <= file length, not the cited content. Line 62 passes on bare substring 'randrange'; the 'rng.random() ONLY' substring carries the check.

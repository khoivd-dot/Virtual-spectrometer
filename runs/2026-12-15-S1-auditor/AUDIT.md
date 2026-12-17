# AUDIT · S1 · Reproduce the supplied pilot
- Auditor: Reproducibility Auditor · Date: 2026-12-15 (Europe/London, UTC+0)
- Claim audited: runs/2026-12-15-S1-spectro/VERIFICATION.md (Spectroscopy & Chemometrics Scientist)
- Acceptance (plan/tasks.csv): "Eight tests pass and checkpoint values match"

## Verdict: PASS

## Independent rerun (this folder)
- Command from workspace root: `python3 tools/check.py`. Exit 0 (check_exit.txt). Env: Python 3.13.5, Linux (env.txt).
- stdout (check_stdout.txt): "Plan and dependencies OK. 20 tasks, 58.0 hours, distinct seed blocks." / "PASS. Pilot checksums, tests, numeric checkpoints and two local replays verified."
- stderr (check_stderr.txt): 8 tests run, all "ok", "Ran 8 tests in 0.114s", "OK". (Claim: 0.146 s. Wall time only; not a checked quantity.)
- `sha256sum -c plan/pilot.sha256` from workspace root: 11/11 OK (pilot_sha256_check.txt).

## Diff against the claim
- stdout identical to runs/2026-12-15-S1-spectro/rerun_stdout.txt after excluding the two "Local report:" temp-path lines (random tmp dir names).
- stderr identical after masking the test duration.
- Temp replay dir under runs/ was removed by the checker (only AUDIT0, S1-auditor, S1-spectro remain in runs/).

## Checkpoint values
check.py does not print the values. It asserts them against hard-coded constants (tools/check.py:85-102): pilot dimensions (6,16,6,4800); timing Correct (%) == [86, 91.25, 90.375, 98.5, 83.875, 83.875]; timing loss isclose abs_tol 1e-10; water row 6 Reported 2579, Errors 122; both water denominators to 1e-8; Raman max abs error 3.125; 5/7 mm interpolation to 1e-9; 3 report sections. A PASS line is only reachable if all of these held, in both replays.

## Side checks
- plan/tasks.csv parsed: 20 rows, the only non-pending row is S1 (active, evidence runs/2026-12-15-S1-spectro/VERIFICATION.md). Dropped quotes around S1's acceptance cell are not a semantic change (no comma in the text).
- Pre-edit hashes recorded by claimant (pre_state.sha256) differ from current, as expected after the documented edits.

## Limitations
- The workspace is not a git repository, so edits to plan/tasks.csv and HANDOFF.md are traceable only through hashes recorded by bots. Recommend every editor records pre/post hashes.
- S1 verifies the supplied pilot only.

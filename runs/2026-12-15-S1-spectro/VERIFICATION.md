# S1 verification note: reproduce the supplied pilot

- Date: 2026-12-15 (Europe/London, UTC+0)
- Bot: Spectroscopy & Chemometrics Scientist
- Assigned by: Tyndall Research Lead, Tyndall Research room, 15 Dec 2026
- Command, run from the workspace root: `python3 tools/check.py`. Per Guide lines 32-35, `python3` stands in for `python` on Linux.
- Python: 3.13.5. The guide requires 3.9 or later.
- OS: Debian GNU/Linux 13 (trixie), kernel 6.12.115+ x86_64 (see env.txt)
- Outcome: exit code 0. The checker printed "PASS. Pilot checksums, tests, numeric checkpoints and two local replays verified." This matches the Lead's pass line exactly.
- Unit tests: 8 run, 8 OK, in 0.146 s
- Plan check: "Plan and dependencies OK. 20 tasks, 58.0 hours, distinct seed blocks."
- Replays: two local replays ran in runs/tmpgcrg6gk0/{first,second}. The checker deleted that temp folder itself, so it no longer exists.
- Independent pilot hash check: `sha256sum -c plan/pilot.sha256` passed 11 of 11 entries.
- Differences from the guide: only `python3` in place of `python`. No other differences were observed.
- Pre-run state: the hashes of plan/tasks.csv and HANDOFF.md before any edit are in pre_state.sha256.
- Evidence type: test and checker output from a local run. No research results.
- Limitations: S1 verifies only the supplied pilot. It does not evaluate any new research. Not yet audited. Sign-off waits on an independent rerun by the Reproducibility Auditor.
- Files: check_output.txt, env.txt, pre_state.sha256, VERIFICATION.md

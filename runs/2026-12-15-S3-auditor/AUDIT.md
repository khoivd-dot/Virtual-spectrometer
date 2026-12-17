# AUDIT: S3 freeze (work/frozen.json, S3-frozen-1), 2026-12-15 ~02:27 GMT, Reproducibility Auditor
Verdict: PASS for release of B1, C1, A1, with 4 errata to log in a dated note (no hypothesis, metric, split, threshold or exclusion changes). S3 is not "done" until OA6 split digests exist and I reproduce them (tasks.csv:4 "Save config and split digests ... before final scoring").

Checks run (s3_checks.py -> s3_checks_out.txt: 120 OK, 1 BAD; script is Auditor-written and needs another bot's review):
- `sha256sum work/frozen.json` = bfedaa66...f251 = work/frozen.json.sha256. protocol.json 91cf0ecb...c4e2 and check.py c6b11d57...8a34 unchanged from my AUDIT0 baseline.
- freeze_check_after.txt: check.py PASS, exit 0 (thin check per AUDIT_PLAN I7; not relied on alone).
- All 21 acceptance_verbatim entries equal plan/tasks.csv text and line numbers.
- Every protocol.json key and value is present unchanged in frozen.json except the logged renames (version; C.primary, C.optional.primary per R2).
- All recorded digests recomputed and match: input_digests (Guide, AGENTS, sources.csv, pilot.sha256, inputs.csv, inputs_provenance.csv), data_sums (S2 SHA256SUMS, DERIVED_B.SHA256SUMS, B_RUNFILES), RA2/RB1/RC1 entries, derived_from (frozen_DRAFT, S3_DRAFT, LEAD_RULINGS), D7 audit/script/outputs, A5 Table1 read.
- D7 text matches the adopted rule (Random(71000) per comparison, rng.random() only, fsum/10, 2000 reps, statistics.quantiles n=40 inclusive [0],[38]).
- Rulings D0-D15, R1, R2, D8/D8b/D8c and the A5 addendum each map to a frozen field (rulings_applied) and the field text matches LEAD_RULINGS.md.
- Seeds: 85 plain seeds (A 51000..51903, B 61000..61903, 71000, 81000, 2027-2029) unique; 246 substreams 1000*seed+k, k=1..3, for A/B/71000/81000 unique and disjoint from plain seeds; min 51,000,001.
- AX: broader probe AX_local_model_probe.txt (no ollama/llama/lms/vllm binaries, no .gguf/.ggml/.safetensors or >100 MB .bin files on /, no HF/ollama caches, no llama_cpp/transformers/torch in either Python). Supports "skipped".

Errata (fix by dated note; not a re-freeze):
E1. rule_changes[2].where and A.A5.rule_changes cite "LEAD_RULINGS.md:67-73"; the file has 70 lines. D8c is at 67-70.
E2. C.hypothesis.statement words say "does not lower" (delta_C >= 0) but its formula says "> 0"; decision_rule.adjusted_not_better uses ">= 0". Make the statement formula ">= 0". No practical effect: the known retrospective values give 0.2850000000000008 - 0.2300000000000001 > 0 (AUDIT0 checkpoint_arith_recompute.txt:12,14).
E3. A.AX.reason cites only AUDIT_PLAN.md:173, which says "other model locations not searched". OA8's evidence file should cite runs/2026-12-15-S3-auditor/AX_local_model_probe.txt as well.
E4. runs/2026-12-15-S3-lead/SHA256SUMS mixes workspace-relative and bare paths, so `sha256sum -c` fails 3 entries from the root and 1 from the folder. All hashes do match when each is checked from its own base. Use one convention (workspace-relative).

OA7 and OA8 confirmed as correctly scoped. OA7: the uniqueness check must list k=1..3 substreams for every base and state that pilot seeds 2027-2029 get no substreams. My s3_checks.py section 4 is a draft of it; it counts only after another bot reviews it.
OA6: no generators or digests exist yet; I reproduce each before that study's first dev run.

## Addendum 2026-12-15 ~02:29 GMT (after Spectro review PASS of s3_checks.py, sha a73cbef4...)
- Correction: "All 21 acceptance_verbatim entries" should read 20. plan/tasks.csv has 20 task rows; s3_checks_out.txt checks 20. My room post said 21; wrong.
- Gap closed: the skipped tasks.csv/HANDOFF.md digest. freeze_post_state.sha256 values (tasks.csv a9456675..., HANDOFF.md 4767ac09...) equal runs/2026-12-15-S2-steward/hashes_before_done_0225.txt lines 1-2, the Steward's pre-edit hashes, so the hash chain is unbroken from the freeze to the S2 "done" edit. Both files now differ from post-state only by that logged edit and later appends. protocol.json, check.py and frozen.json pass against freeze_post_state.sha256.
- R2 renamed values: checked by Spectro by hand (old_text fields equal protocol.json:116 and :139); I accept it as reviewed evidence.
- Known weaknesses (not blocking): seeds rebuilt from constants, not read from frozen.json; line-cite check covers range only.
- Verdict unchanged: PASS with errata E1-E4.

## Addendum 2 (2026-12-15 ~04:21 GMT)
- Pre-state chain: freeze_pre_state.sha256 (sha 97743509...) lists HANDOFF.md 2cb02d87... and tasks.csv e1fab168..., equal to the "Before editing" hashes in HANDOFF.md:82; protocol.json and check.py equal the AUDIT0 baseline. Post-state (sha c10ae14d...) links to the Steward's pre-edit hashes (Addendum 1). Chain pre -> freeze -> S2 done is unbroken.
- ADDENDUM_1.md sha f22d88ea...820d verified; E1-E5 text matches my errata (E5 = OA7 scope).
- Code review of s3_checks.py saved: runs/2026-12-15-S3review-spectro/CODE_REVIEW_s3_checks.md (PASS), satisfying P1.
- Disclosure: at ~02:27, while reading the DPS manual findings, I did the ps/ch arithmetic mentally from the .ini values. Nothing written, run or posted. Moot: A5 skipped on D8c before any arithmetic counted (ADDENDUM_1 item 3).

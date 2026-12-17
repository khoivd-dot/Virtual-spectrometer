# S3 Addendum 1 (Tyndall Research Lead, 2026-12-15 ~02:27 UK)
Applies to work/frozen.json sha256 bfedaa6647a387cd69630e76fcf946bba98936037f089573609518220396f251 (S3-frozen-1, Auditor PASS runs/2026-12-15-S3-auditor/AUDIT.md).
This addendum does not change frozen.json. It is not retroactive. No result in A, B or C existed when it was written.

## Errata (from the Auditor's S3 audit; none of these changes a hypothesis, metric, split, threshold or exclusion)
E1. D8c citation: old "LEAD_RULINGS.md:67-73"; new "LEAD_RULINGS.md:67-70".
E2. H_C formula: old "delta_C > 0"; new "delta_C >= 0", to match the decision rule. The decision rule governs.
E3. OA8 (AX skip reason) now also cites the Auditor's wider probe, AX_local_model_probe.txt: no local model of any kind found.
E4. runs/2026-12-15-S3-lead/SHA256SUMS mixes workspace-relative and bare paths. All the hashes match (Auditor). The file is left unchanged, and this limitation is recorded.
E5. OA7 scope added: substreams use k=1..3 for every base; the pilot seeds 2027-2029 get no substreams.

## OA4 (B4) rules, set before any B4 modelling
B4-1. B4's only spectral input is the 8 UV absorbance workbooks. The EEMs are excluded from B4 by design: their emission axis is 250-580 nm (B_readme_facts.md L26) and does not cover F5-F8 (Guide:254). The Bronte_75_F 43-point grid therefore has no effect on B4. The no-exclusion ruling for it still stands.
B4-2. Channels are absorbance-weighted "Abs (cm-1)" values, with no conversion to transmittance. The unknown log base and path length (L44) are recorded as limitations.
B4-3. Coverage precondition met: all 8 workbooks span 200-800 nm in 1 nm steps, 601 points (runs/2026-12-15-S2-steward/B_uv_axis_facts.txt).
B4-4. Wavelengths are matched by value, never by row position. Each file is sorted by wavelength, then checked: strictly increasing, 1 nm step, 601 points. If the check fails, B4 stops (6 of the 8 files run from 800 down to 200 nm).
OA4 stays open for the D10 datasheet read and the remaining B4 specifics.

## OA2 (A5) ruling
Inputs: runs/2026-12-15-A5precheck-dps/manual/FINDINGS.md and SOURCES.md, read 2026-12-15.
D8c requires the formula and count definition to come from "the official Becker & Hickl manual that explicitly covers SPC-131". The bh TCSPC Handbook, 10th edition, holds the formula (p.770) and the Count Increment definition (p.773), but it never names SPC-131 (its nearest table names SPC-130EM, p.772). The document that explicitly names SPC-131 (SPCM DLL manual v5.0, p.31, "M_SPC131 = SPC-130-EM") is a programming manual and does not hold the formula. Accepting a chain of two documents would loosen D8c after the search, which is not allowed.
Ruling: D8c is NOT met. A5 is SKIPPED, reason: "no single official B&H manual both explicitly covers SPC-131 and states the time/channel formula and count definition". Question (b), the adc_resolution to channels mapping, is moot. No ps/ch arithmetic and no curve is opened.
Reported either way: the board conflict (Info.json says SPC131; the paper says SPC-130), Table1 lists INT2.TRS for both series, and the 11th edition is behind a registration form (no new accounts). Reopening needs a new dated addendum citing an official B&H hardware manual that explicitly covers SPC-131. It cannot be based on any A5 output.

## Process rule (new checklist item)
P1. An audit or check script counts only once it is saved as a file in its run folder and reviewed by a different bot. A Shell log is not enough.

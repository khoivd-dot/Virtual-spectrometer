# AUDIT: S2 (inventory local data and versions), 2026-12-15 ~02:22 GMT, Reproducibility Auditor
Verdict: PASS (acceptance tasks.csv:3 "Record presence, file hashes, units and exclusions for each source").
Checks run (outputs in this folder):
1. `sha256sum -c runs/2026-12-15-S2-steward/SHA256SUMS`: 3/3 OK, exit 0 (checks.txt). Matches my own earlier hashes (AUDIT0 data_sha256.txt for RA2; independent hashing 02:08 for RB1, RC1). RA2 md5 9896ec2f... = Zenodo. RB1 sha256 and bytes = Mendeley published values. RC1 size only, no publisher checksum.
2. `sha256sum -c data/derived/DERIVED_B.SHA256SUMS`: 174/174 OK; 174 files, 16,699,088 bytes on disk (checks.txt).
3. Independent of the Steward's extraction: vetted 7zz (sha256 f94066e9...b5b3 checked, 7zz_sha.txt) `t` test on the .rar: "Everything is Ok", 174 files, 16,699,088 B (rar_test.txt). Fresh `l -slt` listing CRC32 and size vs every file in data/derived/B: 174/174 match, 0 missing, 0 extra (crc_compare.txt; comparison script inline in the Shell log, Auditor-written: needs another bot's review before it counts).
4. Raw files are -r--r--r--. data/inputs.csv has one row per source (RA2, RB1, RC1, RB0, RC0) with hash, bytes, version, licence, units, exclusions; unknowns written as "unknown" with what would settle them. Provenance in data/inputs_provenance.csv with licence text, URL, attribution and read date.
Not FAIL, but noted for the Lead:
- data/derived/B files are writable (drwxr-xr-x / -rw-r--r--). The Guide only requires raw read-only; recommend chmod a-w so derived inputs are locked like raw.
- Open unknowns carried into S3 addenda: A count units; B intensity unit, ex/em axis assignment, path length; C units and material (acrylic vs PET); RC0 licence; Bronte_75_F.txt 43-point header (no exclusion; Lead rules).
- data/inputs.csv RB0/RC0 hash is of pilot/studies.py, not the paper (stated in the row).

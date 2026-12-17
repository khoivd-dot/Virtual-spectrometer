# Code review: runs/2026-12-15-S2-auditor/crc_compare.py (sha256 9d0514b0e3d185d042a111ff24b801ce362703bcfe679a9472b80dbba56f5d81)
Reviewer: Decision Policy Scientist, 2026-12-15. Verdict: CORRECT for the claim "174/174 CRC32+size match, 0 missing, 0 extra". Non-blocking notes only.
- L8-12 parser: the archive-header block (Path = the .rar) has no `Folder` key, so L13 excludes it; folders have `Folder = +`, excluded. OK.
- L13/L19: an empty `CRC = ` would compare '' != hex and count as bad (fails loud, safe). 7zz prints uppercase hex; '%08X' matches. OK.
- L19: CRC and size both checked, whole file read. OK.
- Note 1 (L20): "extra" is a total file count, not a name-set difference. With miss=0 and 174 archive paths, total=174 does imply 0 extra, provided archive paths are unique. Independent check (crc_recheck.py, dict keyed by path) confirms 174 unique paths, so the inference holds here. Suggest an explicit set difference in future audit scripts.
- Note 2: no duplicate-path check in the listing; covered by the same independent check.

# B (Mendeley 4zss49jycj v1) - README / documentation facts

Task S2, Research Data Steward. Written 2026-12-15 (UTC, after extraction). Source file: data/raw/B/Dataset_Inner Filter and TSS.rar (sha256 267acd97...9b1b, unchanged). Extracted with 7zz 26.06 into data/derived/B/ (174 files, 13 folders, 16,699,088 bytes). Member list: runs/2026-12-15-S2-steward/B_members.csv; sums: data/derived/DERIVED_B.SHA256SUMS.
Rules followed: no values changed; no analysis. Only header text, notes and axis labels were read (see "What I read" at the end). All quotes are verbatim from the files; "unknown" means not stated in any file of the archive.

## 1. There is no README
The archive holds 166 .txt and 8 .xlsx files (B_members.csv). No readme, pdf or docx; no "read me" sheet (each .xlsx has exactly one sheet: runs/2026-12-15-S2-steward/B_xlsx_header_text.txt). The dataset's own documentation is therefore:
- 7 `Note_*.txt` files (one per sample group except the nitrate folder, which has none),
- the metadata header lines inside each instrument .txt export,
- the header cells of the .xlsx files.

Paths below are relative to data/derived/B/Dataset_Inner Filter and TSS/.

## 2. Stated facts (quoted)

| Item | Quote | File and location |
|---|---|---|
| Blank | "Blank is a EEM of Milli-Q water" | Bronte/EEMs Bronte/Note_Bronte.txt L3 (same text L3 in all 7 Note files) |
| Raman file | "Raman is the emission wavelengths scan of a Milli-Q water sample collected at the interval of 1 nm and related to an excitation wavelength of 350 nm " | Note_Bronte.txt L5 (same in all 7) |
| Sample naming | "Name of sample files report the location where samples were collected,and the volume of sample mixed with Milli-Q water to reach a final volume of 100 mL." | Note_Bronte.txt L7 (same in all 7) |
| Filtered | "The last letter F denotes that samples were filtered at 0.7 µm." | Note_Bronte.txt L9 (same in all 7) |
| Unfiltered | "The letters UF denote that samples were unfiltered " | Note_Bronte.txt L11 (same in all 7) |
| UV workbook (Bronte) | "The file named UV_Bronte contains UV absorbance spectra of different dilutions of filtered samples of Bronte wastewater, and of the undiluted sample of the unfiltered Bronte wastewater" | Note_Bronte.txt L13 |
| UV workbooks (others) | "The file named UV_Paternò1_F contains UV absorbance spectra of different dilutions of filtered samples of Paternò 1 wastewater" (and the equivalent _UF, Paternò 2, Pozzillo lines) | Note_Paternò 1_F.txt L13 and L15; also Note_Paternò 1_UF.txt, Note_Paternò 2_F.txt, Note_Paternò 2_UF.txt, Note_Pozzillo_F.txt, Note_Pozzillo_UF.txt (L13, L15) |
| EEM header (151 files: 143 samples + 8 blanks) | "DATATYPE<TAB> 3 Dimensional Data" / "XYZUNITS<TAB> Nanometer;Nanometer;Emission" / "DECIMALSYMBOL<TAB> ." | L1-L3 of every EEM .txt, e.g. Bronte/EEMs Bronte/Blank7.txt (151 of 151 files identical: B_txt_header_consistency.txt) |
| EEM axes (labels, not data) | Line 4 starts "X/Y" then axis labels; first column of every later row is an axis label. 150 files: header row 220.0 to 450.0 nm, 47 points, step 5.0; first column 250.0 to 580.0 nm, 331 points, step 1.0 | L4 and column 1 of each EEM .txt; B_eem_axis_labels.txt |
| Raman header (8 files) | "DATATYPE<TAB> Fluorescence Spectrum" / "XYUNITS<TAB> Nanometer;Emission" / "DECIMALSYMBOL<TAB> ." | L1-L3 of Raman*.txt |
| Raman acquisition settings (8 of 8 files identical) | "ScanningSpeed=Fast", "ResponseTime=Auto", "SamplingInterval=nm1_0", "ExcitationSlitWidth=nm_5", "EmissionSlitWidth=nm_5", "Sensitivity=High", "UseSipper=False", "ExcitationWavelength=350", "EmissionStart=220", "EmissionStop=600" | Raman7.txt L385-L394 (trailer, 8 of 8 files identical: B_file_roles.txt) |
| UV workbooks, column headers | "Wavekength (nm)" (sic) and "Abs (cm-1)" at row 2 of UV_Bronte, UV_Paternò 1_F/_UF, UV_Paternò 2_F/_UF, UV_Pozzillo_F/_UF; "Wavelength (nm)" and "Abs (cm-1)" in the nitrate workbook | Row 2, e.g. UV_Bronte.xlsx sheet 'IFE diluizioni FILTRATO' A2 / B2; UV_wastewater with nitrate addition.xlsx sheet 'Prove nitrati filtrati' A2 / B2 |
| UV workbooks, sample labels (row 1) | "100 mL", "90 mL", ... "25 mL" (volume labels), and in UV_Bronte.xlsx AQ1 "100 mL unfiltered" | Row 1 of each workbook (B_xlsx_header_text.txt) |
| Nitrate workbook sample labels | "Reference sample", "NO3 5 mg/L", "NO3 10 mg/L", "NO3 15 mg/L", "NO3 25mg/L", "NO3 35 mg/L" | UV_wastewater with nitrate addition.xlsx A1, C1, E1, G1, I1, K1 |
| Nitrate folder file names | Wastewater_Reference sample.txt, Wastewater_5 mgL_nitrate.txt, ..._10, _15, _25, _35 mgL_nitrate.txt, Blank8.txt, Raman8.txt | EEMs with nitrate addition/ (B_members.csv) |

Dataset-page description (recorded earlier in data/inputs.csv RB1, not in the archive): absorbance 200-800 nm at 1 nm; fluorescence excitation 220-450 nm at 5 nm, emission 250-580 nm at 1 nm; slit widths 5 nm. Agreement with the files: EEM axis labels (220-450 nm step 5.0 and 250-580 nm step 1.0 in 150 of 151 files) and the Raman header ("ExcitationSlitWidth=nm_5", "EmissionSlitWidth=nm_5") agree with it. The UV range 200-800 nm was not checked beyond the sheet extent: each workbook sheet spans 603 rows (dimension A1:..603), i.e. 2 header rows + 601 rows, which would fit 200-800 nm at 1 nm; the wavelength values themselves were not read.

## 3. Units, as far as stated
| Quantity | Unit | Status |
|---|---|---|
| EEM X and Y axes | nm | stated ("Nanometer;Nanometer") |
| EEM Z (fluorescence intensity) | "Emission" | NO unit stated (not a unit; a.u./counts/QSU all unknown) |
| Which EEM axis is excitation and which is emission | not labelled in the file ("X/Y") | unknown from files; the page description plus the axis spacing (5 nm vs 1 nm) is consistent with columns = excitation, rows = emission, but that is an inference, not a statement |
| Raman scan | nm; intensity "Emission" | stated; no intensity unit |
| UV wavelength | nm | stated in header ("Wavekength (nm)") |
| UV absorbance | "Abs (cm-1)" | stated verbatim; path length, decadic vs natural base and instrument are NOT stated |
| Dilution labels | mL of sample made up with Milli-Q water to 100 mL | stated for sample file names (Note L7); for the .xlsx column labels ("100 mL" ...) the meaning is not stated separately; assumed same convention = unknown |
| Nitrate | "mg/L" with label "NO3" | stated as text; whether mg NO3-/L or mg NO3-N/L is not stated |
| Slit widths | nm_5 for excitation and emission | stated in Raman trailers only; the EEM files carry no acquisition settings |
| Filtration | 0.7 µm (F) vs unfiltered (UF) | stated |

## 4. Unknown (not stated anywhere in the archive)
- Fluorescence intensity unit (and any normalisation or Raman-unit scaling applied).
- Which EEM axis is excitation / emission (only inferable).
- Absorbance path length and baseline; spectrophotometer and fluorometer make/model.
- Excitation/emission slit widths, scan speed and sensitivity for the 143 sample EEMs and 8 blanks (stated for the 8 Raman scans only).
- Whether the "mL" labels in the .xlsx files equal the file-name convention.
- Sample locations: the notes say file names report "the location where samples were collected"; the dataset gives no coordinates or dates.
- Nitrate-folder sample origin and dilution: the folder has no Note file.
- What the three site names map to beyond the file names (Bronte, Paternò 1, Paternò 2, Pozzillo).

## 5. Anomalies recorded (no exclusion decided; for the Lead / S3)
1. Bronte/EEMs Bronte/Bronte_75_F.txt: header axis has 43 points (220.0 ... 450.0, steps 5.4 and 5.5), while the other 150 EEM files have 47 points at 5.0 nm. First-column axis is the normal 331 points. Evidence: B_eem_axis_anomaly.txt. Irregular excitation grid: if used, it needs a documented rule in S3.
2. Note file typos: "UV_Poaternò2_UF" (Note_Paternò 2_UF.txt L15) and "UV_Paternò1_F" (no space) versus real names "UV_Paternò 2_UF.xlsx" and "UV_Paternò 1_F.xlsx". Header typo "Wavekength (nm)" in 7 workbooks.
3. The folder "Paternò2" has no space while "Paternò 1" does.
4. Raman trailer "EmissionStart=220 / EmissionStop=600" differs from the EEM emission axis 250-580 nm. Not an error, just different scans.
5. The nitrate folder has no Note file.
6. Sheet names are Italian ("IFE diluizioni FILTRATO", "Prove nitrati filtrati", "Foglio1"); not translated here.
7. Archive entry modification times (files and folders) range 2016-02-22 to 2019-03-19 (7zz listing: runs/2026-12-15-S2-steward/B_listing_table.txt).

## 6. Counts (B_file_roles.txt)
143 sample EEMs, 8 blanks (Blank*.txt), 8 Raman scans, 7 notes, 8 xlsx = 174 files.

## 7. What I read
- All 7 Note files in full (text only).
- L1-L3 and every non-numeric line of all 166 .txt files (counted and compared by script; two sample header blocks printed in full).
- String cells of rows 1-3 of all 8 .xlsx files; no numeric cells.
- EEM axis labels (header row and first column of all 151 EEM files) as min/max/step/count.
- Correction for the record: while printing the header of Blank7.txt (b_txt_head.py) 37 data rows of that blank file (file lines 5-41) were printed to my own console output (not saved to any file). I did not use, analyse or store them. Nothing else was printed.

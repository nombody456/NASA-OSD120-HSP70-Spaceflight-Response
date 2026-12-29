# Dataset Acquisition & Local Setup Guide (`NASA OSD-120`)

Because the raw differential expression matrix from NASA's Open Science Data Repository (`~240 MB`) exceeds GitHub's standard file-size limits, it is excluded from this repository. Follow the steps below to download the exact dataset and reproduce all figures locally.

---

## Step 1: Download the Dataset from NASA OSDR
1. Navigate to the official **[NASA OSDR OSD-120 Study Page](https://nasa.gov)** (*Characterizing Arabidopsis Root Attractions [CARA] — SpaceX CRS-3*).
2. Scroll down to the **Files** browser section on the study page.
3. Expand the **`GeneLab Processed Data`** directory (or **`RNA-Seq`** processed files folder).
4. Open the **`Differential Expression`** subfolder.
5. Locate and download the following CSV file:
   ```text
   GLDS-120_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv
   ```
6. Place the downloaded `.csv` file inside the same working directory as the Python script you plan to run (`phase1_analysis/` or `phase2_hsp70_family/`).

---

## Step 2: Install Required Python Libraries
Ensure you have **Python 3.9+** installed, then install the required data-science packages via terminal:

```bash
pip install pandas numpy matplotlib
```

---

## Step 3: Run Either Analysis Pipeline
Navigate into the folder for the phase you want to reproduce and execute the script:

* **Phase 1 (Initial 3-Gene Compartmental Analysis):**
  ```bash
  cd phase1_analysis
  python phase1_pilot.py
  ```
* **Phase 2 (Full 14-Isoform HSP70 Family Expansion):**
  ```bash
  cd phase2_hsp70_family
  python nasa_family_pipeline.py
  ```

*(Note: Update the script filename in the commands above if you named your `.py` file differently.)*

---
*Copyright (c) 2026 Shahriyar Amaan. All rights reserved.*

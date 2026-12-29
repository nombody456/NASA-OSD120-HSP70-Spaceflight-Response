# Phase 2: Full 14-Isoform HSP70 Family Expansion & FDR Analysis

## Phase 2 Overview & Improvements Over Phase 1
Building directly on the limitations identified in Phase 1, Phase 2 expands the computational pipeline from 3 representative genes to all **14 core Heat Shock Protein 70 (HSP70) isoforms** expressed in *Arabidopsis thaliana* roots (`Col-0`, Dark Treatment, Space Flight vs. Ground Control) from **NASA OSDR Dataset ID: OSD-120**:

* **Complete Organelle Coverage (14 Isoforms):** Screens **9 Cytoplasmic**, **3 Endoplasmic Reticulum (ER)**, and **2 Mitochondrial** HSP70 isoforms simultaneously via vectorized `.isin()` Boolean masking and `pd.concat()`.
* **Genome-Wide Multiple-Testing Control (`Benjamini-Hochberg FDR`):** Evaluates unadjusted `P.value` alongside genome-wide false-discovery adjusted `Adj.p.value` across all **24,725 genes** to prevent false positives.
* **Enhanced Visualization (`Matplotlib`):** Renders a 300 DPI color-coded horizontal bar chart (`plt.barh()`) with exact $\log_2\text{FC}$ bar labels and automated `np.where()` asterisk flagging (`*`) for isoforms meeting unadjusted $p \le 0.05$.

![Compartmental Response of Root HSP70 Network Under Spaceflight Conditions](hsp70_family_analysis.png)

## Complete 14-Gene Results Summary

| TAIR ID | Gene Symbol | Compartment | $\log_2\text{FC}$ | % Change | Raw $p$-value | FDR Adj. $p$-value |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `AT1G09080` | `BIP3` (`HSP70-13`) | Endoplasmic Reticulum | +4.69 | +2486.78% | 0.3698 | `NaN` |
| `AT3G12580` | `HSC70-4` (`HSP70`) | Cytoplasm | +0.87 | +82.41% | 0.1803 | 0.6917 |
| `AT3G09440` | `HSP70-3` | Cytoplasm | +0.60 | +51.40% | 0.1878 | 0.6998 |
| `AT5G42020` | `BIP2` (`BIP`) | Endoplasmic Reticulum | +0.40 | +31.64% | 0.2092 | 0.7222 |
| `AT5G28540` | `BIP1` | Endoplasmic Reticulum | +0.33 | +25.80% | 0.2811 | 0.7785 |
| `AT4G16660` | `HSP70` | Cytoplasm | +0.16 | +11.77% | 0.4049 | 0.8449 |
| `AT4G37910` | `mtHsc70-1` | Mitochondria | +0.11 | +8.23% | 0.7879 | 0.9691 |
| `AT1G79920` | `AtHsp70-15` | Cytoplasm | +0.08 | +5.89% | 0.8268 | 0.9761 |
| `AT5G09590` | `HSC70-5` (`MTHSC70-2`) | Mitochondria | +0.06 | +4.18% | 0.8891 | 0.9860 |
| `AT1G11660` | `HSP70-16` | Cytoplasm | -0.08 | -5.10% | 0.8072 | 0.9722 |
| `AT5G02500` | `HSC70-1` (`HSP70-1`) | Cytoplasm | -0.09 | -5.99% | 0.7800 | 0.9667 |
| `AT1G79930` | `AtHsp70-14` (`HSP91`) | Cytoplasm | -0.17 | -11.17% | 0.4077 | 0.8456 |
| `AT5G02490` | `AtHsp70-2` | Cytoplasm | -0.42 | -25.01% | 0.4542 | 0.8700 |
| **`AT1G16030 *`** | **`HSP70-5` (`Hsp70b`)** | **Cytoplasm** | **-1.10** | **-53.34%** | **0.0201** | **0.3515** |

## Key Findings & Phase 2 Takeaways
* **Cytoplasmic Divergence & Nominal Hit (`AT1G16030 *`):** Across the **9 cytoplasmic isoforms**, expression varied widely in both directions, led by downregulation of **`AT1G16030`** (**-53.34%**, $\log_2\text{FC} = -1.10$), the **only isoform** across all 14 genes to cross unadjusted $p \le 0.05$ ($p = 0.0201$).
* **Consistent ER Upregulation & Low-Baseline Filtering (`BIP3`):** All **3 Endoplasmic Reticulum isoforms** trended upward (`BIP1` +25.80%, `BIP2` +31.64%, and `BIP3` +2486.78%). Notably, `AT1G09080` (`BIP3`) returns `Adj.p.value = NaN` in NASA's `DESeq2` output due to near-zero baseline read counts in ground-control roots (automatic independent filtering prevents low-count noise from distorting genome-wide FDR).
* **Mitochondrial Baseline Stability:** Both **2 mitochondrial isoforms** remained close to Earth baseline (+4.18% and +8.23%).
* **Statistical Verdict & Biological Interpretation:** Because **zero isoforms** survived Benjamini-Hochberg FDR correction ($\text{Adj. } p > 0.05$), we **fail to reject the null hypothesis** and refute uniform pan-organelle HSP70 hyper-activation. While small orbital sample sizes limit genome-wide statistical power, the directional trends suggest selective compartmental adjustment and ATP conservation rather than an energy-intensive whole-cell stress response.

---
*Copyright (c) 2026 Shahriyar Amaan. All rights reserved.*

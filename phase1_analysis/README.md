# Phase 1: Initial 3-Gene Compartmental Analysis

## Phase 1 Overview & Code Structure
This initial analysis screened **3 representative primary responder genes** from the Heat Shock Protein 70 (HSP70) network across three distinct cellular compartments in *Arabidopsis thaliana* roots (`Col-0`, Dark Treatment, Space Flight vs. Ground Control) from **NASA OSDR Dataset ID: OSD-120**.

The Phase 1 script consists of **110 lines of loop-free Python code** utilizing:
* **Pandas**: Uses vectorized Boolean masking to filter target TAIR gene rows instantaneously across the 240 MB dataset without slow loops.
* **NumPy**: Converts $\log_2$ fold change ($\log_2\text{FC}$) values into percentages via $\left(2^{\log_2\text{FC}} - 1\right) \times 100\%$.
* **Matplotlib**: Generates a 300 DPI high-resolution bar chart for compartmental comparison.

## Discovery Summary
By isolating primary responder genes in the HSP70 network across three separate cellular compartments, Phase 1 systematically screens expression behavior against an unadjusted alpha significance threshold ($p \le 0.05$):

* **Cytoplasm Fluid (`AT3G12580`)**: $p = 0.180339$ | **+82.41% Upregulation**
* **Endoplasmic Reticulum (`AT5G42020`)**: $p = 0.209179$ | **+31.64% Upregulation**
* **Mitochondria Battery (`AT5G09590`)**: $p = 0.889134$ | **+4.18% Baseline Stability**

![Compartmental Response of Root HSP70 Network](hsp_blunting_analysis.png)

**Phase 1 Conclusion:** The positive fold changes in the Cytoplasm (+82.41%) and Rough ER (+31.64%) align with my initial hypothesis that microgravity triggers targeted protein-folding chaperone upregulation, while the Mitochondria (+4.18%) remains stable to preserve vital ATP energy production. However, because all p-values exceed $\alpha = 0.05$, we fail to reject the null hypothesis—reflecting high biological variability across small spaceflight sample sizes rather than a statistically guaranteed systemic panic.

## Self-Reflection & Phase 1 Lessons Learned
As someone who independently learned to code through the CS50P course, this was my first major programming project. In my opinion, new learners should never wait until they know every skill before starting. I learned far more from making mistakes along the way than I would have if I had tried to plan the entire project perfectly beforehand. Along the way, I overcame several obstacles:

* **Replacing Slow Loops with Vectorization:** I initially wrote standard loops, but quickly realized they were too slow for massive datasets and risked crashing my computer. After further research, I switched to vectorized Boolean expressions in Pandas, which processed the data instantaneously.
* **Narrowing My Research Scope:** My initial parameters were far too broad—I simply wanted to compare Earth and Space samples of *Arabidopsis thaliana*. Through background research, I narrowed my focus specifically to the HSP70 gene family under dark treatment in the Col-0 ecotype, isolating root tissue since that is where the plant is most responsive to stress.
* **Automating Data Visualization:** When I first finished the analysis using NumPy and Pandas, I didn't know how to visualize the output and briefly considered sketching the graph by hand and uploading a photo. Learning Matplotlib allowed me to generate clean visuals—saving everyone from my horrible sketching skills!

## Limitation Motivating Phase 2
A key limitation of this initial phase is analyzing only **three** HSP70 genes rather than the full root HSP70 gene family, as well as relying on unadjusted raw p-values without genome-wide multiple-testing correction. In Phase 2, I hope to expand this pipeline to screen all **14 core HSP70 isoforms** across the Cytoplasm, Endoplasmic Reticulum, and Mitochondria using **Benjamini-Hochberg False Discovery Rate (`Adj.p.value`)** correction.

---
*Copyright (c) 2026 Shahriyar Amaan. All rights reserved.*

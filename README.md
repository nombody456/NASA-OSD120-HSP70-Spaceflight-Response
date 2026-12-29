# Transcriptomic Response & Compartmental HSP70 Upregulation in *Arabidopsis thaliana* Roots

## Inspiration for the Research
In my high school honors biology class, I learned that through evolution, organisms develop genes to adapt to their environments. If you throw a living Earth organism into the extreme environment of Earth's orbit, its cells face a massive structural crisis. Back home, severe stress forces a plant to launch an immediate molecular rescue team. Out in the microgravity of space, do these defense systems actually work, or do they completely collapse?

Hello, my name is Shahriyar Amaan! Today, I'm walking you through my bioinformatics data pipeline investigating whether the chronic physiological stress of microgravity blunts or hyper-activates the transcriptional upregulation of Heat Shock Protein 70 (HSP70) families inside *Arabidopsis thaliana* roots. To pull the curtain back on this molecular defense system, I went straight to the raw source: NASA's Open Science Data Repository.

## Hypothesis
Based on cellular stress models—where microgravity disrupts normal physical cues and causes newly synthesized proteins to unfold—my initial hypothesis was that spaceflight microgravity would **hyper-activate the plant root's HSP70 chaperone network across all organelles** (Cytoplasm, Endoplasmic Reticulum, and Mitochondria) to protect vulnerable folding proteins.

## Project Overview & Experimental Controls
This repository contains a loop-free Python bioinformatics pipeline analyzing the transcriptomic response of first-generation *Arabidopsis thaliana* root tissue subjected to spaceflight stress aboard the International Space Station (SpaceX CRS-3 CARA study), using raw differential expression data from **NASA Open Science Data Repository (OSDR), Dataset ID: OSD-120** (`24,725 genes × 598 columns`).

* **Isolating Microgravity (`Col-0` Dark Treatment):** Controls are programmatically locked to wild-type *Col-0* root tissue grown under a strict **Dark Treatment** cycle (`Space Flight` vs. `Ground Control`), filtering out light-driven phototropism and genetic mutation noise.
* **Mathematical Fold-Change Conversion:** NASA stores differential expression in $\log_2$ doubling steps ($\log_2\text{FC}$). The pipeline converts these values into intuitive percentage changes via:

$$\text{Percentage Change} = \left(2^{\log_2\text{FC}} - 1\right) \times 100\%$$

## Repository Structure & Research Progression

| Folder / File | Description | Scope & Statistical Methods |
| :--- | :--- | :--- |
| **[`DATA_SETUP.md`](DATA_SETUP.md)** | Dataset Acquisition & Setup Guide | Step-by-step instructions to download `GLDS-120` from NASA OSDR and reproduce all figures locally. |
| **[`phase1_analysis/`](phase1_analysis/)** | Initial 3-Gene Compartmental Analysis | Screens 3 representative HSP70 isoforms across Cytoplasm, ER, and Mitochondria using vectorized Pandas/NumPy and unadjusted $p \le 0.05$. |
| **[`phase2_hsp70_family/`](phase2_hsp70_family/)** | Full 14-Isoform HSP70 Family Expansion | Expands across all 14 core root HSP70 isoforms (9 Cytoplasm, 3 ER, 2 Mitochondria) with genome-wide **Benjamini-Hochberg FDR (`Adj.p.value`)** correction. |


## Getting Started
Because the raw NASA `GLDS-120` bulk RNA-seq matrix is ~240 MB, it is excluded from version control. Follow **[`DATA_SETUP.md`](DATA_SETUP.md)** to download the dataset from NASA OSDR and run either phase locally with `pandas`, `numpy`, and `matplotlib`.

---
*Copyright (c) 2026 Shahriyar Amaan. All rights reserved.*

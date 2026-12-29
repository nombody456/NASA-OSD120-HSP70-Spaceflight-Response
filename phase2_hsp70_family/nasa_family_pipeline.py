import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ====================================================================
# STAGE 1: DEFINE TARGET VARIABLES
# ====================================================================
print("Loading NASA OSD-120 data matrix...")
df = pd.read_csv("GLDS-120_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv", low_memory=False)
print(f"Dataset Shape: {df.shape}")

LFC_COL = 'Log2fc_(Col-0 & Space Flight & Dark Treatment)v(Col-0 & Ground Control & Dark Treatment)'
PVAL_COL = 'P.value_(Col-0 & Space Flight & Dark Treatment)v(Col-0 & Ground Control & Dark Treatment)'
ADJ_PVAL_COL = 'Adj.p.value_(Col-0 & Space Flight & Dark Treatment)v(Col-0 & Ground Control & Dark Treatment)'

# Map all 14 Arabidopsis HSP70 family TAIR IDs to their cellular compartments

Cyto_list = ['AT5G02500', 'AT5G02490', 'AT3G09440','AT3G12580', 'AT1G16030',
              'AT1G79930','AT1G79920', 'AT1G11660', 'AT4G16660']

ER_list = ['AT5G28540', 'AT5G42020', 'AT1G09080']

Mito_list = ['AT4G37910', 'AT5G09590']

# ====================================================================
# STAGE 2: VECTORIZED FILTERING & PERCENTAGE CALCULATION
# ====================================================================

# Create DataFrames for each cellular compartment and categorize each so that their compartment
# match to their respective organelle:

hsp70_Cyto = df[df['TAIR'].isin(Cyto_list)].copy()
hsp70_Cyto['Compartment'] = 'Cytoplasm'

hsp70_ER = df[df['TAIR'].isin(ER_list)].copy()
hsp70_ER['Compartment'] = 'Endoplasmic Reticulum'

hsp70_Mito = df[df['TAIR'].isin(Mito_list)].copy()
hsp70_Mito['Compartment'] = 'Mitochondria'

# Combine all the DF's into one Master DataFrame to compare the data side by side:
master_df = pd.concat([hsp70_Cyto, hsp70_ER, hsp70_Mito], axis=0)

# Calculate the raw percentage change from the logarithmic base-2 column:
master_df['Calculated_Percentage_Change'] = (np.power(2, master_df[LFC_COL]) - 1) * 100

master_df = master_df.sort_values(by='Calculated_Percentage_Change', ascending=True)

pd.set_option('display.width', 1000)
print(master_df[['TAIR', 'SYMBOL', 'Compartment', LFC_COL, PVAL_COL, ADJ_PVAL_COL, 'Calculated_Percentage_Change']])
# ====================================================================
# STAGE 3: DATA VISUALIZATION (MATPLOTLIB HORIZONTAL BAR CHART)
# ====================================================================

# Color-code each compartment to stand out on the graph by creating a dictionary and storing it to the varibale 'bar_colors'
color_map = {'Cytoplasm': 'orangered', 'Endoplasmic Reticulum': 'mediumseagreen', 'Mitochondria': 'royalblue'}
bar_colors = master_df['Compartment'].map(color_map)

# Graph dimensions
plt.figure(figsize=(10, 7))

# Brief boolean mask to highlight any nominally significant values in the sample wiht a '*'
master_df['Plot_Label'] = np.where(master_df[PVAL_COL] <= 0.05, master_df['TAIR'] + ' *', master_df['TAIR'])

bars = plt.barh(master_df['Plot_Label'], master_df[LFC_COL], color=bar_colors, edgecolor='black')

# Desgin tweaks
plt.axvline(0, color='black', linewidth=1.2, linestyle='--')
plt.xlabel('Log2 Fold Change (Space Flight vs. Ground Control)', fontsize=12, fontweight='bold')
plt.ylabel('Arabidopsis HSP70 Gene (TAIR ID)', fontsize=12, fontweight='bold')
plt.title('Compartmental Response of Root HSP70 Network\nUnder Spaceflight Conditions (OSD-120)', fontsize=13, fontweight='bold', pad=15)
plt.bar_label(bars, fmt='%.2f', padding=4, fontsize=9)

# Width dimensions
plt.xlim(-1.6, 5.2)

# A legend key for extra clarification to differentiate each bar and which compartment it is.
legend_items = [
    Patch(facecolor='orangered', edgecolor='black', label='Cytoplasm'),
    Patch(facecolor='mediumseagreen', edgecolor='black', label='Endoplasmic Reticulum'),
    Patch(facecolor='royalblue', edgecolor='black', label='Mitochondria'),
    Patch(label='* Raw p ≤ 0.05 (None pass FDR Adj. p ≤ 0.05)', facecolor='none', edgecolor='none')
]
plt.legend(handles=legend_items, title='Compartment', loc='lower right')

plt.savefig('hsp70_family_analysis.png', dpi=300, bbox_inches='tight')
print("SUCCESS: Master chart saved as 'hsp70_family_analysis.png' inside your folder!")


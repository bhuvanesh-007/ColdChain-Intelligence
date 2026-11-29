import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ========================================================
# CONFIGURATION
# ========================================================
COLD_STORAGE_PATH = r'e:\coldchain intelligence\ICAP_Cold_Storage_Telangana_Clean.csv'
ICRISAT_PATH      = r'e:\coldchain intelligence\ICRISAT-District Level Data.csv'
MARKET_PATH       = r'e:\coldchain intelligence\Market_Wise_Price_Arrival_25-11-2026_11-07-04_AM.xlsx'

# ========================================================
# 1. LOAD DATASETS
# ========================================================
cs      = pd.read_csv(COLD_STORAGE_PATH)
icrisat = pd.read_csv(ICRISAT_PATH)
market  = pd.read_excel(MARKET_PATH, header=2)

print("=== Dataset Shapes ===")
print(f"Cold Storage:  {cs.shape}")
print(f"ICRISAT:       {icrisat.shape}")
print(f"Market Prices: {market.shape}")

# ========================================================
# 2. FILTER TELANGANA FROM ICRISAT
# ========================================================
telangana = icrisat[icrisat['State Name'] == 'Telangana'].copy()
print(f"\nTelangana records: {len(telangana)}")
print(f"Year range: {telangana['Year'].min()} - {telangana['Year'].max()}")
print(f"Districts: {sorted(telangana['Dist Name'].unique())}")

# ========================================================
# 3. CROP PRODUCTION COLUMNS (avoid double-counting)
# ========================================================
# Use primary crop columns only (exclude aggregate Oilseeds to avoid double-count)
primary_prod_cols = [
    'RICE PRODUCTION (1000 tons)',
    'WHEAT PRODUCTION (1000 tons)',
    'SORGHUM PRODUCTION (1000 tons)',
    'PEARL MILLET PRODUCTION (1000 tons)',
    'MAIZE PRODUCTION (1000 tons)',
    'FINGER MILLET PRODUCTION (1000 tons)',
    'BARLEY PRODUCTION (1000 tons)',
    'CHICKPEA PRODUCTION (1000 tons)',
    'PIGEONPEA PRODUCTION (1000 tons)',
    'MINOR PULSES PRODUCTION (1000 tons)',
    'GROUNDNUT PRODUCTION (1000 tons)',
    'SESAMUM PRODUCTION (1000 tons)',
    'RAPESEED AND MUSTARD PRODUCTION (1000 tons)',
    'SAFFLOWER PRODUCTION (1000 tons)',
    'CASTOR PRODUCTION (1000 tons)',
    'LINSEED PRODUCTION (1000 tons)',
    'SUNFLOWER PRODUCTION (1000 tons)',
    'SOYABEAN PRODUCTION (1000 tons)',
    'SUGARCANE PRODUCTION (1000 tons)',
    'COTTON PRODUCTION (1000 tons)',
]

# ========================================================
# 4. MOST RECENT YEAR ANALYSIS (2017)
# ========================================================
tel_2017 = telangana[telangana['Year'] == 2017].copy()
tel_2017[primary_prod_cols] = tel_2017[primary_prod_cols].fillna(0)
tel_2017['Total_Production_K_tons'] = tel_2017[primary_prod_cols].sum(axis=1)
tel_2017['Total_Production_MT']     = tel_2017['Total_Production_K_tons'] * 1000

# District-wise summary
dist_prod = tel_2017[['Dist Name', 'Total_Production_K_tons', 'Total_Production_MT']]\
            .sort_values('Total_Production_K_tons', ascending=False)\
            .reset_index(drop=True)
dist_prod.index += 1
print("\n=== District Production (2017, K tons) ===")
print(dist_prod.to_string())

# Overall stats
total_production = dist_prod['Total_Production_K_tons'].sum()
avg_production   = dist_prod['Total_Production_K_tons'].mean()
max_district     = dist_prod.loc[dist_prod['Total_Production_K_tons'].idxmax(), 'Dist Name']
min_district     = dist_prod.loc[dist_prod['Total_Production_K_tons'].idxmin(), 'Dist Name']
print(f"\nTotal Production: {total_production:,.1f} K tons")
print(f"Average per district: {avg_production:,.1f} K tons")
print(f"Highest: {max_district}")
print(f"Lowest: {min_district}")

# Crop-wise totals
crop_totals = {}
crop_names  = {c: c.replace(' PRODUCTION (1000 tons)', '') for c in primary_prod_cols}
for col in primary_prod_cols:
    total = tel_2017[col].sum()
    if total > 0:
        crop_totals[crop_names[col]] = round(total, 2)
crop_df = pd.DataFrame(list(crop_totals.items()), columns=['Crop', 'Production_K_tons'])\
           .sort_values('Production_K_tons', ascending=False)
print("\n=== Crop-wise Totals (Telangana, 2017) ===")
print(crop_df.to_string(index=False))

# ========================================================
# 5. COLD STORAGE ANALYSIS
# ========================================================
print("\n=== Cold Storage Analysis ===")
print(f"Total facilities:  {len(cs)}")
print(f"Total capacity:    {cs['Capacity_MT'].sum():,.2f} MT")
print(f"Total chambers:    {cs['Chambers'].sum()}")
print(f"Total cost:        ₹{cs['Project_Cost_Lakhs'].sum():,.2f} Lakhs")
print(f"Total subsidy:     ₹{cs['Subsidy_Sanctioned_Lakhs'].sum():,.2f} Lakhs")

dist_cs = cs.groupby('District').agg(
    Facilities=('Project_Code','count'),
    Total_Chambers=('Chambers','sum'),
    Total_Capacity_MT=('Capacity_MT','sum'),
    Total_Cost=('Project_Cost_Lakhs','sum'),
    Total_Subsidy=('Subsidy_Sanctioned_Lakhs','sum')
).reset_index().sort_values('Total_Capacity_MT', ascending=False)
print("\n=== District-wise Cold Storage ===")
print(dist_cs.to_string(index=False))

# ========================================================
# 6. PRODUCTION vs STORAGE COMPARISON (JOIN)
# ========================================================
dist_prod_norm       = dist_prod.copy()
dist_prod_norm['key'] = dist_prod_norm['Dist Name'].str.strip().str.lower()

dist_cs_norm       = dist_cs.copy()
dist_cs_norm['key'] = dist_cs_norm['District'].str.strip().str.lower()

merged = dist_prod_norm.merge(
    dist_cs_norm[['key','District','Facilities','Total_Capacity_MT']],
    on='key', how='left'
)
merged['Total_Capacity_MT'] = merged['Total_Capacity_MT'].fillna(0)
merged['Facilities']        = merged['Facilities'].fillna(0)
merged['Storage_Gap_MT']    = merged['Total_Production_MT'] - merged['Total_Capacity_MT']
merged['Storage_Ratio_pct'] = (
    merged['Total_Capacity_MT'] / merged['Total_Production_MT'] * 100
).round(4)

print("\n=== Production vs Storage Comparison ===")
cols = ['Dist Name','Total_Production_K_tons','Total_Production_MT',
        'Total_Capacity_MT','Storage_Gap_MT','Storage_Ratio_pct']
print(merged[cols].to_string(index=False))

# ========================================================
# 7. MISSING DATA & VALIDATION
# ========================================================
print("\n=== Data Validation ===")
print("Cold Storage nulls:\n", cs.isnull().sum())
print("\nICRISAT Telangana 2017 nulls:", tel_2017[primary_prod_cols].isnull().sum().sum())
print("Cold Storage duplicates:", cs.duplicated().sum())

# Districts only in CS (no crop data)
cs_districts   = set(cs['District'].str.strip().str.lower())
prod_districts = set(telangana['Dist Name'].str.strip().str.lower())
print("Only in CS:", cs_districts - prod_districts)
print("Only in Crop:", prod_districts - cs_districts)
print("Common:", cs_districts & prod_districts)

# ========================================================
# 8. VISUALIZATIONS
# ========================================================
fig, axes = plt.subplots(3, 3, figsize=(18, 14))
fig.suptitle('Telangana — Crop Production & Cold Storage Analysis (2017)',
             fontsize=14, fontweight='bold', y=1.01)

# V1: Total crop production by district
ax1 = axes[0, 0]
colors1 = ['#ef4444' if d not in ['Khammam','Nizamabad'] else '#22c55e'
           for d in merged['Dist Name']]
bars1 = ax1.bar(merged['Dist Name'], merged['Total_Production_K_tons'], color=colors1)
ax1.set_title('Total Crop Production by District (2017)', fontsize=11)
ax1.set_xlabel('District')
ax1.set_ylabel('Production (K tonnes)')
ax1.tick_params(axis='x', rotation=45)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

# V2: Crop-wise production distribution
ax2 = axes[0, 1]
top_crops = crop_df.head(8)
ax2.barh(top_crops['Crop'], top_crops['Production_K_tons'], color='#3b82d4')
ax2.set_title('Top Crops by Production (Telangana, 2017)', fontsize=11)
ax2.set_xlabel('Production (K tonnes)')
ax2.invert_yaxis()

# V3: District-wise storage capacity
ax3 = axes[0, 2]
cs_data  = merged[merged['Total_Capacity_MT'] > 0]
ax3.bar(cs_data['Dist Name'], cs_data['Total_Capacity_MT'],
        color=['#22c55e', '#3b82d4', '#7c5cd8'])
ax3.set_title('Cold Storage Capacity by District', fontsize=11)
ax3.set_ylabel('Capacity (MT)')
ax3.set_xlabel('District')
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

# V4: Production vs Storage Comparison (grouped bar)
ax4 = axes[1, 0]
x  = np.arange(len(merged))
w  = 0.35
p1 = ax4.bar(x - w/2, merged['Total_Production_MT'] / 1e6, w,
             label='Production (M MT)', color='#3b82d4')
p2 = ax4.bar(x + w/2, merged['Total_Capacity_MT'] / 1e6, w,
             label='Storage Capacity (M MT)', color='#f97316')
ax4.set_xticks(x)
ax4.set_xticklabels(merged['Dist Name'], rotation=45)
ax4.set_title('Production vs Storage Capacity', fontsize=11)
ax4.set_ylabel('Million MT')
ax4.legend()

# V5: Storage adequacy ratio
ax5 = axes[1, 1]
merged_sorted = merged.sort_values('Storage_Ratio_pct')
bar_colors = ['#ef4444' if r < 1 else '#22c55e'
              for r in merged_sorted['Storage_Ratio_pct']]
ax5.barh(merged_sorted['Dist Name'], merged_sorted['Storage_Ratio_pct'],
         color=bar_colors)
ax5.axvline(x=5, color='orange', linestyle='--', label='5% threshold')
ax5.axvline(x=20, color='green', linestyle='--', label='20% threshold')
ax5.set_title('Storage Adequacy Ratio (%)', fontsize=11)
ax5.set_xlabel('% of Production Covered by Cold Storage')
ax5.legend()

# V6: Storage gap bar chart
ax6 = axes[1, 2]
ax6.bar(merged['Dist Name'], merged['Storage_Gap_MT'] / 1e6, color='#ef4444')
ax6.set_title('Storage Gap by District (M MT)', fontsize=11)
ax6.set_xlabel('District')
ax6.set_ylabel('Gap (Million MT)')
ax6.tick_params(axis='x', rotation=45)

# V7: Priority heatmap
priority_data = {
    'Warangal': [4, 1, 3, 4],  # Production, Storage, Cotton/Maize, Gap
    'Karimnagar': [4, 1, 2, 4],
    'Nalgonda': [4, 1, 3, 4],
    'Nizamabad': [3, 2, 2, 3],
    'Medak': [3, 1, 3, 3],
    'Khammam': [2, 3, 2, 2],
    'Mahabubnagar': [2, 1, 4, 3],
    'Adilabad': [1, 1, 4, 3],
    'Hyderabad': [1, 2, 1, 1],
}
hm_df = pd.DataFrame(priority_data,
         index=['Production Level','Storage Level','Crop Value','Urgency']).T
ax7 = axes[2, 0]
sns.heatmap(hm_df, annot=True, fmt='.0f', cmap='RdYlGn_r',
            ax=ax7, linewidths=0.5, vmin=1, vmax=4)
ax7.set_title('District Priority Heatmap\n(4=High need, 1=Low)', fontsize=11)
ax7.tick_params(axis='x', rotation=45)

# V8: Production trend (Nizamabad)
ax8 = axes[2, 1]
niz = telangana[telangana['Dist Name'] == 'Nizamabad'][
    ['Year', 'RICE PRODUCTION (1000 tons)',
     'MAIZE PRODUCTION (1000 tons)',
     'SUGARCANE PRODUCTION (1000 tons)']
].sort_values('Year').tail(10)
ax8.plot(niz['Year'], niz['RICE PRODUCTION (1000 tons)'],
         'b-o', label='Rice', markersize=4)
ax8.plot(niz['Year'], niz['MAIZE PRODUCTION (1000 tons)'],
         'g-s', label='Maize', markersize=4)
ax8.plot(niz['Year'], niz['SUGARCANE PRODUCTION (1000 tons)'],
         'r-^', label='Sugarcane', markersize=4)
ax8.axhline(y=7362/1000, color='gray', linestyle='--', label='Cold Storage Capacity (K t)')
ax8.set_title('Production Trend — Nizamabad (K tons)', fontsize=11)
ax8.set_xlabel('Year')
ax8.set_ylabel('K tonnes')
ax8.legend(fontsize=8)

# V9: Market prices vs MSP
ax9 = axes[2, 2]
mkt_clean = market.dropna(subset=['MSP (Rs./Quintal) 2026-27',
                                   'Price on 23 Nov, 2026']).copy()
mkt_clean = mkt_clean[mkt_clean['MSP (Rs./Quintal) 2026-27'] != '-']
mkt_clean['MSP'] = pd.to_numeric(
    mkt_clean['MSP (Rs./Quintal) 2026-27'], errors='coerce')
mkt_clean['Price'] = pd.to_numeric(
    mkt_clean['Price on 23 Nov, 2026'], errors='coerce')
mkt_plot = mkt_clean.dropna(subset=['MSP','Price'])
x_mkt = np.arange(len(mkt_plot))
w_mkt = 0.35
ax9.bar(x_mkt - w_mkt/2, mkt_plot['MSP'], w_mkt, label='MSP', color='#3b82d4')
ax9.bar(x_mkt + w_mkt/2, mkt_plot['Price'], w_mkt, label='Market Price', color='#f97316')
ax9.set_xticks(x_mkt)
ax9.set_xticklabels(mkt_plot['Commodity'], rotation=60, ha='right', fontsize=8)
ax9.set_title('MSP vs Market Price (₹/Qtl)', fontsize=11)
ax9.set_ylabel('₹ per Quintal')
ax9.legend()

plt.tight_layout()
plt.savefig('telangana_crop_storage_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nAll charts saved to 'telangana_crop_storage_analysis.png'")

import pandas as pd
import numpy as np
from matplotlib.colors import LinearSegmentedColormap  # FIX 1: was 'LinearSegmentColormap' (wrong name)
import matplotlib.pyplot as plt

df = pd.read_csv('10_pitchprice_features.csv')

print("Shape", df.shape)
print("\nColumns:\n", df.columns.tolist())

print("\nDemand Score stats:")
print(df["demand_score"].describe())

print("\nprice band counts: ")
print(df["price_band"].value_counts())

print("\n Venue Tier counts: ")
print(df['venue_tier'].value_counts())

print('\nWeekend or Weekdays counts: ')
print(df['is_weekend'].value_counts())

print("\n Season Range counts: ")
print(df['season'].sort_values().unique())

key_cols = ['demand_score', 'rivalry_score', 'match_importance',
            'star_power_index', 'venue_tier', 'entertainment_score',
            'price_band', 'is_weekend', 'season']

print(" Null counts in key columns: ")
print(df[key_cols].isnull().sum())

BG     = '#0D0F14'
CARD   = '#161B25'
BAND_C = {'General':'#4A5568', 'Bronze':'#C05621',
          'Silver':'#718096', 'Gold':'#D69E2E', 'Platinum':'#9B59F5'}

order = ['General', 'Bronze', 'Silver', 'Gold', 'Platinum']
vals = [df['price_band'].value_counts().get(b , 0) for b in order]

# FIX 2: 'colors' was undefined — build it from BAND_C
colors = [BAND_C[b] for b in order]

fig , ax = plt.subplots(figsize=(7,7), facecolor=BG)
ax.set_facecolor(BG)

wedges, texts, autotexts = ax.pie(vals, labels=order,
    colors=colors,
    autopct = '%1.1f%%',
    startangle=90,
    wedgeprops={'width': 0.55 , 'edgecolor':BG, 'linewidth':2},  # FIX 3: missing comma after wedgeprops
    textprops={'color':'white' , 'fontsize':11},
    pctdistance=0.78
)

for at in autotexts:
    at.set_color('#0D0F14')
    at.set_fontweight('bold')
    at.set_fontsize(9)

ax.set_title('Price band distribution' , color='white',
             fontsize=14 , fontweight='bold' , pad=20)

ax.set_aspect('equal')
plt.tight_layout()
plt.savefig('plot1_price_band.png' , dpi=150, bbox_inches='tight', facecolor=BG)
plt.show()
print("Saved: plot1_price_band.png")

# Plot 2 Demand Score Distribution

GRAD = LinearSegmentedColormap.from_list('ipl' , ['#3ECFCF', '#F5A623', '#E8415A'])

fig , ax = plt.subplots(figsize=(9,5) , facecolor=BG)
ax.set_facecolor(CARD)

n , bins , patches = ax.hist(df['demand_score'] , bins=30
                             , edgecolor=BG, linewidth=0.5)

norm_centers = (0.5*(bins[:-1]+bins[1:]) - bins[0]) / (bins[-1] - bins[0])
for patch, nv in zip(patches, norm_centers):
    patch.set_facecolor(GRAD(nv))

mean_ds = df['demand_score'].mean()
ax.axvline(mean_ds, color='#F5A623', lw=2, ls='--', alpha=0.9)  # FIX 4: was 'color= color=...' (duplicate keyword)
ax.text(mean_ds + 1, n.max() * 0.88,
        f'Mean: {mean_ds:.1f}' ,  color='#F5A623', fontsize=9)  # FIX 5: was f'Mean" ...' (mismatched quote)

ax.set_xlabel('Demand Score (0-100)', color='#6B7280')
ax.set_ylabel('Number of Matches', color='#6B7280')
ax.set_title('Demand Score Distribution' , color='white' , fontsize=13 , fontweight='bold',
             loc='left')

ax.tick_params(colors='#6B7280')

for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot2_demand_distribution.png' , dpi=150,
            bbox_inches='tight' , facecolor=BG)  # FIX 6: was 'bbos_inches' (typo)

plt.show()
print("Saved: plot2_demand_distribution.png")

fig, ax = plt.subplots(figsize=(8,5), facecolor=BG)
ax.set_facecolor(CARD)

tier_order = ['Tier-3' , 'Tier-2', 'Tier-1', 'Tier-1 Mega' ]
tier_vals = [df[df['venue_tier'] == t]['demand_score'].mean()
             for t in tier_order]

tier_clrs = ['#4A5568', '#3ECFCF', '#F5A623', '#E8415A']

bars = ax.barh(tier_order , tier_vals, color=tier_clrs,
               edgecolor=BG, height=0.5)

for bar in bars:
    ax.text(bar.get_width() + 0.4,
            bar.get_y() + bar.get_height()/2,
            f'{bar.get_width():.1f}',
            va='center', color='white', fontsize=10, fontweight='bold')
    
ax.set_xlim(0, 80)
ax.set_xlabel('Avg demand score', color='#6B7280')
ax.set_title('Average Demand Score by Venue Tier' , color='white' , fontsize=13 , fontweight='bold',
             loc='left')
ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot3_venue_tier_demand.png' , dpi=150, bbox_inches='tight', facecolor=BG)

plt.show()
print("Saved: plot3_venue_tier_demand.png")

# Demand by season

season_avg = (df.groupby('season')['demand_score']
              .mean().reset_index()
              .sort_values('season'))

fig, ax = plt.subplots(figsize = (14 , 5) , facecolor=BG)
ax.set_facecolor(CARD)

ax.plot(season_avg['season'].astype(str),
        season_avg['demand_score'],
        color='#3ECFCF' , lw=2.5 , marker='o', markersize=7,  # FIX 7: was 'market='o'' (typo)
        markerfacecolor='#F5A623', markeredgecolor=BG,
        markeredgewidth=1.5)

ax.fill_between(season_avg['season'].astype(str),
                season_avg['demand_score'],
                alpha=0.12, color='#3ECFCF')

#  Annotating only high/lows seasons
for _, row in season_avg.iterrows():
    if row['demand_score'] > 58 or row['demand_score'] < 51.5:
        ax.annotate(f"{row['demand_score']:.1f}", 
                    xy=(str(int(row['season'])), row['demand_score']),
                    xytext=(0, 10), textcoords='offset points',
                    ha='center' , color='#F5A623', fontsize=9, fontweight='bold')
        
ax.set_ylim(40 , 75)
ax.set_xlabel('Season' , color = '#6B7280')
ax.set_ylabel('Avg Demand Score' , color = '#6B7280')
ax.set_title('Average demand score by season' , color='white', 
             fontsize=13 , fontweight='bold', loc='left')

ax.tick_params(colors='#6B7280')
plt.xticks(rotation=45 ,  ha='right', fontsize=8)
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot4_demand_by_season.png' , dpi=150, bbox_inches='tight', facecolor=BG )
plt.show()
print("Saved: plot4_demand_by_season.png")

# Weekend and weekdays

wk_data = df.groupby('is_weekend')['demand_score'].mean()
labels = ['weekday', 'weekend']
vals    = [wk_data.get(False, 0), wk_data.get(True, 0)]
colors  = ['#3ECFCF', '#F5A623']

fig ,ax = plt.subplots(figsize=(6,5) , facecolor=BG)
ax.set_facecolor(CARD)

bars = ax.bar(labels , vals , color=colors, width=0.4, edgecolor=BG)  # FIX 8: was 'laels' (typo)

for bar, val in zip(bars, vals):
    ax.text(bar.get_x() + bar.get_width() / 2 , 
            bar.get_height() + 0.3, 
            f'{val:.1f}' , ha='center' , va = 'bottom',
            color='white', fontsize=14, fontweight='bold')
    
delta = vals[1] - vals[0]
ax.text(0.5, 0.88, f'+{delta:.1f} weekend premium', 
        ha='center', transform=ax.transAxes, 
        color ='#E8415A', fontsize=10, fontstyle='italic')

ax.set_ylim(0 , 75)
ax.set_ylabel('Avg demand score', color='#6B7280')
ax.set_title('Weekend vs Weekday Demand' , color='white' , fontsize=13 , fontweight='bold', loc='left')

ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot5_weekend_weekday_demand.png', dpi=150, bbox_inches='tight', facecolor=BG)  # FIX 9: savefig was missing entirely
plt.show()
print("Saved: plot5_weekend_weekday_demand.png")

# Top rivalries by Avg Demand

riv = df.groupby(['team1' , 'team2']).agg(
    rivalry_score =('rivalry_score', 'first'),  # FIX 10: was 'rivalayry_score' (typo)
    avg_demand = ('demand_score' , 'mean'),
    matches=('match_id' , 'count')
).reset_index()

riv = riv[riv['matches'] >= 5].sort_values('avg_demand').tail(12)
short = (riv['team1'].str.split().str[-1] + ' vs ' +
         riv['team2'].str.split().str[-1]).tolist()

fig, ax = plt.subplots(figsize=(12,6) , facecolor=BG)
ax.set_facecolor(CARD)

clrs = [GRAD(v / 100) for v in riv['avg_demand']]
bars = ax.barh(range(len(riv)) ,  riv['avg_demand'], 
               color=clrs, edgecolor=BG,  height=0.65)

ax.set_yticks(range(len(riv)))
ax.set_yticklabels(short, fontsize=10, color='white')

for bar, rs in zip(bars, riv['rivalry_score']):  # FIX 13: was 'rialry_score' (typo)
    ax.text(bar.get_width() + 0.3, 
            bar.get_y() + bar.get_height() / 2,  # FIX 11: was 'bar.get_width()/2' (wrong axis reference)
            f'{bar.get_width():.1f}  (RS: {rs:.2f})',
            va='center', color='#F5A623',
            fontsize=8.5, fontweight='bold')
    
ax.set_xlim(0 , 90)
ax.set_xlabel('Avg demand score' , color='#6B7280')  # FIX 12: was 'colors=' (extra 's')
ax.set_title('Top Rivalries by Average Demand Score' , color='white' , fontsize=13 , fontweight='bold', loc='left'  )
ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot6_top_rivalries.png', dpi=150,
            bbox_inches = 'tight', facecolor=BG)

plt.show()
print("Saved: plot6_top_rivalries.png")


fig, ax = plt.subplots(figsize=(8, 5), facecolor=BG)
ax.set_facecolor(CARD)

ax.scatter(df['star_power_index'], df['demand_score'],
           c=df['demand_score'], cmap='plasma',
           alpha=0.4, s=20, edgecolors='none')

# Trend line
x = df['star_power_index'].fillna(0)
y = df['demand_score'].fillna(0)
z = np.polyfit(x, y, 1)
xs = np.linspace(x.min(), x.max(), 100)
ax.plot(xs, np.poly1d(z)(xs), color='#E8415A', lw=2, ls='--')

r = np.corrcoef(x, y)[0, 1]
ax.text(0.05, 0.92, f'Pearson r = {r:.3f}',
        transform=ax.transAxes, color='#F5A623',
        fontsize=11, fontweight='bold')

ax.set_xlabel('Star Power Index', color='#6B7280')
ax.set_ylabel('Demand Score', color='#6B7280')
ax.set_title('⭐ Star Power Index vs Demand Score', color='white',
             fontsize=13, fontweight='bold', loc='left')
ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot7_star_power.png', dpi=150,
            bbox_inches='tight', facecolor=BG)
plt.show()
print("Saved: plot7_star_power.png")

imp_map  = {0.35: 'Early', 0.50: 'Mid', 0.65: 'Late',
            0.85: 'Pre-PO', 1.00: 'Finals'}
imp_grps = [df[df['match_importance'] == v]['demand_score'].dropna()
            for v in sorted(imp_map.keys())]

fig, ax = plt.subplots(figsize=(9, 5), facecolor=BG)
ax.set_facecolor(CARD)

bp = ax.boxplot(imp_grps, patch_artist=True,
                medianprops={'color': BG, 'linewidth': 2.5},
                flierprops={'marker': 'o', 'markersize': 3,
                            'markerfacecolor': '#6B7280', 'alpha': 0.5},
                boxprops={'linewidth': 0},
                whiskerprops={'color': '#6B7280', 'linewidth': 1},
                capprops={'color': '#6B7280', 'linewidth': 1.5})

bx_clrs = ['#4A5568', '#3ECFCF', '#F5A623', '#E8415A', '#9B59F5']
for patch, c in zip(bp['boxes'], bx_clrs):
    patch.set_facecolor(c)
    patch.set_alpha(0.85)

ax.set_xticklabels(list(imp_map.values()), fontsize=10, color='white')
ax.set_ylabel('Demand Score', color='#6B7280')
ax.set_title('🏆 Match Importance vs Demand Score', color='white',
             fontsize=13, fontweight='bold', loc='left')
ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot8_match_importance.png', dpi=150,
            bbox_inches='tight', facecolor=BG)
plt.show()
print("Saved: plot8_match_importance.png")


# Demand by month

m_avg = df.groupby('month')['demand_score'].mean().reset_index()
m_names = {3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
           9: 'Sep', 10: 'Oct', 11: 'Nov'}
m_avg['name'] = m_avg['month'].map(m_names)
m_avg = m_avg.dropna(subset=['name'])

clrs = ['#E8415A' if v >= 60 else '#F5A623' if v >= 55
        else '#3ECFCF' for v in m_avg['demand_score']]

fig, ax = plt.subplots(figsize=(8, 5), facecolor=BG)
ax.set_facecolor(CARD)

bars = ax.bar(m_avg['name'], m_avg['demand_score'],
              color=clrs, edgecolor=BG, width=0.5)

for bar, val in zip(bars, m_avg['demand_score']):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            f'{val:.1f}', ha='center', va='bottom',
            color='white', fontsize=10)

ax.set_ylim(0, 70)
ax.set_ylabel('Avg Demand Score', color='#6B7280')
ax.set_title('🗓️ Avg Demand Score by Month', color='white',
             fontsize=13, fontweight='bold', loc='left')
ax.tick_params(colors='#6B7280')
for sp in ax.spines.values():
    sp.set_color('#2D3748')

plt.tight_layout()
plt.savefig('plot9_demand_by_month.png', dpi=150,
            bbox_inches='tight', facecolor=BG)
plt.show()
print("Saved: plot9_demand_by_month.png")

# Price band + venue tier heatmap
heat = pd.crosstab(df['venue_tier'], df['price_band'])
heat = heat.reindex(columns=['General','Bronze','Silver','Gold','Platinum'],
                    fill_value=0)
heat = heat.reindex(index=['Tier-3','Tier-2','Tier-1','Tier-1 Mega'],
                    fill_value=0)

cmap_h = LinearSegmentedColormap.from_list(
    'heat', ['#161B25', '#F5A623', '#E8415A'])

fig, ax = plt.subplots(figsize=(8, 5), facecolor=BG)
ax.set_facecolor(CARD)

ax.imshow(heat.values, cmap=cmap_h, aspect='auto')
ax.set_xticks(range(5))
ax.set_xticklabels(heat.columns, fontsize=10, color='white')
ax.set_yticks(range(4))
ax.set_yticklabels(heat.index, fontsize=10, color='white')

for i in range(4):
    for j in range(5):
        v = heat.values[i, j]
        ax.text(j, i, str(v), ha='center', va='center',
                color='white' if v > 25 else '#6B7280',
                fontsize=11, fontweight='bold')

ax.set_title('🔥 Price Band × Venue Tier Heatmap', color='white',
             fontsize=13, fontweight='bold', loc='left')

plt.tight_layout()
plt.savefig('plot10_heatmap.png', dpi=150,
            bbox_inches='tight', facecolor=BG)
plt.show()
print("Saved: plot10_heatmap.png")


print("=" * 55)
print(" PITCHPRICE - EDA KEY INSIGHT  SUMMARY")
print("=" * 55)

print(f"\n Total matches analyzed: {len(df):,}")
print(f" Season Range : {df['season'].min()} -> {df['season'].max()}")
print(f" Avg Damand Score : {df['demand_score'].mean():.1f} / 100")
print(f" Std dev of demand : {df['demand_score'].std():.1f}")

print(f"\n  Price Band Distribution: ")
for band , cnt in df['price_band'].value_counts().items():
    pct = cnt / len(df) * 100
    print(f"  {band:<10} -> {cnt:>4} matches ({pct:.1f}%)")


print("\n Highest Demand Season  :",
      df.groupby('season')['demand_score'].mean().idxmax())
print(" Lowest Demand Season   :",
      df.groupby('season')['demand_score'].mean().idxmin())

print("\n  Highest Demand Venue  :",
      df.groupby('venue_clean')['demand_score'].mean().idxmax())

print("\n  Most Played Rivalry   :",
      df.groupby(['team1','team2'])['match_id'].count().idxmax())

print("\n Weekend Demand Lift    : +",
      round(df[df['is_weekend']==True]['demand_score'].mean() -
            df[df['is_weekend']==False]['demand_score'].mean(), 1))

top1 = df.nlargest(1, 'demand_score').iloc[0]
print(f"\n Highest Demand Match   : {top1['team1']} vs {top1['team2']}")
print(f"   Season {top1['season']}  |  Score: {top1['demand_score']}  |  Band: {top1['price_band']}")
print(f"   Suggested Price: ₹{top1['price_min_inr']:,} – ₹{top1['price_max_inr']:,}")
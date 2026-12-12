"""Prepare official climate and recreation factors; preserve all raw sources."""
from pathlib import Path
import pandas as pd,numpy as np,json,zipfile,csv
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--project-root',required=True);args=parser.parse_args()
R=Path(args.project_root).resolve();spine=pd.read_csv(R/'capstone/data/counties.csv',dtype={'GEOID':str});basecols=[c for c in spine if not c.startswith('temp_') and c not in ['recreation_establishments','recreation_per_10k']];s=spine[basecols].copy()
# NOAA state table from county-readme.txt; state numbers are not Census FIPS.
postal='AL AZ AR CA CO CT DE FL GA ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY HI AK'.split()
pop=pd.read_csv(R/'data_clean/county_table.csv',dtype={'GEOID':str,'STATE':str});fips=dict(zip(pop.USPS,pop.STATE));state_map={f'{i:02}':fips[v] for i,v in enumerate(postal,1)}
cw=pd.read_csv(R/'data_raw/noaa_county_crosswalk_2026-12-11.txt',sep=r'\s+',skiprows=2,dtype=str)
county_overrides=dict(zip(cw.NCDC_FIPS_ID,cw.POSTAL_FIPS_ID))
rows=[];raw_count=0
for line in (R/'data_raw/noaa_county_temperature_2026-12-11.txt').open():
 raw_count+=1;year=int(line[7:11])
 if 2015<=year<=2024:
  assert line[5:7]=='02'
  rows.append([county_overrides.get(line[:5],state_map[line[:2]]+line[2:5]),year,*map(float,line[11:].split())])
months=[f'temp_{m:02}' for m in range(1,13)];t=pd.DataFrame(rows,columns=['GEOID','year']+months)
t[months]=t[months].mask(t[months].le(-90));climate=t.groupby('GEOID',as_index=False)[months].mean();counts=t.groupby('GEOID')[months].count();climate=climate.set_index('GEOID');climate[months]=climate[months].where(counts.eq(10));climate=climate.reset_index()
with zipfile.ZipFile(R/'data_raw/cbp23co_2026-12-11.zip') as z:cbp=pd.read_csv(z.open('cbp23co.txt'),dtype=str)
rec=cbp.loc[cbp.naics.eq('71----'),['fipstate','fipscty','est']].copy();rec['GEOID']=rec.fipstate.str.zfill(2)+rec.fipscty.str.zfill(3);rec['recreation_establishments']=pd.to_numeric(rec.est,errors='raise').astype('Int64')
assert climate.GEOID.is_unique and rec.GEOID.is_unique and s.GEOID.is_unique
reports=[]
for name,d,cols in [('climate',climate,months),('recreation',rec,['recreation_establishments'])]:
 lu=s.loc[~s.GEOID.isin(d.GEOID),['GEOID','USPS','NAME']];ru=d.loc[~d.GEOID.isin(s.GEOID)]
 reports.append(dict(source=name,spine_in=len(s),source_in=len(d),matched=int(s.GEOID.isin(d.GEOID).sum()),unmatched_spine=len(lu),unmatched_source=len(ru),spine_examples=lu.head(3).to_dict('records'),source_examples=ru.GEOID.head(3).tolist()))
 lu.to_csv(R/f'output/village_{name}_unmatched_spine.csv',index=False);ru.to_csv(R/f'output/village_{name}_unmatched_source.csv',index=False)
 s=s.merge(d[['GEOID']+cols],on='GEOID',how='left',validate='one_to_one');assert len(s)==3222
s['recreation_per_10k']=10000*s.recreation_establishments/pd.to_numeric(s.POPESTIMATE2024).where(pd.to_numeric(s.POPESTIMATE2024).gt(0))
s.to_csv(R/'capstone/data/counties.csv',index=False);s.to_csv(R/'data_clean/county_table_village_factors.csv',index=False)
meta=json.loads((R/'capstone/data/metadata.json').read_text());meta['joins']=[j for j in meta['joins'] if j['source'] not in ['climate','recreation']]+reports
required=['rent_2026_09','employment_growth_pct','education_pct','recreation_per_10k']+months
meta.update(eligible_counties=int(s[required].notna().all(axis=1).sum()),excluded_counties=int(s[required].isna().any(axis=1).sum()))
meta['coverage'].update(climate_months=int(s[months].notna().all(axis=1).sum()),recreation_per_10k=int(s.recreation_per_10k.notna().sum()))
meta['climate_period']='2015Ã¢â‚¬â€œ2024 monthly means, requiring all ten years per month';meta['recreation_period']='2023 employer establishments / 2024 population';meta['benton_village']=json.loads(s.loc[s.GEOID.eq('05007')].to_json(orient='records'))
(R/'capstone/data/metadata.json').write_text(json.dumps(meta,indent=2),encoding='utf-8')
records=json.loads((R/'work/village_pulls.json').read_text());sizes=[raw_count,3107,len((R/'data_raw/noaa_county_readme_2026-12-11.txt').read_bytes().splitlines()),len(cbp)]
manifest=R/'data_raw/manifest.csv'
with manifest.open(newline='',encoding='utf-8-sig') as f:existing=list(csv.DictReader(f));fields=list(existing[0])
with manifest.open('a',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=fields)
 for r,n in zip(records,sizes):
  r['row_count']=n
  if not any(x['file_name']==r['file_name'] for x in existing):w.writerow(r)
# Required source schema and inspection reports, with no printed source rows.
def table(h,rs):return '\n'.join(['| '+' | '.join(h)+' |','| '+' | '.join(['---']*len(h))+' |']+['| '+' | '.join(str(x).replace('|','\\|') for x in r)+' |' for r in rs])
cw=pd.read_csv(R/'data_raw/noaa_county_crosswalk_2026-12-11.txt',sep=r'\s+',skiprows=2,dtype=str)
reports_text=[]
for name,d,keys in [('NOAA selected decade',t,['GEOID','year']),('CBP county file',cbp,['fipstate','fipscty','naics']),('NOAA crosswalk',cw,list(cw.columns[:1]))]:
 numeric={};schema=[]
 for col in d:
  a=d[col].dropna();v=pd.to_numeric(a,errors='coerce');code=col in ['GEOID','fipstate','fipscty','naics'] or 'ID' in col
  isnum=not code and v.notna().all() and len(v)>0
  typ='whole number' if isnum and (v%1==0).all() else 'decimal' if isnum else 'text'
  schema.append((col,typ,a.iloc[0] if len(a) else 'missing'))
  if isnum:numeric[col]=pd.to_numeric(d[col])
 txt=[f'# {name}',f'1. Rows and columns: {len(d):,} Ãƒâ€” {len(d.columns)}. NOAA full raw file has {raw_count:,} county-year rows; this inspection uses the fixed decade selected for the app.' if name.startswith('NOAA selected') else f'1. Rows and columns: {len(d):,} Ãƒâ€” {len(d.columns)}.','2. Unit: county-year for temperatures; county-industry for CBP; county correspondence for crosswalk.',f'3. Key: {keys}; duplicate occurrences: {int(d.duplicated(keys).sum())}. Geographic identifiers read as text, preserving zeros.','4. Columns',table(['Column','Type','Example'],schema),'Date-like row columns: year is a whole-number year, not a date.','5. Period: temperatures 2015Ã¢â‚¬â€œ2024, no skipped years per county; CBP 2023; crosswalk has no temporal series.','6. Missing',table(['Column','Count','Share'],[(c,int(d[c].isna().sum()),f'{d[c].isna().mean():.4%}') for c in d]),f'7. Exact duplicates: {int(d.duplicated().sum())}; duplicate key occurrences: {int(d.duplicated(keys).sum())}.','8. Numeric summaries',table(['Column','Minimum','Median','Mean','Maximum'],[(c,*[round(float(v),5) for v in [a.min(),a.median(),a.mean(),a.max()]]) for c,a in numeric.items()]),'9. Text value frequencies (fewer than 60 distinct values)']
 for c in d:
  if c not in numeric and d[c].nunique()<60:txt+=[c,table(['Value','Count'],list(d[c].value_counts(dropna=False).items()))]
 txt+=['10. Shape: wide monthly temperatures; long county-industry CBP; county-to-county-code mapping crosswalk.'];reports_text.append('\n\n'.join(txt))
(R/'output/inspection_village_sources.md').write_text('\n\n'.join(reports_text),encoding='utf-8')
memo=f'''# Climate and recreation factor memo

## Source and pull date

NOAA county temperatures (December 7, 2026 vintage) and Census County Business Patterns 2023 county file, downloaded December 11, 2026. URLs, sizes, hashes and pull times are in the raw manifest. Source metadata/readme is also preserved. The README row count counts text lines; the crosswalk count excludes its prose and header.

## Rows and unit of observation

NOAA full raw county-year rows: {raw_count:,}. Selected decade: {len(t):,}, aggregated to {len(climate):,} counties. CBP county-industry rows: {len(cbp):,}; sector 71 records selected: {len(rec):,}.

## Period

Climate: arithmetic monthly averages over 2015Ã¢â‚¬â€œ2024, requiring ten observations for every calendar month. Recreation: 2023 establishments divided by 2024 resident population, times 10,000.

## Missing and duplicates

Prepared county keys are unique. NOAA missing sentinels <= -90 become missing only in parsed measures. Missing CBP sector records remain missing, not assumed zero. Complete five-factor counties: {meta['eligible_counties']:,}.

## Cleaning

Use NOAA's official county crosswalk wherever supplied, including the special D.C. code 18511 -> 11001; otherwise translate its two-digit state index using the documented state table and concatenate the original county suffix. Retain all original raw fields. Aggregate repeated county-year climate records to monthly averages. Filter CBP to sector 71---- (arts, entertainment and recreation) only, excluding other industry levels before joining; select published establishment counts. No raw files changed.

## Combining

County-data spine: 3,222 rows. Both prepared GEOID keys are unique text, preserving zeros. Left one-to-one joins expected and produced 3,222 rows each. {json.dumps(reports)}. Population total remains {int(pd.to_numeric(s.POPESTIMATE2024).sum()):,}. Source and spine unmatched lists saved in output/village_* files.

## Caveats

Monthly averages do not measure snowfall, winter storm risk, daily extremes, humidity or the number of comfortable days. Climate fit counts months inside the visitor's chosen inclusive mean-temperature range. Recreation includes employer establishments in the broad sector, not every park, free public facility, restaurant or attraction; it does not measure quality. Geographic changes can leave records unmatched. The population denominator is one year later than the establishment count. The app retains the full spine but ranks complete five-factor counties.
'''
(R/'output/memo_village_factors.md').write_text(memo,encoding='utf-8');(R/'capstone/VILLAGE_DATA_NOTES.md').write_text(memo,encoding='utf-8')
with (R/'output/cleaning_log.md').open('a',encoding='utf-8') as f:f.write(f'\n- Village NOAA: {raw_count} raw county-years to {len(t)} decade rows to {len(climate)} county means; documented NOAA state-to-FIPS conversion.\n- Village CBP: {len(cbp)} industry rows to {len(rec)} sector 71 county records.\n- Village left joins: {reports}; 3,222 output rows; population control {int(pd.to_numeric(s.POPESTIMATE2024).sum())}, unchanged.\n')
print(json.dumps({'joins':reports,'coverage':meta['coverage'],'eligible':meta['eligible_counties'],'benton':meta['benton_village']},indent=2))

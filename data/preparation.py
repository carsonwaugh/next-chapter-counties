"""Build capstone factors from the user's county spine and documented raw sources."""
from pathlib import Path
import pandas as pd,json,csv,zipfile,io,hashlib
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--project-root',required=True);args=parser.parse_args()
R=Path(args.project_root).resolve();out=R/'output';spine=pd.read_csv(R/'data_clean/county_table.csv',dtype={'GEOID':str,'STATE':str})
p=R/'data_raw/chr_analytic_2025_2026-12-11.csv';raw=pd.read_csv(p,dtype=str);valid=raw['5-digit FIPS Code'].str.fullmatch(r'\d{5}',na=False);e=raw[valid].copy();ec=e[e['County FIPS Code'].ne('000')].copy();ec['GEOID']=ec['5-digit FIPS Code'];ec['education_pct']=pd.to_numeric(ec['Some College raw value'],errors='raise')*100
u=pd.read_excel(R/'data_raw/Unemployment2023_2026-11-03.xlsx',header=4,dtype={'FIPS_Code':str});uc=u[~u.FIPS_Code.str.endswith('000')].copy();uc['GEOID']=uc.FIPS_Code
for c in ['Employed_2018','Employed_2023']:uc[c]=pd.to_numeric(uc[c],errors='raise')
uc['employment_growth_pct']=100*(uc.Employed_2023/uc.Employed_2018.where(uc.Employed_2018.gt(0))-1)
assert spine.GEOID.is_unique and ec.GEOID.is_unique and uc.GEOID.is_unique
base=spine.drop(columns=['education_pct','employment_growth_pct','Employed_2018','Employed_2023'],errors='ignore')
reports=[]
for name,d,cols in [('education',ec,['education_pct']),('employment',uc,['Employed_2018','Employed_2023','employment_growth_pct'])]:
 lu=base.loc[~base.GEOID.isin(d.GEOID),['GEOID','USPS','NAME']];ru=d.loc[~d.GEOID.isin(base.GEOID)].copy()
 lu.to_csv(out/f'capstone_{name}_unmatched_spine.csv',index=False);ru.to_csv(out/f'capstone_{name}_unmatched_source.csv',index=False)
 reports.append({'source':name,'spine_in':len(base),'source_in':len(d),'matched':int(base.GEOID.isin(d.GEOID).sum()),'unmatched_spine':len(lu),'unmatched_source':len(ru),'spine_examples':lu.head(3).to_dict('records'),'source_examples':ru[['GEOID']].head(3).to_dict('records')})
 base=base.merge(d[['GEOID']+cols],on='GEOID',how='left',validate='one_to_one',sort=False);assert len(base)==len(spine)
base.to_csv(R/'data_clean/county_table_capstone.csv',index=False)
# Coordinates come from the existing county gazetteer; align on the original unique spine keys.
with zipfile.ZipFile(R/'data_raw/2025_Gaz_counties_national_2026-10-22.zip') as z:g=pd.read_csv(io.BytesIO(z.read('2025_Gaz_counties_national.txt')),sep='|',dtype=str)
g.columns=g.columns.str.strip();assert g.GEOID.tolist()==spine.GEOID.tolist()
base['latitude']=pd.to_numeric(g.INTPTLAT);base['longitude']=pd.to_numeric(g.INTPTLONG)
keep=['GEOID','USPS','NAME','rent_2026_09','employment_growth_pct','education_pct','POPESTIMATE2024','Employed_2018','Employed_2023','latitude','longitude']
base[keep].to_csv(R/'capstone/data/counties.csv',index=False)
eligible=base[['rent_2026_09','employment_growth_pct','education_pct']].notna().all(axis=1)
meta={'rows':len(base),'eligible_counties':int(eligible.sum()),'excluded_counties':int((~eligible).sum()),'coverage':{c:int(base[c].notna().sum()) for c in ['rent_2026_09','employment_growth_pct','education_pct']},'joins':reports,'benton':json.loads(base.loc[base.GEOID.eq('05007'),keep].to_json(orient='records')),'education_source_url':json.loads((R/'work/chr_pull.json').read_text())['url']}
(R/'capstone/data/metadata.json').write_text(json.dumps(meta,indent=2),encoding='utf-8');(out/'capstone_data_report.json').write_text(json.dumps(meta,indent=2),encoding='utf-8')
# Record the immutable download once in the project manifest.
rec=json.loads((R/'work/chr_pull.json').read_text());rec['row_count']=len(e)
with (R/'data_raw/manifest.csv').open(newline='',encoding='utf-8-sig') as f:old=list(csv.DictReader(f));fields=list(old[0])
if not any(x['file_name']==rec['file_name'] for x in old):
 with (R/'data_raw/manifest.csv').open('a',newline='',encoding='utf-8') as f:csv.DictWriter(f,fieldnames=fields).writerow(rec)
# Full inspection on the new source, without printing source rows.
def tbl(h,rows):return '\n'.join(['| '+' | '.join(h)+' |','| '+' | '.join(['---']*len(h))+' |']+['| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in r)+' |' for r in rows])
textcols=[];numcols=[];types={}
for c in e:
 n=pd.to_numeric(e[c],errors='coerce');non=e[c].notna()
 if 'FIPS' in c or c in ['State Abbreviation','Name'] or not n[non].notna().all():types[c]='text';textcols.append(c)
 else:types[c]='whole number' if (n.dropna()%1==0).all() else 'decimal';numcols.append(c)
report=['# County Health Rankings 2025 inspection','## 1. Rows and columns',f'{len(e)} data rows, {len(e.columns)} columns. One extra variable-name label row excluded.','## 2. Unit of observation','One geographic area (county, state or national), with multiple measures.','## 3. Key',f'5-digit FIPS Code: text, unique={e["5-digit FIPS Code"].is_unique}, leading zeros preserved.','## 4. Column types and examples',tbl(['Column','Type','Example'],[(c,types[c],e[c].dropna().iloc[0] if e[c].notna().any() else 'missing') for c in e]),'No date-like row fields; release year is a year field.','## 5. Period','2025 annual release; chosen education measure uses 2019â€“2023 ACS five-year estimates. Other measures have different reference periods; they are not app factors.','## 6. Missing',tbl(['Column','Count','Share'],[(c,int(e[c].isna().sum()),f'{e[c].isna().mean():.3%}') for c in e]),'## 7. Duplicates',f'Exact duplicate rows: {e.duplicated().sum()}; duplicate key occurrences: {e["5-digit FIPS Code"].duplicated().sum()}.','## 8. Numeric summaries',tbl(['Column','Minimum','Median','Mean','Maximum'],[(c,*[round(float(v),6) if pd.notna(v) else 'missing' for v in [pd.to_numeric(e[c]).min(),pd.to_numeric(e[c]).median(),pd.to_numeric(e[c]).mean(),pd.to_numeric(e[c]).max()]]) for c in numcols]),'## 9. Text frequencies']
for c in textcols:
 if e[c].nunique()<60:report.extend([c,tbl(['Value','Count'],list(e[c].value_counts(dropna=False).items()))])
report.extend(['## 10. Shape','Wide: one row per geographic area, with measures across columns.'])
(out/'inspection_chr_2025.md').write_text('\n\n'.join(report),encoding='utf-8')
(out/'memo_capstone_factors.md').write_text(f'''# Capstone factor preparation

## Source and pull date

Education: County Health Rankings & Roadmaps 2025 annual release, downloaded December 11, 2026 from {rec['url']}. Original publisher: University of Wisconsin Population Health Institute. Measure: some post-secondary education among adults ages 25â€“44; underlying ACS 2019â€“2023 estimates. Employment: existing USDA ERS workbook, 2018 and 2023 employed residents. Rent: existing Zillow September 2026 snapshot.

## Rows and unit of observation

Education valid geographic records: {len(e)}; county-only: {len(ec)}. Final spine: {len(base)} counties. Eligible complete-factor counties: {int(eligible.sum())}.

## Period

Education 2019â€“2023, employment change 2018â€“2023, rent September 2026.

## Missing and duplicates

New source geography keys and join keys are unique. Coverage: {meta['coverage']}. Complete cases: {meta['eligible_counties']}; excluded: {meta['excluded_counties']}. Missing values remain missing, not zero.

## Cleaning

Remove the variable-label row, {len(raw)} to {len(e)} records; then filter countycode != 000, {len(e)} to {len(ec)}. Convert education raw fraction to percent in a new column; original source retained. Employment growth is 100 times (2023/2018 - 1), with missing/zero baseline excluded. The original county_table.csv is preserved; extension is county_table_capstone.csv.

## Combining

Left joins on unique five-character text GEOID. Expected and actual rows: {len(base)} at each join. Reports: {json.dumps(reports)}. Gazetteer coordinates align exactly with all original spine keys and were copied in original order for the map.

## Caveats

Education describes residents, not the availability or quality of local colleges. Employed residents measure general employment, not finance positions or vacancies. Different source periods are explicit. Missing rents select larger rental markets. Map positions are Census internal points, not exact centers or homes.
''',encoding='utf-8')
with (out/'cleaning_log.md').open('a',encoding='utf-8') as f:f.write(f'\n- Capstone education: {len(raw)} parsed rows to {len(e)} valid geography records to {len(ec)} county records; new education_pct = raw fraction times 100.\n- Capstone employment: {len(u)} to {len(uc)} county rows; derive employment_growth_pct from 2018 and 2023 employment.\n- Capstone factor left joins: {reports}; final {len(base)} rows, {len(base.columns)} columns; population total {int(base.POPESTIMATE2024.sum())}, unchanged.\n')
print(json.dumps(meta,indent=2))

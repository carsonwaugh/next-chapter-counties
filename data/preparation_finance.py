"""Add private-sector finance and insurance annual pay from BLS QCEW."""
from pathlib import Path
import pandas as pd,json,csv
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--project-root',required=True);args=parser.parse_args()
R=Path(args.project_root).resolve();raw=R/'data_raw/qcew_2024_finance_insurance_2026-12-11.csv';q=pd.read_csv(raw,dtype=str)
c=q.loc[q.agglvl_code.eq('74')&q.own_code.eq('5')&q.area_fips.str.fullmatch(r'\d{5}',na=False)&~q.area_fips.str.endswith('999')].copy();c['GEOID']=c.area_fips
c['finance_avg_annual_pay_2024']=pd.to_numeric(c.avg_annual_pay,errors='raise').where(c.disclosure_code.isna()&pd.to_numeric(c.avg_annual_pay).gt(0)).astype('Int64')
s=pd.read_csv(R/'capstone/data/counties.csv',dtype={'GEOID':str});s=s.drop(columns='finance_avg_annual_pay_2024',errors='ignore');assert s.GEOID.is_unique and c.GEOID.is_unique
lu=s.loc[~s.GEOID.isin(c.GEOID),['GEOID','USPS','NAME']];ru=c.loc[~c.GEOID.isin(s.GEOID),['GEOID']]
out=s.merge(c[['GEOID','finance_avg_annual_pay_2024']],on='GEOID',how='left',validate='one_to_one',sort=False);assert len(out)==len(s)
out.to_csv(R/'capstone/data/counties.csv',index=False);out.to_csv(R/'data_clean/county_table_six_factors.csv',index=False)
lu.to_csv(R/'output/finance_pay_unmatched_spine.csv',index=False);ru.to_csv(R/'output/finance_pay_unmatched_source.csv',index=False)
required=['rent_2026_09','employment_growth_pct','education_pct','recreation_per_10k','finance_avg_annual_pay_2024']+[f'temp_{m:02}' for m in range(1,13)]
meta=json.loads((R/'capstone/data/metadata.json').read_text());audit=dict(source='finance industry pay',spine_in=len(s),source_in=len(c),matched=int(s.GEOID.isin(c.GEOID).sum()),unmatched_spine=len(lu),unmatched_source=len(ru),spine_examples=lu.head(3).to_dict('records'),source_examples=ru.GEOID.head(3).tolist())
meta['joins']=[j for j in meta['joins'] if j['source']!='finance industry pay']+[audit];meta['coverage']['finance_avg_annual_pay_2024']=int(out.finance_avg_annual_pay_2024.notna().sum());meta['eligible_counties']=int(out[required].notna().all(axis=1).sum());meta['excluded_counties']=len(out)-meta['eligible_counties'];meta['finance_pay_source']='BLS QCEW 2024 annual, private ownership 5, NAICS 52, county aggregation 74';meta['benton_six_factor']=json.loads(out.loc[out.GEOID.eq('05007')].to_json(orient='records'));(R/'capstone/data/metadata.json').write_text(json.dumps(meta,indent=2),encoding='utf-8')
with (R/'data_raw/manifest.csv').open(newline='',encoding='utf-8-sig') as f:old=list(csv.DictReader(f));fields=list(old[0])
with (R/'data_raw/manifest.csv').open('a',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=fields)
 for name in ['salary_pull.json','finance_pay_pull.json']:
  rec=json.loads((R/'work'/name).read_text());d=pd.read_csv(R/'data_raw'/rec['file_name'],dtype=str);rec['row_count']=len(d)
  if not any(x['file_name']==rec['file_name'] for x in old):w.writerow(rec)
# Inspect both downloaded raw files; broad pay is retained for provenance but not used in the app.
def tbl(h,rs):return '\n'.join(['| '+' | '.join(h)+' |','| '+' | '.join(['---']*len(h))+' |']+['| '+' | '.join(str(x).replace('|','\\|') for x in r)+' |' for r in rs])
reports=[]
for fn in ['qcew_2024_all_industries_2026-12-11.csv','qcew_2024_finance_insurance_2026-12-11.csv']:
 d=pd.read_csv(R/'data_raw'/fn,dtype=str);codes=['area_fips','own_code','industry_code','agglvl_code','size_code','qtr','disclosure_code','lq_disclosure_code','oty_disclosure_code'];nums=[x for x in d if x not in codes]
 report=[f'# {fn}',f'1. Rows and columns: {len(d):,}, {len(d.columns)}.','2. Unit: one geographic area Ã— ownership Ã— industry Ã— size Ã— annual period.','3. Composite key: area_fips + own_code + industry_code + agglvl_code + size_code + year + qtr; all code fields text with zeros preserved. Duplicate key occurrences: '+str(d.duplicated(['area_fips','own_code','industry_code','agglvl_code','size_code','year','qtr']).sum()),'4. Column types and examples',tbl(['Column','Type','Example'],[(x,'text' if x in codes else 'decimal' if 'pct' in x or x.startswith('lq_') else 'whole number',d[x].dropna().iloc[0] if d[x].notna().any() else 'missing') for x in d]),'No date field is converted; year is the annual reference year.','5. Period: '+', '.join(sorted(d.year.unique()))+'; one annual period, no within-series gaps to check.','6. Missing cells (blank disclosure flags mean not suppressed, not missing pay)',tbl(['Column','Count','Share'],[(x,int(d[x].isna().sum()),f'{d[x].isna().mean():.3%}') for x in d]),'7. Exact duplicates: '+str(d.duplicated().sum()),'8. Numeric summaries',tbl(['Column','Min','Median','Mean','Max'],[(x,*[round(float(v),5) for v in [pd.to_numeric(d[x]).min(),pd.to_numeric(d[x]).median(),pd.to_numeric(d[x]).mean(),pd.to_numeric(d[x]).max()]]) for x in nums]),'9. Text frequencies']
 for x in codes:
  if d[x].nunique()<60:report+=[x,tbl(['Value','Count'],list(d[x].value_counts(dropna=False).items()))]
 report+=['10. Shape: long across areas and ownerships; annual measures across columns.'];reports.append('\n\n'.join(report))
(R/'output/inspection_qcew_pay.md').write_text('\n\n'.join(reports),encoding='utf-8')
memo=f'''# Finance-industry pay memo

## Source and pull date

BLS QCEW annual-average industry 52 CSV, 2024, downloaded December 11, 2026. Original URL: https://data.bls.gov/cew/data/api/2024/a/industry/52.csv. Raw hash, byte size and pull time are in the manifest. An all-industry file was also downloaded during exploration but is not used as an app factor.

## Rows and unit of observation

Raw finance file: {len(q):,} rows, {len(q.columns)} columns. Select private ownership 5, county sector aggregation 74, valid numeric county keys excluding 999 unallocated areas: {len(c):,} rows, one per county key.

## Period

2024 annual averages, all employees at private finance and insurance (NAICS 52) establishments.

## Missing and duplicates

Prepared keys are unique. Suppressed county pay rows: {int(c.disclosure_code.notna().sum())}; all withheld pay stays missing. Nonpositive pay is not treated as a true zero. Complete six-factor app counties: {meta['eligible_counties']:,}.

## Cleaning

Keep raw avg_annual_pay and disclosure_code unchanged; create finance_avg_annual_pay_2024 as a numeric field with disclosure flags treated as missing. Do not impute from broad-pay, state or metro values. No raw bytes changed.

## Combining

Text county GEOID is unique on both sides, leading zeros preserved. Left join onto the {len(s):,}-row county spine; expected and actual rows out {len(out):,}. {json.dumps(audit)}. Unmatched lists saved in output/finance_pay_unmatched_*.csv. Available joined pay values: {meta['coverage']['finance_avg_annual_pay_2024']:,}; population control remains {int(out.POPESTIMATE2024.sum()):,}.

## Caveats

This is an industry measure, not an occupation or new-graduate salary. It covers all occupations and experience levels in private finance-and-insurance workplaces, includes wage components beyond base salary, and excludes finance occupations employed in other industries. Data are by job location, not employee residence. Average annual pay is total annual wages divided by annual-average employment, not the mean of surveyed job offers. Missing pay can reflect confidentiality suppression; it must not be scored as zero.
'''
(R/'output/memo_finance_pay.md').write_text(memo,encoding='utf-8');(R/'capstone/FINANCE_PAY_NOTES.md').write_text(memo,encoding='utf-8')
with (R/'output/cleaning_log.md').open('a',encoding='utf-8') as f:f.write(f'\n- Finance QCEW filter: {len(q):,} raw rows to {len(c):,} unique private-finance county rows; create separate pay field, with {int(c.disclosure_code.notna().sum())} suppressed values missing.\n- Finance pay left join: {audit}; output {len(out):,} rows, {len(out.columns)} columns; population control {int(out.POPESTIMATE2024.sum()):,}, unchanged.\n')
print(json.dumps({'join':audit,'eligible':meta['eligible_counties'],'pay_coverage':meta['coverage']['finance_avg_annual_pay_2024'],'Arkansas':json.loads(out.loc[out.GEOID.isin(['05007','05143']),['GEOID','NAME','finance_avg_annual_pay_2024']].to_json(orient='records'))},indent=2))

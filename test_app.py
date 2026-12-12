from pathlib import Path
import sys
APP=Path(__file__).resolve().parent
sys.path.insert(0,str(APP))
import pandas as pd
from scoring import FACTORS,MONTHS,prepare_scores,rank_counties,with_climate
from streamlit.testing.v1 import AppTest
x=pd.DataFrame({'GEOID':['00001','00002','00003'],'rent_2026_09':[10,20,30],'employment_growth_pct':[1,2,3],'education_pct':[30,20,10],'recreation_per_10k':[1,2,3],'finance_avg_annual_pay_2024':[40000,60000,80000],**{c:[40,60,80] for c in MONTHS}})
s=prepare_scores(x,(50,70));assert s.climate_months.tolist()==[0,12,0];assert s.rent_2026_09_score.tolist()==[100,50,0]
w=dict.fromkeys(FACTORS,0);w['climate_months']=1;r=rank_counties(s,w);assert r.iloc[0].GEOID=='00002';assert r.iloc[0]['Fit score']==100
s2=prepare_scores(x,(75,85));assert rank_counties(s2,w).iloc[0].GEOID=='00003'
x.loc[0,'temp_01']=None;assert len(prepare_scores(x))==2
real=pd.read_csv(APP/'data/counties.csv',dtype={'GEOID':str});a=prepare_scores(real,(45,75));b=prepare_scores(real,(65,85));assert len(a)==len(b)==1334
r=rank_counties(a,dict.fromkeys(FACTORS,5));assert r['Fit score'].between(0,100).all();assert (r['Fit score']-r[[c+'_contribution' for c in FACTORS]].sum(axis=1)).abs().max()<1e-10
at=AppTest.from_file(str(APP/'streamlit_app.py'),default_timeout=60).run();print('Initial exceptions',[e.message for e in at.exception]);assert not at.exception
sliders=[s for s in at.slider if not s.label.startswith('My comfortable monthly average')];assert len(sliders)==6
for s in sliders:s.set_value(0)
next(b for b in at.button if 'Unwrap' in b.label).click().run();assert not at.exception;assert at.warning
next(s for s in at.selectbox if 'A career leap' in s.options).select('A career leap').run();assert not at.exception
next(s for s in at.slider if s.label.startswith('My comfortable monthly average')).set_value((65,85));next(b for b in at.button if 'Unwrap' in b.label).click().run();assert not at.exception
at.number_input[0].set_value(1).run();assert not at.exception;assert any('No counties match' in str(i.value) for i in at.info)
at.number_input[0].set_value(0).run();at.multiselect[0].set_value(['AR']).run();assert not at.exception
next(s for s in at.selectbox if s.label=='First county').select('Kalawao County, HI').run();assert not at.exception;assert any('not ranked' in str(i.value) for i in at.info)
print('PASS: six factors, climate preference reversal, missing climate, fixed eligibility, weighted arithmetic, zero weights, profiles, climate controls, budget, state filter, missing-data comparison.')

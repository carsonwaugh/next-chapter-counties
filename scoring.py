"""Transparent six-factor scoring; presentation does not change this arithmetic."""
import pandas as pd
MONTHS=[f'temp_{m:02}' for m in range(1,13)]
FACTORS={'rent_2026_09':('Rent',True),'employment_growth_pct':('Employment growth',False),'education_pct':('Education',False),'climate_months':('Climate fit',False),'recreation_per_10k':('Recreation',False),'finance_avg_annual_pay_2024':('Finance-industry pay',False)}
def with_climate(data,comfort_range=(45,75)):
    low,high=comfort_range
    if low>high:raise ValueError('Temperature bounds are reversed.')
    d=data.copy();m=d[MONTHS];d['climate_months']=m.ge(low).mul(m.le(high)).sum(axis=1).where(m.notna().all(axis=1))
    return d

def prepare_scores(data,comfort_range=(45,75)):
    eligible=with_climate(data,comfort_range).dropna(subset=list(FACTORS)).copy();n=len(eligible)
    for col,(_,ascending) in FACTORS.items():
        rank=eligible[col].rank(method='average',ascending=ascending)
        eligible[col+'_score']=50.0 if n<=1 else 100*(n-rank)/(n-1)
    return eligible

def rank_counties(scored,weights):
    if set(weights)!=set(FACTORS):raise ValueError('Supply a weight for every factor.')
    if any(v<0 for v in weights.values()) or sum(weights.values())<=0:raise ValueError('Give at least one factor a positive weight.')
    result=scored.copy();total=sum(weights.values());result['Fit score']=0.0
    for col in FACTORS:
        result[col+'_contribution']=result[col+'_score']*weights[col]/total
        result['Fit score']+=result[col+'_contribution']
    result=result.sort_values(['Fit score','GEOID'],ascending=[False,True]).reset_index(drop=True);result['National rank']=range(1,len(result)+1)
    return result

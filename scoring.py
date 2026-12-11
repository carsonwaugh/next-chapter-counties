"""Deterministic county fit scoring, independent of the interface."""
import pandas as pd
FACTORS={'rent_2026_09':('Rent',True),'employment_growth_pct':('Employment growth',False),'education_pct':('Education',False)}
def prepare_scores(data):
    eligible=data.dropna(subset=list(FACTORS)).copy()
    n=len(eligible)
    for col,(_,ascending) in FACTORS.items():
        rank=eligible[col].rank(method='average',ascending=ascending)
        eligible[col+'_score']=50.0 if n<=1 else 100*(n-rank)/(n-1)
    return eligible

def rank_counties(scored,weights):
    if any(v<0 for v in weights.values()) or sum(weights.values())<=0:
        raise ValueError('Give at least one factor a positive weight.')
    result=scored.copy();total=sum(weights.values());result['Fit score']=0.0
    for col in FACTORS:
        result[col+'_contribution']=result[col+'_score']*weights[col]/total
        result['Fit score']+=result[col+'_contribution']
    result=result.sort_values(['Fit score','GEOID'],ascending=[False,True]).reset_index(drop=True)
    result['National rank']=range(1,len(result)+1)
    return result

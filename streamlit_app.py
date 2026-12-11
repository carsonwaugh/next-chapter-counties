from pathlib import Path
import json
import pandas as pd
import plotly.express as px
import streamlit as st
from scoring import FACTORS,prepare_scores,rank_counties

HERE=Path(__file__).resolve().parent
st.set_page_config(page_title='Home for the Holidays | County guide',page_icon='🎄',layout='wide')
@st.cache_data
def load():
    return pd.read_csv(HERE/'data/counties.csv',dtype={'GEOID':str}),json.loads((HERE/'data/metadata.json').read_text())
df,meta=load();df['County']=df.NAME+', '+df.USPS
scored=prepare_scores(df)
colors={'Rent':'#27634A','Employment growth':'#A73447','Education':'#B58B35'}
st.markdown('''<style>
.stApp {background:#F8FAF6;color:#183C32;background-image:radial-gradient(#B9CABB45 .7px,transparent .7px);background-size:20px 20px;}
h1,h2,h3 {letter-spacing:-.035em;} h1 {font-family:Georgia,serif!important;font-size:3.5rem!important;font-weight:500!important;color:#173E30!important;}
[data-testid="stSidebar"] {background:#E6EEE7;border-right:1px solid #C9D7C9;}
[data-testid="stMetric"] {background:#FFFDF8;border:1px solid #D9DECE;border-top:3px solid #B89349;border-radius:12px;padding:18px;}
[data-testid="stMetricValue"] {color:#8B2436;} .eyebrow {font-size:14px;letter-spacing:.16em;color:#8B2436;font-weight:700;margin-top:16px;}
.hero-note {font-size:18px;max-width:820px;color:#53655D;margin-bottom:20px;line-height:1.6;}
.stButton>button,.stFormSubmitButton>button {border-radius:8px;}
[data-baseweb="tab-list"]{border-bottom:1px solid #CDD8CE;}
.winter-scene {border-radius:18px;overflow:hidden;margin:12px 0 24px;background:#123A2F;}
.winter-scene svg{display:block;width:100%;height:auto;max-height:180px;}
.christmas-lights{display:flex;justify-content:space-around;height:24px;border-top:2px solid #567466;margin:0 0 16px;}
.christmas-lights i{width:9px;height:13px;background:#B62F45;border-radius:0 0 60% 60%;box-shadow:0 3px 12px #B62F4540;}
.christmas-lights i:nth-child(3n+1){background:#D5AA55;box-shadow:0 3px 12px #D5AA5560;}
.christmas-lights i:nth-child(3n+2){background:#3C795B;}
.snowfall{pointer-events:none;position:fixed;inset:0;overflow:hidden;z-index:2;}
.snowfall span{position:absolute;top:-30px;color:#A8BFB0;opacity:.5;font-size:16px;animation:fall 18s linear infinite;}
@keyframes fall{to{transform:translate(35px,105vh);}}
@media(prefers-reduced-motion:reduce){.snowfall{display:none;}}
@media(max-width:700px){h1{font-size:2.4rem!important;}.winter-scene svg{min-height:90px;}}
</style>''',unsafe_allow_html=True)
st.markdown('<div class="christmas-lights" aria-hidden="true">'+'<i></i>'*30+'</div>',unsafe_allow_html=True)
st.markdown('<div class="eyebrow">HOME FOR THE HOLIDAYS · YOUR NEXT CHAPTER STARTS HERE</div>',unsafe_allow_html=True)
st.title('Find a place to hang your stockings.')
st.markdown('<div class="hero-note">A little Christmas spirit. A real-world decision. Build your county wish list around rent, employment growth, and education—and unwrap the trade-offs behind every match.</div>',unsafe_allow_html=True)
st.markdown('''<div class="winter-scene" role="img" aria-label="A peaceful snowy village with evergreen trees, warm windows, and a starry sky"><svg viewBox="0 0 1100 170" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#123A2F"/><stop offset="1" stop-color="#2C5946"/></linearGradient><g id="tree"><path d="M0 0L-22 40H-14L-32 65H32L14 40H22Z" fill="#183F32"/><path d="M0 0L-18 34H18Z" fill="#E0EBDF"/><path d="M-20 48L-30 63H30L20 48L7 53Z" fill="#D2E2D1"/><rect x="-3" y="65" width="6" height="14" fill="#704E3B"/></g></defs>
<rect width="1100" height="170" fill="url(#sky)"/><circle cx="920" cy="36" r="17" fill="#F5E3B2"/>
<g fill="#DFE7D0"><circle cx="50" cy="31" r="1.6"/><circle cx="130" cy="56" r="1.4"/><circle cx="220" cy="23" r="1.4"/><circle cx="335" cy="46" r="1.6"/><circle cx="460" cy="21" r="1.5"/><circle cx="570" cy="43" r="1.5"/><circle cx="715" cy="25" r="1.5"/><circle cx="820" cy="63" r="1.4"/><circle cx="1010" cy="54" r="1.5"/></g>
<path d="M0 130Q200 76 390 125T760 118T1100 111V170H0Z" fill="#D0E0D0"/><path d="M0 151Q220 120 400 149T800 145T1100 143V170H0Z" fill="#F2F5E9"/>
<use href="#tree" x="85" y="63"/><use href="#tree" x="155" y="80"/><use href="#tree" x="1000" y="59"/><use href="#tree" x="1055" y="83"/><use href="#tree" x="795" y="73"/>
<rect x="480" y="88" width="105" height="61" rx="2" fill="#9B3D41"/><path d="M464 91L533 43L600 91Z" fill="#F7F6EA"/><path d="M475 91L533 52L589 91Z" fill="#624338"/><rect x="500" y="105" width="21" height="22" fill="#F0CF7F"/><rect x="546" y="105" width="21" height="22" fill="#F0CF7F"/><rect x="526" y="119" width="14" height="30" fill="#5A3D32"/>
<path d="M0 168Q400 143 520 157T1100 160" fill="none" stroke="#FFFFFF" stroke-width="10"/>
</svg></div>''',unsafe_allow_html=True)
with st.sidebar:
    st.header('Your Christmas wish list')
    snowfall=st.toggle('Gentle snowfall',value=True,help='Decorative only. Respects reduced-motion settings.')
    profile=st.selectbox('Start with a priority',['Balanced','Rent first','Career first','Education first'])
    presets={'Balanced':[5,5,5],'Rent first':[8,4,3],'Career first':[3,8,4],'Education first':[3,4,8]}
    with st.form('priorities'):
        st.caption('Choose importance from 0 (ignore) to 10 (highest), then apply.')
        a=st.slider('Lower rent',0,10,presets[profile][0],key='rent_'+profile)
        b=st.slider('Employment growth',0,10,presets[profile][1],key='jobs_'+profile)
        c=st.slider('Education',0,10,presets[profile][2],key='edu_'+profile)
        st.form_submit_button('Unwrap my matches',type='primary',width='stretch')
    weights=dict(zip(FACTORS,[a,b,c]));total=sum(weights.values())
    st.subheader('Weights used')
    for col,(label,_) in FACTORS.items():st.write(f'{label}: **{weights[col]/total:.0%}**' if total else f'{label}: —')
    st.caption('Scores always use the same complete-data county set. Filters narrow your view; they do not change scores.')
    st.divider()
    chosen_states=st.multiselect('Show states',sorted(scored.USPS.unique()),placeholder='All states')
    budget=st.number_input('Maximum monthly rent ($; 0 = no limit)',min_value=0,value=0,step=100)
    st.caption('September 2026 rent · historical employment growth, 2018–2023 · education, 2019–2023')
ranked=rank_counties(scored,weights) if total else None
k1,k2,k3=st.columns(3)
k1.metric('Counties you can rank',f'{len(scored):,}')
k2.metric('Counties in the source spine',f'{len(df):,}')
k3.metric('Factors in your decision','3')
st.caption(f'{meta["excluded_counties"]:,} counties lack at least one factor and are excluded from rankings. Missing does not mean zero.')
ranking,compare,explore,method=st.tabs(['Your county wish list','Compare two homes','Explore the winter map','How this works'])
formats={'Fit score':'%.2f','Monthly rent ($)':'$%.2f','Employment growth (%)':'%.2f','Education (%)':'%.2f'}
def display_table(d):
    return d.rename(columns={'rent_2026_09':'Monthly rent ($)','employment_growth_pct':'Employment growth (%)','education_pct':'Education (%)'})
def style_chart(fig):
    fig.update_layout(font=dict(family='Arial',color='#183C32',size=14),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',margin=dict(l=10,r=10,t=35,b=10),legend_title_text='')
    return fig
with ranking:
    st.header('Your county wish list')
    if ranked is None:st.warning('Give at least one factor a positive weight to calculate a ranking.')
    else:
        view=ranked.copy()
        if chosen_states:view=view[view.USPS.isin(chosen_states)]
        if budget:view=view[view.rent_2026_09.le(budget)]
        st.caption(f'{len(view):,} counties match your filters. National ranks are among all {len(ranked):,} eligible counties. Ties are ordered by county code.')
        if view.empty:st.info('No counties match these filters. Raise your rent limit or choose other states.')
        else:
            winner=view.iloc[0]
            st.subheader(f'At the top of your list: {winner.County}')
            st.write(f'**{winner["Fit score"]:.2f}/100 fit** · ${winner.rent_2026_09:,.0f}/month rent · {winner.employment_growth_pct:+.1f}% employment growth · {winner.education_pct:.1f}% some post-secondary education')
            table=display_table(view[['National rank','County','Fit score']+list(FACTORS)])
            st.dataframe(table.head(25),hide_index=True,width='stretch',column_config={k:st.column_config.NumberColumn(k,format=v) for k,v in formats.items()})
            st.download_button('Download my full ranking',table.to_csv(index=False).encode(),'holiday_county_wish_list.csv','text/csv')
            st.subheader('What drives the top ten?')
            pieces=[]
            for _,r in view.head(10).iterrows():
                for col,(label,_) in FACTORS.items():pieces.append({'County':r.County,'Factor':label,'Fit-score points':r[col+'_contribution']})
            fig=px.bar(pd.DataFrame(pieces),x='Fit-score points',y='County',color='Factor',orientation='h',color_discrete_map=colors,category_orders={'County':view.head(10).County.tolist()},labels={'Fit-score points':'Contribution to fit score (points out of 100)'})
            st.plotly_chart(style_chart(fig),width='stretch')
with compare:
    st.header('Two places to call home.')
    options=sorted(df.County);ca,cb=st.columns(2)
    left=ca.selectbox('First county',options,index=options.index('Benton County, AR'))
    right=cb.selectbox('Second county',options,index=options.index('Washington County, AR'))
    pair=df[df.County.isin([left,right])].copy().set_index('County').reindex(list(dict.fromkeys([left,right]))).reset_index()
    raw=display_table(pair[['County']+list(FACTORS)])
    st.dataframe(raw,hide_index=True,width='stretch',column_config={k:st.column_config.NumberColumn(k,format=v) for k,v in formats.items()})
    st.caption('Employment growth is 2018–2023; education is the share of adults ages 25–44 with some post-secondary education, 2019–2023.')
    for _,r in pair.iterrows():
        missing=[label for col,(label,_) in FACTORS.items() if pd.isna(r[col])]
        if missing:st.info(f'{r.County} is not ranked: missing '+', '.join(missing)+'.')
    if ranked is not None:
        rp=ranked[ranked.County.isin([left,right])]
        if not rp.empty:
            st.dataframe(rp[['County','National rank','Fit score']],hide_index=True,width='stretch')
            points=[]
            for _,r in rp.iterrows():
                for col,(label,_) in FACTORS.items():points.append({'County':r.County,'Factor':label,'Percentile score':r[col+'_score']})
            fig=px.bar(pd.DataFrame(points),x='Factor',y='Percentile score',color='County',barmode='group',range_y=[0,100],color_discrete_sequence=['#27634A','#A73447'])
            st.plotly_chart(style_chart(fig),width='stretch')
    st.caption('A percentile score is relative to eligible counties. It is not a forecast or a probability of success.')
with explore:
    st.header('A world of possibilities, wrapped in data.')
    fig=px.scatter(scored,x='rent_2026_09',y='employment_growth_pct',color='education_pct',hover_name='County',color_continuous_scale='Greens',labels={'rent_2026_09':'Monthly rent, September 2026 ($)','employment_growth_pct':'Employment change, 2018–2023 (%)','education_pct':'Some post-secondary education (%)'})
    st.plotly_chart(style_chart(fig),width='stretch')
    st.subheader('Where the eligible counties are')
    st.map(scored[['latitude','longitude']].dropna(),latitude='latitude',longitude='longitude',size=30,color='#27634A')
    st.caption('Dots mark Census county internal points. Coverage is concentrated in counties with Zillow rent observations.')
    with st.expander('Look up any county and its data coverage'):
        query=st.text_input('Search county or state',placeholder='For example: Benton or AR')
        browser=df[df.County.str.contains(query,case=False,regex=False)] if query else df
        st.dataframe(display_table(browser[['GEOID','County']+list(FACTORS)]),hide_index=True,width='stretch')
    st.download_button('Download the app’s county data',df.drop(columns='County').to_csv(index=False).encode(),'home_for_the_holidays_counties.csv','text/csv')
with method:
    st.header('How this works')
    st.write('Home for the Holidays compares county-level indicators for a finance graduate exploring places to live. It does not estimate a finance salary or promise a job.')
    st.subheader('Three factors, with their sources')
    st.markdown('''| Factor | Measure and period | Better when | Source |
|---|---|---|---|
| Rent | Zillow Observed Rent Index, September 2026, monthly dollars | Lower | [Zillow Research](https://www.zillow.com/research/data/), course snapshot dated October 26, 2026, pulled November 3, 2026 |
| Employment growth | 100 × (employed residents in 2023 / employed residents in 2018 − 1) | Higher | [USDA ERS County-level Data Sets](https://www.ers.usda.gov/data-products/county-level-data-sets), Unemployment2023 workbook, pulled November 3, 2026; underlying BLS LAUS |
| Education | Adults ages 25–44 with some post-secondary education, percent; ACS 2019–2023 | Higher | [County Health Rankings & Roadmaps, 2025 annual release](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation), downloaded December 11, 2026 |
''')
    st.caption('Education is a new source joined for this capstone. Gazetteer geography/coordinates: Census 2025 county gazetteer. Population context: Census Vintage 2024 estimates.')
    st.subheader('From priorities to fit scores')
    st.write(f'We use a fixed set of {len(scored):,} counties with all three factors, even when a weight is zero. Each factor is ranked best to worst: lower rent ranks first; higher growth and education rank first. Ties receive the average of the ranks they occupy.')
    st.code('factor score = 100 × (N − average rank) / (N − 1)\nfit score = sum(factor score × importance) / sum(importance)',language=None)
    st.write('N is the eligible county count. With no ties, best is 100 and worst is 0; tied values share a score. A one-county input receives 50. Sliders range from 0 to 10. Displayed weights are normalized to sum to 100%; calculations use full precision. All-zero priorities produce no ranking. Fit-score ties are ordered by five-character county code. Filters do not recompute percentiles.')
    if ranked is not None:
        r=ranked[ranked.GEOID.eq('05007')].iloc[0]
        st.write(f'Check the arithmetic for Benton County: rent score {r.rent_2026_09_score:.4f}, employment score {r.employment_growth_pct_score:.4f}, education score {r.education_pct_score:.4f}. With importance values {a}, {b}, {c}, its fit score is {r["Fit score"]:.4f}.')
    st.subheader('Coverage and caveats')
    st.dataframe(pd.DataFrame({'Factor':['Rent','Employment growth','Education'],'Counties with a value':[meta['coverage'][k] for k in FACTORS]}),hide_index=True)
    st.write(f'The source spine contains {len(df):,} counties/county equivalents; {len(scored):,} have all three factors, and {len(df)-len(scored):,} are excluded. Missing values are never changed to zero. All counties remain available in the comparison and county lookup. Invalid or zero employment baselines yield a missing growth rate.')
    st.markdown('''- Rent coverage favors larger markets; this is not a ranking of every American county. ZORI is an index-based typical market rent, not a guaranteed apartment quote or total living cost.
- Employment is a historical change in employed residents, not finance openings, workplace jobs, a forecast, or a measure adjusted for working-age population.
- Education describes residents, not college quality or local training availability. It does not imply that one community is inherently better.
- Source years and geographic definitions differ. Old Connecticut county codes do not match the newer planning-region spine and are not forced to match.
- Rents exclude utilities and moving costs; taxes, transport, insurance, salary, and personal circumstances are not modeled.
- County averages can hide neighborhood differences. Use the shortlist to guide further research, not as a complete relocation decision.
''')
    st.subheader('Join audit')
    for audit in meta['joins']:
        st.write(f"{audit['source'].title()}: {audit['source_in']:,} county source rows left-joined onto {audit['spine_in']:,} unique text FIPS keys; {audit['matched']:,} matched, {audit['unmatched_spine']:,} unmatched spine rows, {audit['unmatched_source']:,} unmatched source rows. All {meta['rows']:,} spine rows survived.")
    st.caption('Built from the student’s FDA-Housing county table. Data snapshots are fixed; this app does not claim live market conditions.')
st.divider();st.caption('HOME FOR THE HOLIDAYS · A festive wish list. A transparent decision. A new place to call home.')
if snowfall:
    st.markdown('<div class="snowfall" aria-hidden="true">'+''.join(f'<span style="left:{i*6.1}%;animation-delay:-{i*1.7}s;animation-duration:{16+i%5*3}s">❄</span>' for i in range(17))+'</div>',unsafe_allow_html=True)


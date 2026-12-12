from pathlib import Path
import json
import hashlib
import pandas as pd
import plotly.express as px
import streamlit as st
from scoring import FACTORS,MONTHS,with_climate,prepare_scores,rank_counties
from village import CSS,village_scene

HERE=Path(__file__).resolve().parent
st.set_page_config(page_title='Home for the Holidays | North Star Village',page_icon='🎄',layout='wide')
@st.cache_data
def load(data_version):return pd.read_csv(HERE/'data/counties.csv',dtype={'GEOID':str}),json.loads((HERE/'data/metadata.json').read_text())
data_version=hashlib.sha256((HERE/'data/counties.csv').read_bytes()+(HERE/'data/metadata.json').read_bytes()).hexdigest()
source,meta=load(data_version);source['County']=source.NAME+', '+source.USPS
st.markdown(CSS,unsafe_allow_html=True)
with st.sidebar:
    st.markdown('### 🎄 The Wish List Workshop')
    st.caption('Pack your priorities. Find your next place to call home.')
    snowfall=st.toggle('Let it snow',value=True)
    lights=st.toggle('Light the village tree',value=True)
    st.markdown('#### 🎵 Christmas village radio')
    muted=st.toggle('Mute Christmas music',value=False,key='mute_music')
    if not muted:
        st.audio(str(HERE/'assets/silent_night_village.wav'),format='audio/wav',loop=True,autoplay=True,alt='Silent Night, a gentle instrumental Christmas arrangement with bells and warm accompaniment, playing on repeat.')
        st.caption('Silent Night · looping instrumental. If it is quiet, press play once to enable sound. Use the player to pause or adjust volume.')
    else:
        st.caption('Music muted. Turn the switch off to restart the music.')
    st.divider()
    profile=st.selectbox('Choose a wish-list starter',['A little of everything','A cozy budget','A career leap','A curious mind','Out and about'])
    presets={'A little of everything':[5,5,5,5,5,5],'A cozy budget':[10,4,3,5,3,7],'A career leap':[3,8,6,3,4,10],'A curious mind':[4,5,10,3,5,5],'Out and about':[4,4,3,7,10,5]}
    with st.form('priorities'):
        st.caption('Importance: 0 = ignore, 10 = counts most. Apply to unwrap your ranking.')
        values=[]
        for i,(col,(label,_)) in enumerate(FACTORS.items()):values.append(st.slider(label,0,10,presets[profile][i],key=col+'_'+profile))
        comfort=st.slider('My comfortable monthly average (°F)',0,100,(45,75),help='Climate fit counts months whose 2015–2024 mean is inside this inclusive range. It does not count comfortable days.')
        st.form_submit_button('🎁 Unwrap my matches',type='primary',width='stretch')
    weights=dict(zip(FACTORS,values));total=sum(values)
    st.subheader('Your weights')
    for col,(label,_) in FACTORS.items():st.write(f'{label}: **{weights[col]/total:.1%}**' if total else f'{label}: —')
    st.caption('Rounded display; scores use full precision. Temperature preferences change climate fit, not the eligible county set.')
    st.divider()
    chosen_states=st.multiselect('States on your list',sorted(source.USPS.unique()),placeholder='All states')
    budget=st.number_input('Maximum monthly rent ($; 0 = no limit)',min_value=0,value=0,step=100)
    st.caption('Filters narrow the list without changing national scores.')
df=with_climate(source,comfort);scored=prepare_scores(source,comfort);ranked=rank_counties(scored,weights) if total else None
st.markdown('<div class="eyebrow">HOME FOR THE HOLIDAYS · A CHRISTMAS VILLAGE FOR YOUR NEXT CHAPTER</div>',unsafe_allow_html=True)
st.title('Follow your North Star.\nFind your place to call home.')
st.markdown('<div class="hero-note">Welcome to the village. Bring six wishes for your next chapter—an affordable home, a growing employment base, an educated community, your kind of weather, things to do, and finance-industry pay. We’ll help you find where they come together.</div>',unsafe_allow_html=True)
st.markdown(village_scene(lights),unsafe_allow_html=True)
st.markdown('<div class="gift-row">'+''.join(f'<div class="gift"><b>{title}</b><small>{desc}</small></div>' for title,desc in [('🏠 A cozy home','Lower monthly rent'),('💼 A fresh start','Employment growth'),('📚 A curious community','Post-secondary education'),('🧣 Your kind of weather',f'Monthly means: {comfort[0]}–{comfort[1]}°F'),('🎠 A lively town','Recreation businesses per resident'),('💰 Finance-industry pay','Higher annual workplace pay')])+'</div>',unsafe_allow_html=True)
k1,k2,k3=st.columns(3);k1.metric('Counties ready to unwrap',f'{len(scored):,}');k2.metric('Counties in the source table',f'{len(df):,}');k3.metric('Wishes in your ranking',str(len(FACTORS)))
st.caption(f'{len(df)-len(scored):,} counties lack at least one factor. They remain in the county lookup and comparison. Missing values are not zero.')
ranking,compare,explore,method=st.tabs(['🎁 Your gift list','🏘️ Two places to call home','🗺️ The village atlas','📜 How this works'])
labels={'rent_2026_09':'Monthly rent ($)','employment_growth_pct':'Employment growth (%)','education_pct':'Education (%)','climate_months':'Comfortable months','recreation_per_10k':'Recreation businesses / 10k people','finance_avg_annual_pay_2024':'Finance-industry annual pay ($)'}
formats={'Fit score':'%.2f','Monthly rent ($)':'$%.2f','Employment growth (%)':'%.2f','Education (%)':'%.2f','Comfortable months':'%.0f','Recreation businesses / 10k people':'%.2f','Finance-industry annual pay ($)':'$%.0f'}
config={k:st.column_config.NumberColumn(k,format=v) for k,v in formats.items()}
colors={'Rent':'#77B99C','Employment growth':'#DE7284','Education':'#E3BC69','Climate fit':'#81BDD8','Recreation':'#BC9ED8','Finance-industry pay':'#F09F76'}
def tabular(d):return d.rename(columns=labels)
def chart(fig):
    fig.update_layout(font=dict(family='Arial',color='#F2E8D2',size=14),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',margin=dict(l=10,r=10,t=30,b=10),legend_title_text='')
    fig.update_xaxes(gridcolor='#48616A55');fig.update_yaxes(gridcolor='#48616A55');return fig
with ranking:
    st.header('A shortlist worth coming home to')
    if ranked is None:st.warning('Give at least one factor a positive weight to calculate a ranking.')
    else:
        view=ranked.copy()
        if chosen_states:view=view[view.USPS.isin(chosen_states)]
        if budget:view=view[view.rent_2026_09.le(budget)]
        st.caption(f'{len(view):,} counties match your filters. National ranks use all {len(scored):,} eligible counties.')
        if view.empty:st.info('No counties match these filters. Raise your rent limit or choose other states.')
        else:
            winner=view.iloc[0];st.subheader(f'⭐ At the top of your list: {winner.County}')
            st.write(f'**{winner["Fit score"]:.2f}/100 fit** · ${winner.rent_2026_09:,.0f}/month rent · {winner.employment_growth_pct:+.1f}% employment growth · {winner.climate_months:.0f} comfortable months · {winner.recreation_per_10k:.2f} recreation businesses per 10,000 residents · ${winner.finance_avg_annual_pay_2024:,.0f} finance-industry annual pay')
            table=tabular(view[['National rank','County','Fit score']+list(FACTORS)])
            st.dataframe(table.head(25),hide_index=True,width='stretch',column_config=config)
            st.download_button('Take my gift list with me',table.to_csv(index=False).encode(),'holiday_county_ranking.csv','text/csv')
            st.subheader('What is inside each match?')
            pieces=[{'County':r.County,'Factor':label,'Fit-score points':r[col+'_contribution']} for _,r in view.head(10).iterrows() for col,(label,_) in FACTORS.items()]
            st.plotly_chart(chart(px.bar(pd.DataFrame(pieces),x='Fit-score points',y='County',color='Factor',orientation='h',color_discrete_map=colors,category_orders={'County':view.head(10).County.tolist()},labels={'Fit-score points':'Contribution to fit score (points out of 100)'})),width='stretch')
with compare:
    st.header('Two doorsteps. Two possible futures.')
    options=sorted(df.County);a,b=st.columns(2)
    first=a.selectbox('First county',options,index=options.index('Benton County, AR'))
    second=b.selectbox('Second county',options,index=options.index('Washington County, AR'))
    pair=df.set_index('County').reindex(list(dict.fromkeys([first,second]))).reset_index()
    st.dataframe(tabular(pair[['County']+list(FACTORS)]),hide_index=True,width='stretch',column_config=config)
    st.caption('Pay is average annual pay in private finance-and-insurance workplaces, across all jobs and experience levels—not an entry-level salary estimate.')
    st.caption(f'Climate fit means months with 2015–2024 average temperatures between {comfort[0]}°F and {comfort[1]}°F, inclusive. Recreation is 2023 businesses per 2024 population.')
    for _,r in pair.iterrows():
        missing=[label for col,(label,_) in FACTORS.items() if pd.isna(r[col])]
        if missing:st.info(f'{r.County} is not ranked: missing '+', '.join(missing)+'.')
    if ranked is not None:
        rp=ranked[ranked.County.isin([first,second])]
        if not rp.empty:
            st.dataframe(rp[['County','National rank','Fit score']],hide_index=True,width='stretch',column_config=config)
            points=[{'County':r.County,'Factor':label,'Percentile score':r[col+'_score']} for _,r in rp.iterrows() for col,(label,_) in FACTORS.items()]
            st.plotly_chart(chart(px.bar(pd.DataFrame(points),x='Factor',y='Percentile score',color='County',barmode='group',range_y=[0,100],color_discrete_sequence=['#77B99C','#E3BC69'])),width='stretch')
    st.subheader('A year of weather, side by side')
    temperatures=pair[['County']+MONTHS].melt(id_vars='County',var_name='Month',value_name='Temperature (°F)');temperatures['Month']=temperatures.Month.map(dict(zip(MONTHS,['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])))
    fig=px.line(temperatures,x='Month',y='Temperature (°F)',color='County',markers=True,color_discrete_sequence=['#77B99C','#E3BC69']);fig.add_hrect(y0=comfort[0],y1=comfort[1],fillcolor='#77B99C',opacity=.12,line_width=0)
    st.plotly_chart(chart(fig),width='stretch');st.caption('Shaded band: your preferred range. County monthly averages over 2015–2024, not a forecast or a snowfall estimate.')
with explore:
    st.header('Explore beyond your own snow globe')
    colorfactor=st.selectbox('Color the trade-off chart by',['Education','Recreation','Climate fit']);colorcol={'Education':'education_pct','Recreation':'recreation_per_10k','Climate fit':'climate_months'}[colorfactor]
    st.plotly_chart(chart(px.scatter(scored,x='rent_2026_09',y='employment_growth_pct',color=colorcol,hover_name='County',color_continuous_scale=['#376876','#F0D18B'],labels=labels)),width='stretch')
    st.subheader('The places on the map')
    st.map(scored[['latitude','longitude']].dropna(),latitude='latitude',longitude='longitude',size=30,color='#D8AE5A')
    st.caption('Census county internal points. The map shows the eligible ranking universe, not all counties.')
    with st.expander('Find any county, including those missing a factor'):
        query=st.text_input('Search county or state',placeholder='For example: Benton or AR')
        browser=df[df.County.str.contains(query,case=False,regex=False)] if query else df
        st.dataframe(tabular(browser[['GEOID','County']+list(FACTORS)]),hide_index=True,width='stretch',column_config=config)
    st.download_button('Download all county factors',df.to_csv(index=False).encode(),'holiday_county_factors.csv','text/csv')
with method:
    st.header('How this works · the village ledger')
    st.write('A festive guide with transparent arithmetic. Six county-level indicators help you explore places to live; the app does not estimate a finance graduate salary or promise a job.')
    st.markdown('''| Factor | Measure and date | Better when | Source |
|---|---|---|---|
| Rent | Monthly Zillow Observed Rent Index, September 2026 | Lower | [Zillow Research](https://www.zillow.com/research/data/); course snapshot October 26, pulled November 3, 2026 |
| Employment growth | 100 × (2023 employed residents / 2018 employed residents − 1) | Higher | [USDA ERS](https://www.ers.usda.gov/data-products/county-level-data-sets), Unemployment2023; underlying BLS LAUS; pulled November 3, 2026 |
| Education | Adults ages 25–44 with some post-secondary education (%), ACS 2019–2023 | Higher | [County Health Rankings 2025 release](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation); pulled December 11, 2026 |
| Climate fit | Number of calendar months whose 2015–2024 average temperature is in your selected inclusive range | More months | [NOAA nClimDiv county data](https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/), December 7, 2026 vintage; pulled December 11, 2026 |
| Recreation | Arts, entertainment and recreation employer establishments (NAICS 71), 2023, per 10,000 residents in 2024 | Higher | [Census County Business Patterns 2023](https://www.census.gov/data/datasets/2023/econ/cbp/2023-cbp.html), with Census Vintage 2024 population; pulled December 11, 2026 |
| Finance-industry pay | Average annual pay in private finance and insurance workplaces (NAICS 52), 2024, dollars | Higher | [BLS Quarterly Census of Employment and Wages](https://www.bls.gov/cew/additional-resources/open-data/csv-data-slices.htm); pulled December 11, 2026 |
''')
    st.subheader('From wishes to weights to scores')
    st.write(f'The ranking uses a fixed set of {len(scored):,} counties with all six factors, including all twelve monthly temperatures. Zero weights do not change eligibility. Each factor receives a best-to-worst average rank: lower rent ranks first; higher growth, education, comfortable-month count, recreation and finance-industry pay rank first. Ties receive average ranks.')
    st.code('factor score = 100 × (N − average rank) / (N − 1)\nfit score = sum(factor score × importance) / sum(importance)',language=None)
    st.write('N is the eligible county count. With no ties, best is 100 and worst is 0. Ties share scores, including climate counties with the same number of months. If every value is identical, every county scores 50. A one-county universe also scores 50. Importance sliders run from 0 to 10 and are normalized by their sum. All-zero priorities produce no ranking. Scores use full precision; displays are rounded. Exact fit-score ties are ordered by text county code. Filters do not recompute percentiles.')
    st.write(f'Your climate preference is {comfort[0]}–{comfort[1]}°F. We average each calendar month across ten years, require ten valid observations per month, and count means within that range. Changing the range recomputes climate scores and the weighted ranking on the same county universe. Temperature is not snowfall; daily extremes and humidity are not modeled.')
    if ranked is not None:
        r=ranked[ranked.GEOID.eq('05007')].iloc[0]
        explanation=' + '.join(f'{weights[col]} × {r[col+"_score"]:.4f}' for col in FACTORS)
        st.write(f'Benton County example: ({explanation}) / {total} = {r["Fit score"]:.4f}.')
    st.subheader('Coverage and limitations')
    coverage=[meta['coverage'].get(c,meta['coverage'].get('climate_months')) for c in FACTORS]
    st.dataframe(pd.DataFrame({'Factor':[v[0] for v in FACTORS.values()],'Counties with a value':coverage}),hide_index=True)
    st.write(f'All {len(df):,} counties remain in lookup and comparison. {len(scored):,} can be ranked; {len(df)-len(scored):,} lack at least one factor. Missing values remain blank, never zero. The original local county_table.csv is preserved; app extensions are saved separately.')
    st.markdown('''- Rent coverage favors larger markets. ZORI is a typical market-rent index, not a guaranteed apartment quote or total cost of living.
- Employment growth measures employed residents across all industries, not finance openings, workplace jobs, or a forecast. Zero or missing baselines yield missing growth.
- Education describes residents, not college quality or local education access.
- Recreation counts employer businesses in a broad sector. Free parks, all attractions, quality, and distance to individual venues are not measured. Missing sector records are not assumed to be zero. The population denominator is one year newer than the business count.
- NOAA uses a different state numbering system; its documented state table was translated to Census FIPS before joining. Old county boundaries can leave unmatched records, including Connecticut planning regions. NOAA's official county crosswalk handles Washington, D.C.'s special 18511 → 11001 code.
- Population, rents, education, business counts and climate refer to different periods. No live conditions are claimed. Taxes, utilities, transport, insurance, salary and neighborhood variation are not modeled.
- Finance-industry pay covers all occupations and experience levels at private finance-and-insurance establishments. It is total annual wages divided by annual-average employment, can include bonuses, and is based on job location. It is not a starting salary, a specific finance occupation, take-home pay, or the pay of finance workers at firms in other industries. Confidentiality-suppressed values remain missing and are never zero-filled.
- Snow, glowing lights, a sleigh and music are decorative; none affects the data or fit score.
''')
    st.subheader('Join audit')
    for audit in meta['joins']:st.write(f"{audit['source'].title()}: {audit['source_in']:,} prepared county records left-joined to {audit['spine_in']:,} spine records; {audit['matched']:,} matches, {audit['unmatched_spine']:,} unmatched spine records, {audit['unmatched_source']:,} unmatched source records. Spine rows retained: {meta['rows']:,}.")
    st.caption('Map coordinates: Census 2025 county gazetteer internal points. Five-character county identifiers remain text. Original raw downloads are kept locally with hashes and a manifest.')
st.divider();st.caption('HOME FOR THE HOLIDAYS · Follow your North Star. Find your place to call home. 🎄')
if snowfall:st.markdown('<div class="snowfall" aria-hidden="true">'+''.join(f'<span style="left:{i*4.1}%;font-size:{10+i%4*4}px;animation-delay:-{i*1.7}s;animation-duration:{18+i%5*3}s">❄</span>' for i in range(25))+'</div>',unsafe_allow_html=True)

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Olympics Insights", page_icon="🏅", layout="wide")

# --- Olympic-themed header (SVG rings + dark-mode support) ---
st.markdown(
    """
    <style>
    .olympic-hero {background: linear-gradient(90deg, rgba(0,133,199,0.06), rgba(223,0,36,0.03)); padding:18px; border-radius:10px; display:flex; align-items:center; gap:20px; border:1px solid rgba(0,0,0,0.04); margin-bottom:18px}
    .rings-svg {width:140px; height:60px}
    .rings-svg circle {filter: drop-shadow(0 1px 2px rgba(0,0,0,0.15))}
    .page-title {font-size:32px; font-weight:800; color:#222}
    .page-sub {color:#444; margin-top:4px}

    /* Dark theme support */
    @media (prefers-color-scheme: dark) {
      .olympic-hero {background: linear-gradient(90deg, rgba(0,133,199,0.12), rgba(223,0,36,0.06)); border:1px solid rgba(255,255,255,0.06)}
      .page-title {color: #ffffff}
      .page-sub {color: #dddddd}
      .rings-svg circle {filter: drop-shadow(0 2px 3px rgba(0,0,0,0.6)); stroke-opacity:0.98}
    }
    </style>
    <div class="olympic-hero">
      <div>
        <!-- svg Olympic rings -->
        <svg class="rings-svg" viewBox="0 0 220 60" xmlns="http://www.w3.org/2000/svg">
          <g fill="none" stroke-width="6" stroke-linecap="round">
            <circle cx="34" cy="30" r="18" stroke="#0085C7"/>
            <circle cx="72" cy="30" r="18" stroke="#F4C300"/>
            <circle cx="110" cy="30" r="18" stroke="#000000"/>
            <circle cx="148" cy="30" r="18" stroke="#009F3D"/>
            <circle cx="186" cy="30" r="18" stroke="#DF0024"/>
          </g>
        </svg>
      </div>
      <div>
        <div class="page-title">Olympics Insights</div>
        <div class="page-sub">Interactive exploration of athlete & medal trends across Games</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def load_data(path="athlete_events_cleaned.csv"):
    df = pd.read_csv(path)
    # ensure useful columns exist
    if 'Medal_flag' not in df.columns:
        df['Medal_flag'] = df['Medal'].notna()
    # normalize some columns
    df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    df['BMI'] = pd.to_numeric(df['BMI'], errors='coerce')
    return df

# Load data
try:
    df = load_data()
except FileNotFoundError:
    st.error("Cleaned data file 'athlete_events_cleaned.csv' not found. Run the cleaning notebook first.")
    st.stop()

# Sidebar controls
st.sidebar.markdown("""
<div style='display:flex;align-items:center;gap:8px'>
<svg width='36' height='18' viewBox='0 0 220 60' xmlns='http://www.w3.org/2000/svg' style='margin-right:6px'>
  <g fill='none' stroke-width='4'>
    <circle cx='12' cy='12' r='8' stroke='#0085C7'/>
    <circle cx='36' cy='12' r='8' stroke='#F4C300'/>
    <circle cx='60' cy='12' r='8' stroke='#000000'/>
    <circle cx='84' cy='12' r='8' stroke='#009F3D'/>
    <circle cx='108' cy='12' r='8' stroke='#DF0024'/>
  </g>
</svg>
<strong style='font-size:16px'>Controls & Presets</strong>
</div>
""", unsafe_allow_html=True)

preset = st.sidebar.radio("Quick presets", options=["All time 🔁","Modern era (1990+) 🕰️", "Summer only ☀️", "Last 20 years ⏱️"], index=0)
# Palette and quick tips
st.sidebar.markdown("""
<div style='margin-top:8px;padding:6px;border-radius:6px;background:linear-gradient(90deg, rgba(0,133,199,0.03), rgba(223,0,36,0.02));'>
  <div style='font-size:13px; font-weight:600'>Medal palette</div>
  <div style='display:flex; gap:10px; align-items:center; margin-top:6px'>
    <div style='width:14px;height:14px;background:#FFD700;border-radius:3px;'></div><div style='font-size:12px'>Gold</div>
    <div style='width:14px;height:14px;background:#C0C0C0;border-radius:3px;margin-left:8px'></div><div style='font-size:12px'>Silver</div>
    <div style='width:14px;height:14px;background:#CD7F32;border-radius:3px;margin-left:8px'></div><div style='font-size:12px'>Bronze</div>
  </div>
</div>
""", unsafe_allow_html=True)
# Season fixed to Summer (dataset focused on Summer Games)
season = 'Summer'
# Year range adjusted by preset
# Year range adjusted by preset
min_year, max_year = int(df['Year'].min()), int(df['Year'].max())
if preset.startswith("All time"):
    year_range = st.sidebar.slider("Year range", min_year, max_year, (min_year, max_year))
elif preset.startswith("Modern era"):
    year_range = st.sidebar.slider("Year range", min_year, max_year, (1990, max_year))
elif "Summer" in preset:
    year_range = st.sidebar.slider("Year range", min_year, max_year, (min_year, max_year))
    # force filter to Summer when using this preset
    season = 'Summer'
elif preset.startswith("Last 20"):
    start = max(min_year, max_year-20)
    year_range = st.sidebar.slider("Year range", start, max_year, (start, max_year))
else:
    # fallback
    year_range = st.sidebar.slider("Year range", min_year, max_year, (min_year, max_year))

sex = st.sidebar.multiselect("Sex", options=['M','F'], default=['M','F'])

# Precompute top lists
top_15_countries = df['Team'].value_counts().head(50).index.tolist()
selected_countries = st.sidebar.multiselect("Countries (top 50) - choose none for all", options=top_15_countries, default=top_15_countries[:6])

top_sports = df['Sport'].value_counts().head(50).index.tolist()
selected_sports = st.sidebar.multiselect("Sports (top 50) - choose none for all", options=top_sports, default=top_sports[:6])

medal_filter = st.sidebar.selectbox("Medal status", options=['All','Medaled','Not medaled'])

# Apply filters
def filter_df(df, season, year_range, sex, countries, sports, medal_filter):
    d = df.copy()
    if season != 'All':
        d = d[d['Season'] == season]
    d = d[(d['Year'] >= year_range[0]) & (d['Year'] <= year_range[1])]
    if sex:
        d = d[d['Sex'].isin(sex)]
    if countries:
        d = d[d['Team'].isin(countries)]
    if sports:
        d = d[d['Sport'].isin(sports)]
    if medal_filter == 'Medaled':
        d = d[d['Medal_flag'] == True]
    elif medal_filter == 'Not medaled':
        d = d[d['Medal_flag'] == False]
    return d

filtered = filter_df(df, season, year_range, sex, selected_countries, selected_sports, medal_filter)

# Metrics
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Athlete rows", f"{len(filtered):,}")
with col2:
    st.metric("Medal rows", f"{filtered['Medal_flag'].sum():,}")
with col3:
    gold = int((filtered['Medal'] == 'Gold').sum())
    st.metric("Golds", f"{gold:,}")
with col4:
    st.metric("Median age", f"{filtered['Age'].median():.1f}")
with col5:
    st.metric("Mean BMI", f"{filtered['BMI'].mean():.1f}")

st.markdown("---")

# Row: medals per year and top countries
row1_col1, row1_col2 = st.columns([2,1])
with row1_col1:
    st.subheader("Medals per year")
    medals = filtered[filtered['Medal_flag']]
    medals_per_year = medals.groupby('Year').size().reset_index(name='count')
    if medals_per_year.empty:
        st.info("No medal records in current selection")
    else:
        fig = px.line(medals_per_year, x='Year', y='count', markers=True, title='Medals per Year')
        fig.update_traces(line=dict(color='#DF0024'))
        st.plotly_chart(fig, use_container_width=True)

with row1_col2:
    st.subheader("Top countries")
    top = medals['Team'].value_counts().head(10).reset_index()
    top.columns = ['Team','Medals']
    fig = px.bar(top, x='Medals', y='Team', orientation='h', color='Medals', color_continuous_scale='Blues')
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=420)
    st.plotly_chart(fig, use_container_width=True)

# Row: top sports and country-sport heatmap
row2_col1, row2_col2 = st.columns([1,1])
with row2_col1:
    st.subheader("Top sports by medals")
    top_s = medals['Sport'].value_counts().head(10).reset_index()
    top_s.columns = ['Sport','Medals']
    fig = px.bar(top_s, x='Medals', y='Sport', orientation='h', color='Medals', color_continuous_scale='OrRd')
    fig.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig, use_container_width=True)

with row2_col2:
    st.subheader("Country x Sport heatmap")
    top_ct = medals['Team'].value_counts().head(15).index.tolist()
    top_sp = medals['Sport'].value_counts().head(10).index.tolist()
    pivot = medals[medals['Team'].isin(top_ct) & medals['Sport'].isin(top_sp)].pivot_table(index='Team', columns='Sport', values='Medal', aggfunc='count', fill_value=0)
    if pivot.empty:
        st.info("No data for this heatmap with current filters")
    else:
        fig = go.Figure(data=go.Heatmap(z=pivot.values, x=list(pivot.columns), y=list(pivot.index), colorscale='YlGnBu'))
        fig.update_layout(height=450, margin=dict(l=100, r=20, t=30, b=80))
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Row: distributions
row3_col1, row3_col2 = st.columns(2)
with row3_col1:
    st.subheader("Age distribution: Medalists vs Non-medalists")
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=filtered[filtered['Medal_flag']]['Age'].dropna(), name='Medalists', opacity=0.7))
    fig.add_trace(go.Histogram(x=filtered[~filtered['Medal_flag']]['Age'].dropna(), name='Non-medalists', opacity=0.6))
    fig.update_layout(barmode='overlay', xaxis_title='Age', yaxis_title='Count')
    st.plotly_chart(fig, use_container_width=True)

with row3_col2:
    st.subheader("BMI by Medal status")
    fig = px.box(filtered, x='Medal_flag', y='BMI', points='outliers', color='Medal_flag', color_discrete_sequence=['#DF0024','#0085C7'])
    fig.update_layout(xaxis_title='Medaled', yaxis_title='BMI')
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Download filtered data
csv = filtered.to_csv(index=False).encode('utf-8')
st.download_button(label="Download filtered data as CSV", data=csv, file_name='athlete_events_filtered.csv', mime='text/csv')

# Tips and credits
with st.expander("About & Tips"):
    st.write("This app is themed for the Olympics: use the filters on the left to explore medal distributions, top countries, and athlete features (age, BMI).")
    st.write("Try filtering by Season, narrow the year range, or focus on specific countries/sports to find interesting patterns.")
    st.write("Built with Streamlit + Plotly. Data cleaned in `main.ipynb`.")

# Footer
st.markdown("---")
st.markdown("<div style='font-size:12px;color:#666'>Made by <strong>Arpit Ghai</strong> — for educational & analytical use only.</div>", unsafe_allow_html=True)

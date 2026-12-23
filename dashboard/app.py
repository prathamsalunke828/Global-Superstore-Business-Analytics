"""Streamlit dashboard for Global Superstore."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import streamlit as st
from src.data_cleaning import load_and_clean
from src.analysis import kpis, grouped_performance
from src.visualization import make_plotly_figures

st.set_page_config(page_title='Global Superstore Analytics',page_icon='📊',layout='wide')
st.title('Global Superstore | Business Analytics Dashboard')
st.caption('Recorded monetary units; the source assessment does not specify a currency.')
try:
    df, quality=load_and_clean(Path(__file__).resolve().parents[1]/'data/raw')
except (FileNotFoundError,ValueError) as exc:
    st.error(str(exc)); st.info('Add Global_Superstore2.csv or Global_Superstore2.xlsx to data/raw/ and rerun the app.'); st.stop()
with st.sidebar:
    st.header('Filters')
    years=st.multiselect('Year',sorted(df['Year'].unique()),default=sorted(df['Year'].unique()))
    regions=st.multiselect('Region',sorted(df['Region'].dropna().unique()),default=sorted(df['Region'].dropna().unique()))
    cats=st.multiselect('Category',sorted(df['Category'].dropna().unique()),default=sorted(df['Category'].dropna().unique()))
    segments=st.multiselect('Customer segment',sorted(df['Segment'].dropna().unique()),default=sorted(df['Segment'].dropna().unique()))
f=df[df['Year'].isin(years)&df['Region'].isin(regions)&df['Category'].isin(cats)&df['Segment'].isin(segments)].copy()
k=kpis(f); cols=st.columns(5)
for col,label,value in zip(cols,['Sales','Profit','Profit margin','Orders','Customers'],[f"{k['sales']:,.2f}",f"{k['profit']:,.2f}",f"{k['profit_margin']:.1f}%",f"{k['orders']:,}",f"{k['customers']:,}"]): col.metric(label,value)
trend,region=make_plotly_figures(f); c1,c2=st.columns(2); c1.plotly_chart(trend,use_container_width=True); c2.plotly_chart(region,use_container_width=True)
sub=grouped_performance(f,'Sub-Category'); st.subheader('Product profitability'); st.dataframe(sub,use_container_width=True)
st.subheader('Discount impact'); st.dataframe(grouped_performance(f,'Discount Band'),use_container_width=True)
st.download_button('Download filtered dataset',f.to_csv(index=False).encode('utf-8'),'global_superstore_filtered.csv','text/csv')

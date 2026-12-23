"""Matplotlib, Seaborn, and Plotly chart builders."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from .analysis import yearly_performance, grouped_performance, discount_performance

def make_static_charts(df, out_dir='reports/figures'):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True); sns.set_theme(style='whitegrid')
    y=yearly_performance(df); fig,ax=plt.subplots(figsize=(10,5)); ax.plot(y['Year'],y['Sales'],marker='o',label='Sales'); ax.plot(y['Year'],y['Profit'],marker='o',label='Profit'); ax.set(title='Annual sales and profit',ylabel='Recorded units'); ax.legend(); fig.tight_layout(); fig.savefig(out/'annual_sales_profit.png',dpi=160); plt.close(fig)
    c=grouped_performance(df,'Category').sort_values('Sales'); fig,ax=plt.subplots(figsize=(8,5)); ax.barh(c['Category'],c['Sales'],color='#2f6690'); ax.set(title='Sales by category',xlabel='Sales'); fig.tight_layout(); fig.savefig(out/'sales_by_category.png',dpi=160); plt.close(fig)
    s=grouped_performance(df,'Sub-Category').sort_values('Profit'); fig,ax=plt.subplots(figsize=(10,8)); ax.barh(s['Sub-Category'],s['Profit'],color=s['Profit'].map(lambda v:'#c0392b' if v<0 else '#3a7d44')); ax.axvline(0,color='black',lw=1); ax.set(title='Profit by sub-category',xlabel='Profit'); fig.tight_layout(); fig.savefig(out/'profit_by_subcategory.png',dpi=160); plt.close(fig)
    d=discount_performance(df); fig,ax=plt.subplots(figsize=(9,5)); ax.bar(d['Discount Band'].astype(str),d['Profit'],color='#7b2cbf'); ax.axhline(0,color='black'); ax.set(title='Profit by discount band',xlabel='Discount band',ylabel='Profit'); fig.tight_layout(); fig.savefig(out/'profit_by_discount_band.png',dpi=160); plt.close(fig)
    return sorted(str(p) for p in out.glob('*.png'))

def make_plotly_figures(df):
    import plotly.express as px
    y=yearly_performance(df); trend=px.line(y,x='Year',y=['Sales','Profit'],markers=True,title='Annual sales and profit')
    region=grouped_performance(df,'Region'); regions=px.bar(region.head(15),x='Region',y='Sales',color='Profit Margin',title='Regional sales performance')
    return trend, regions

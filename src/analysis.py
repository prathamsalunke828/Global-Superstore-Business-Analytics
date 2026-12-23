"""Reusable business metrics for Global Superstore."""
import pandas as pd

def kpis(df):
    sales=float(df['Sales'].sum()); profit=float(df['Profit'].sum())
    return {"sales":sales,"profit":profit,"profit_margin":(profit/sales*100 if sales else 0.0),"orders":int(df['Order ID'].nunique()),"customers":int(df['Customer ID'].nunique()) if 'Customer ID' in df else None,"products":int(df['Product ID'].nunique()) if 'Product ID' in df else None,"units":int(df['Quantity'].sum()) if 'Quantity' in df else None}

def yearly_performance(df):
    x=df.groupby('Year',as_index=False).agg(Sales=('Sales','sum'),Profit=('Profit','sum'),Orders=('Order ID','nunique')).sort_values('Year'); x['Profit Margin']=x['Profit'].div(x['Sales'])*100; x['YoY Sales Growth']=x['Sales'].pct_change()*100; return x

def grouped_performance(df, by):
    x=df.groupby(by,as_index=False).agg(Sales=('Sales','sum'),Profit=('Profit','sum'),Orders=('Order ID','nunique')); x['Profit Margin']=x['Profit'].div(x['Sales'].replace(0,pd.NA))*100; return x.sort_values('Sales',ascending=False)

def discount_performance(df): return grouped_performance(df,'Discount Band')
def descriptive_statistics(df):
    result={}
    for col in ['Sales','Profit','Discount']:
        s=df[col].dropna(); result[col]={"mean":float(s.mean()),"median":float(s.median()),"mode":float(s.mode().iloc[0]) if not s.mode().empty else None,"std":float(s.std())}
    return result

def correlation_matrix(df): return df[['Sales','Profit','Discount']].corr()

def loss_making_transactions(df): return df.loc[df['Profit']<0].sort_values('Profit')

def save_outputs(df, out_dir='data/processed'):
    from pathlib import Path
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    pd.DataFrame([kpis(df)]).to_csv(out/'kpis.csv',index=False)
    yearly_performance(df).to_csv(out/'yearly_performance.csv',index=False)
    for name,col in [('category_performance','Category'),('subcategory_performance','Sub-Category'),('market_performance','Market'),('region_performance','Region'),('segment_performance','Segment'),('discount_performance','Discount Band')]:
        if col in df: grouped_performance(df,col).to_csv(out/f'{name}.csv',index=False)
    loss_making_transactions(df).head(1000).to_csv(out/'loss_making_transactions_sample.csv',index=False)
    return out

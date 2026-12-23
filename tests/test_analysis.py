import pandas as pd
from src.data_cleaning import clean_data
from src.analysis import kpis, yearly_performance

def fixture():
    return pd.DataFrame({"Order ID":["A","B","B"],"Order Date":["2011-01-01","2012-01-01","2012-01-01"],"Sales":[100,200,200],"Profit":[10,-20,-20],"Discount":[0,.3,.3],"Category":["Technology"]*3,"Sub-Category":["Phones"]*3,"Region":["East"]*3,"Segment":["Consumer"]*3,"Customer ID":["C1","C2","C2"],"Product ID":["P1","P2","P2"]})

def test_cleaning_records_duplicates():
    df,summary=clean_data(fixture()); assert summary['exact_duplicates']==1; assert len(df)==2

def test_kpis():
    df,_=clean_data(fixture()); k=kpis(df); assert k['sales']==300; assert k['profit']==-10; assert k['orders']==2

def test_yearly_growth_column():
    df,_=clean_data(fixture()); assert 'YoY Sales Growth' in yearly_performance(df)

"""Clean fictional sales records and produce reproducible tables and charts."""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BASE=Path(__file__).parent

def clean(raw):
    df=raw.copy()
    for col in ['sale_id','product','category','region']:
        df[col]=df[col].astype('string').str.strip().replace('',pd.NA)
    duplicates=int(df.duplicated().sum());df=df.drop_duplicates().copy()
    df['date']=pd.to_datetime(df['date'],format='%Y-%m-%d',errors='coerce')
    for col in ['quantity','unit_price']:df[col]=pd.to_numeric(df[col],errors='coerce')
    invalid=(df['date'].isna()|df['sale_id'].isna()|df['product'].isna()|df['category'].isna()|df['quantity'].isna()|df['unit_price'].isna()|(df['quantity']<=0)|(df['quantity']%1!=0)|(df['unit_price']<0)|~df['quantity'].between(1,1000000)|~df['unit_price'].between(0,1000000)).fillna(True)
    rejected=df.loc[invalid].copy();df=df.loc[~invalid].copy()
    if df['sale_id'].duplicated().any():raise ValueError('Conflicting duplicate sale IDs require manual review.')
    missing_regions=int(df['region'].isna().sum());df['region']=df['region'].fillna('Unknown')
    # Sample prices have at most two decimals. Round at the unit level to cents.
    df['unit_price_cents']=(df['unit_price']*100).round().astype('int64')
    df['revenue_cents']=df['quantity'].astype('int64')*df['unit_price_cents']
    audit={'input_rows':len(raw),'exact_duplicates_removed':duplicates,'invalid_rows_removed':len(rejected),'missing_regions_labelled_unknown':missing_regions,'clean_rows':len(df)}
    return df,rejected,audit

def run():
    output=BASE/'outputs';output.mkdir(exist_ok=True)
    df,rejected,audit=clean(pd.read_csv(BASE/'data'/'sales.csv'))
    if df.empty:raise ValueError('No valid rows remain.')
    df.to_csv(output/'cleaned_sales.csv',index=False);rejected.to_csv(output/'rejected_rows.csv',index=False)
    monthly=df.groupby(df['date'].dt.to_period('M'))['revenue_cents'].sum().sort_index()/100
    products=df.groupby('product')['revenue_cents'].sum().sort_values(ascending=False)/100
    regions=df.groupby('region')['revenue_cents'].sum().sort_values(ascending=False)/100
    for name,series in [('monthly_revenue',monthly),('product_revenue',products),('region_revenue',regions)]:
        series.rename('revenue_rm').to_csv(output/(name+'.csv'))
        fig,ax=plt.subplots(figsize=(8,4.8));series.index=series.index.astype(str)
        if name=='monthly_revenue':ax.plot(series.index,series.values,marker='o',color='#255d83')
        else:ax.bar(series.index,series.values,color='#3c8069')
        ax.set_title(name.replace('_',' ').title()+' — fictional sample');ax.set_ylabel('Revenue (RM)');ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True);fig.tight_layout();fig.savefig(output/(name+'.png'),dpi=160);plt.close(fig)
    audit.update(total_revenue_rm=round(float(df['revenue_cents'].sum()/100),2),units_sold=int(df['quantity'].sum()))
    (output/'quality_report.json').write_text(json.dumps(audit,indent=2))
    (output/'findings.md').write_text(f"# Findings from fictional sample data\n\nInput: {audit['input_rows']} rows. Retained: {len(df)} rows after removing {audit['exact_duplicates_removed']} exact duplicate and {len(rejected)} invalid rows. Missing region values are labelled Unknown.\n\nTotal revenue: RM{audit['total_revenue_rm']:,.2f}. Units sold: {audit['units_sold']}. Highest-revenue product: {products.idxmax()} (RM{products.max():,.2f}). Highest-revenue month: {monthly.idxmax()} (RM{monthly.max():,.2f}).\n\nThese results describe generated data only. Revenue is quantity multiplied by unit price, not profit. No costs, refunds, tax or customer data are included. Higher product revenue may reflect price as well as quantity. Three months of fictional data cannot establish real demand or seasonality.\n")
    print(json.dumps(audit,indent=2))
if __name__=='__main__':run()

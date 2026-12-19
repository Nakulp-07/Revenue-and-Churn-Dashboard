"""Build dashboard input from the four Workora tables. One record per invoice."""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parent
def model():
    def read(name): return pd.read_csv(ROOT/'data'/f'{name}.csv')
    b,c,p,g=map(read,['monthly_bills','customers','plans','cities'])
    assert b.InvoiceID.is_unique and not b.duplicated(['CustomerID','BillMonth']).any()
    c=c.merge(g[['City','Region']],on='City',how='left',validate='many_to_one')
    d=(b.merge(c[['CustomerID','Region','City','ChurnDate']],on='CustomerID',how='left',validate='many_to_one')
       .merge(p[['PlanID','PlanCategory']],on='PlanID',how='left',validate='many_to_one'))
    assert len(d)==len(b) and d[['City','Region','PlanCategory','AmountINR']].notna().all().all()
    d['Left']=d.ChurnDate.str[:7].eq(d.BillMonth).astype(int)
    return d
def payload(d):
    result={}
    for col in ['BillMonth','Region','PlanCategory','City','CustomerID']:
        d[col],labels=pd.factorize(d[col],sort=True)
        if col!='CustomerID':result[col]=labels.tolist()
    result['rows']=d[['BillMonth','Region','PlanCategory','City','CustomerID','AmountINR','Left']].values.tolist()
    return json.dumps(result,separators=(',',':')).replace('</','<\\/')
def render():
    return (ROOT/'template.html').read_text(encoding='utf-8').replace('__DATA__',payload(model()))
if __name__=='__main__':
    (ROOT/'Zephyrlink_Dashboard.html').write_text(render(),encoding='utf-8')

"""Generate reproducible fictional sales, including known quality issues."""
import csv, random
from datetime import date, timedelta
from pathlib import Path

def generate():
    rng=random.Random(42)
    rows=[]
    products={'Notebook':('Stationery',8.5),'Pen Set':('Stationery',12),'Desk Lamp':('Home',45),'Bottle':('Home',25)}
    for i in range(180):
        name=rng.choice(list(products)); category, price=products[name]
        rows.append([f'S{i+1:04}',str(date(2026,1,1)+timedelta(days=rng.randrange(90))),name,category,rng.choice(['Central','North','South']),rng.randint(1,6),price])
    rows.append(rows[0].copy())  # one exact duplicate
    rows.append(['BAD1','2026-02-30','Bottle','Home','North',2,25])
    rows.append(['BAD2','2026-02-01','Bottle','Home','North',-2,25])
    rows.append(['BAD3','2026-02-01','Bottle','Home','North',2,''])
    rows[5][4]=''; rows[8][2]='  Notebook  ';rows[8][3]='Stationery';rows[8][6]=8.5
    target=Path(__file__).parent/'data'/'sales.csv';target.parent.mkdir(exist_ok=True)
    with target.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['sale_id','date','product','category','region','quantity','unit_price']);w.writerows(rows)
    print(f'Generated {len(rows)} fictional rows.')
if __name__=='__main__': generate()

import sys
sys.path.insert(0, '.')
from pathlib import Path
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

def write_results(part, results):
    Path('outputs').mkdir(exist_ok=True)
    content = ''.join(f'{k} = {fmt(v)}\n' for k,v in results.items())
    Path(f'outputs/part_{part}_results.txt').write_text(content)
    print(content)

def cluster_name(s):
    return {'andheri':'Andheri','andheri w':'Andheri','powai':'Powai','thane':'Thane','koramangala':'Koramangala','kormangala':'Koramangala','whitefield':'Whitefield','white field':'Whitefield','hsr':'HSR Layout','hsr layout':'HSR Layout'}[s.strip().lower()]

def category_name(s):
    return s.strip().lower().replace(' and ', ' & ').title()

def hour(ts):
    return int(ts[11:13])

def band(h):
    if h <= 10: return 'Morning'
    if h <= 14: return 'Lunch'
    if h <= 18: return 'Afternoon'
    return 'Evening'

def clean():
    raw = load_csv('data/orders_raw.csv')
    df = drop_exact_duplicates(raw).copy()
    r = dict(raw_rows=len(raw), duplicate_rows=len(raw)-len(df), rows_after_dedupe=len(df), blank_delivery_min=int(df.delivery_min.isna().sum()), impossible_delivery=int((df.delivery_min>90).sum()), impossible_distance=int((df.distance_km>10).sum()), distinct_cluster_spellings_before=count_distinct(df.cluster), distinct_category_spellings_before=count_distinct(df.category))
    df['cluster'] = df.cluster.map(cluster_name)
    df['category'] = df.category.map(category_name)
    r.update(distinct_cluster_after=count_distinct(df.cluster), distinct_category_after=count_distinct(df.category))
    md = df.loc[df.delivery_min<=90,'delivery_min'].median()
    mk = df.loc[df.distance_km<=10,'distance_km'].median()
    r.update(median_valid_delivery=md, median_valid_distance=mk)
    df.loc[df.delivery_min>90,'delivery_min'] = md
    df.loc[df.distance_km>10,'distance_km'] = mk
    df = df.dropna(subset=['delivery_min']).copy()
    df['order_date'] = pd.to_datetime(df.order_ts).dt.normalize()
    df['order_hour'] = df.order_ts.map(hour)
    df['band'] = df.order_hour.map(band)
    df['on_time'] = (df.delivery_min<=10).astype(int)
    df['on_time_strict'] = (df.delivery_min<10).astype(int)
    df['fruits_veg'] = (df.category=='Fruits & Vegetables').astype(int)
    df['evening_peak'] = (df.band=='Evening').astype(int)
    r.update(rows_clean=len(df), distinct_order_dates=count_distinct(df.order_date), orders_mumbai=int((df.city=='Mumbai').sum()), orders_bengaluru=int((df.city=='Bengaluru').sum()), on_time_pct=df.on_time.mean()*100, on_time_pct_strict=df.on_time_strict.mean()*100, mean_delivery_min=df.delivery_min.mean(), median_delivery_min=df.delivery_min.median(), fruits_veg_orders=int(df.fruits_veg.sum()), evening_peak_orders=int(df.evening_peak.sum()))
    return df,r

if __name__ == '__main__':
    raw=load_csv('data/orders_raw.csv')
    fingerprint=f'orders_raw.csv rows = {len(raw)}\nsum of items = {raw["items"].sum()}\nsum of store_id = {raw.store_id.sum()}\n'
    Path('outputs').mkdir(exist_ok=True)
    Path('outputs/fingerprint.txt').write_text(fingerprint)
    print(fingerprint)
    df,r=clean()
    write_results('a',r)

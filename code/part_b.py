import sys
sys.path.insert(0, '.')
import pandas as pd
from helpers import welch_test
from part_a import clean, write_results

def main():
    df,_=clean()
    df['cell']=df.cluster+' | '+df.band
    tables={}
    for key in ['cell','band','category','cluster']:
        g=df.groupby(key)
        t=pd.DataFrame({'orders':g.order_id.count(),'on_time_pct':g.on_time.mean()*100,'mean_delivery_min':g.delivery_min.mean()})
        if key=='cell': t=t[t.orders>=150]
        t=t.sort_values('on_time_pct')
        t.to_csv(f'outputs/part_b_{key}_table.csv',index_label=key,float_format='%.4f')
        tables[key]=t
    t=tables['cell']; r={'cells_with_150_or_more':len(t)}
    for i,k in enumerate(['bottleneck_1','bottleneck_2','bottleneck_3','fourth_lowest_cell']):
        r[k]=t.index[i]; r[k.replace('fourth_lowest_cell','fourth_lowest')+'_on_time_pct']=t.iloc[i].on_time_pct
    for k in ['band','category','cluster']:
        r['lowest_'+k]=tables[k].index[0]; r['lowest_'+k+'_on_time_pct']=tables[k].iloc[0].on_time_pct
    mask=df.cell.isin(t.index[:3]); r['bottleneck_orders']=int(mask.sum())
    for i,(a,b) in enumerate([(df.loc[~mask,'delivery_min'],df.loc[mask,'delivery_min']),(df.loc[df.cluster=='Thane','delivery_min'],df.loc[df.cluster=='Powai','delivery_min'])],1):
        vals=welch_test(a,b)
        for k,v in zip(['mean_a','mean_b','t','df','p_one_tail'],vals): r[f'test{i}_{k}']=v
        r[f'test{i}_reject_h0']=vals[-1]<0.05
    write_results('b',r)
if __name__=='__main__': main()

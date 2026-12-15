import sys
sys.path.insert(0, '.')
from helpers import ols_report
from part_a import clean,write_results

def main():
    df,a=clean()
    predictors=['items','distance_km','evening_peak','fruits_veg','riders_per_open_order']
    corr=df[predictors].corr()
    full,r2,_=ols_report(df[predictors],df.delivery_min)
    r=dict(corr_riders_evening_peak=corr.loc['riders_per_open_order','evening_peak'],corr_items_distance=corr.loc['items','distance_km'],full_model_r2=r2,full_model_coef_evening_peak=full.loc['evening_peak','coef'],full_model_coef_riders=full.loc['riders_per_open_order','coef'])
    predictors=predictors[:-1]
    table,r2,n=ols_report(df[predictors],df.delivery_min)
    table.to_csv('outputs/part_c_regression.csv',index_label='term',float_format='%.4f')
    r.update(model_n=n,model_r2=r2)
    for term in table.index:
        r['coef_'+term]=table.loc[term,'coef']; r['p_'+term]=table.loc[term,'p_value']
    c=table.coef
    fixes={'evening_peak_capacity':c.evening_peak*a['evening_peak_orders'],'fruits_veg_picking':c.fruits_veg*a['fruits_veg_orders'],'shorter_radius_0_5km':c.distance_km*0.5*n}
    for i,(k,v) in enumerate(sorted(fixes.items(),key=lambda x:x[1],reverse=True),1):
        r[f'fix_rank_{i}']=k; r[f'fix_rank_{i}_minutes_saved']=v
    def predict(row):
        return c.intercept+sum(c[k]*row[k] for k in predictors)
    df['prediction']=df.apply(predict,axis=1)
    df['residual']=df.delivery_min-df.prediction
    residual=df.groupby('cluster').residual.mean().sort_values(ascending=False)
    residual.to_csv('outputs/part_c_residual_by_cluster.csv',index_label='cluster',header=True,float_format='%.4f')
    r.update(clusters_flagged_residual_gt_0_5='; '.join(sorted(residual[residual>0.5].index)) or 'none',top_residual_cluster=residual.index[0],top_residual_cluster_mean=residual.iloc[0])
    write_results('c',r)
if __name__=='__main__': main()

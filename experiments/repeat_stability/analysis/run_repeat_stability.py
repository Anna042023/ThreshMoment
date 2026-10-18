#!/usr/bin/env python3
import argparse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

p=argparse.ArgumentParser()
p.add_argument('--input',default='../data/B_phase_map_profile_runs.csv')
p.add_argument('--csv',default='B_repeat_stability.csv')
p.add_argument('--figure',default='B_repeat_stability.pdf')
p.add_argument('--bootstrap',type=int,default=20000)
p.add_argument('--seed',type=int,default=20260928)
a=p.parse_args()
df=pd.read_csv(a.input)
wide=df.pivot_table(index=['threshold_width','window_width','query_id','repeat'],columns='route',values='latency_ms',aggfunc='first').dropna()
wide['ratio']=wide['raw']/wide['state']
rng=np.random.default_rng(a.seed)
rows=[]
for (t,w),g in wide.groupby(level=[0,1]):
    x=g['ratio'].to_numpy(); n=len(x)
    idx=rng.integers(0,n,size=(a.bootstrap,n))
    meds=np.median(x[idx],axis=1)
    rows.append((t,w,n,float(np.median(x)),float(np.quantile(meds,.025)),float(np.quantile(meds,.975)),float((meds>1).mean()),float(np.quantile(x,.1)),float(np.quantile(x,.9))))
out=pd.DataFrame(rows,columns=['threshold_width','window_width','paired_runs','median_ratio','ci_lo','ci_hi','bootstrap_p_state_faster','p10_ratio','p90_ratio'])
out.to_csv(a.csv,index=False)
ts=[300,600,1800,3600]; ws=[300,600,1800,3600,7200,28800]
mat=out.pivot(index='threshold_width',columns='window_width',values='bootstrap_p_state_faster').reindex(ts[::-1],columns=ws)
fig,ax=plt.subplots(figsize=(4.7,3.0),constrained_layout=True)
im=ax.imshow(mat.values,aspect='auto',cmap='Greys',vmin=0,vmax=1)
ax.set_xticks(range(len(ws)),[5,10,30,60,120,480]); ax.set_xlabel('Window width (minutes)')
ax.set_yticks(range(len(ts)),ts[::-1]); ax.set_ylabel('State cell width (s)')
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        v=mat.values[i,j]; ax.text(j,i,f'{100*v:.0f}',ha='center',va='center',fontsize=7,color='white' if v>.7 else 'black')
cb=fig.colorbar(im,ax=ax); cb.set_label('Bootstrap P(raw/state > 1)')
fig.savefig(a.figure,bbox_inches='tight')
print('paired observations',len(wide))
print('CI below parity',int((out.ci_hi<1).sum()),'straddles',int(((out.ci_lo<=1)&(out.ci_hi>=1)).sum()),'CI above parity',int((out.ci_lo>1).sum()))

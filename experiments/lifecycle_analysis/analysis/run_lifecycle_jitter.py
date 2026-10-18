#!/usr/bin/env python3
import pandas as pd, numpy as np
from pathlib import Path
here=Path(__file__).resolve().parent; data=here.parent/'data'
q=pd.read_csv(data/'B_selector_sweep.csv'); m=pd.read_csv(data/'B_state_maintenance.csv')
q['offset']=q['case'].str.extract(r'_O(\d+)').astype(int)
rows=[]
for _,qr in q.iterrows():
  saving=qr.baseline_ms-qr.auto_fused_ms
  for _,mr in m.iterrows():
    overhead=mr.extra_incremental_ms
    be=overhead/saving
    qmin=int(np.floor(be)+1)
    for reuse in [1,2,3,4,8]:
      raw=reuse*qr.baseline_ms; state=overhead+reuse*qr.auto_fused_ms
      rows.append((qr['case'],int(qr.window_seconds),int(qr.offset),int(mr.tick),overhead,reuse,raw,state,int(state<raw),be,qmin))
out=pd.DataFrame(rows,columns=['case','window_seconds','offset','tick','maintenance_overhead_ms','reuse','raw_epoch_ms','state_epoch_ms','state_wins','break_even_cont','minimum_reuse'])
out.to_csv(here/'B_lifecycle_jitter.csv',index=False)
summary=out.groupby('reuse').agg(scenarios=('state_wins','size'),state_win_fraction=('state_wins','mean')).reset_index()
summary.to_csv(here/'B_lifecycle_jitter_summary.csv',index=False)
print(summary.to_string(index=False))

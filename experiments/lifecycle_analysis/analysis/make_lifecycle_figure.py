#!/usr/bin/env python3
import pandas as pd, numpy as np, matplotlib.pyplot as plt
from pathlib import Path
here=Path(__file__).resolve().parent
x=pd.read_csv(here/'B_lifecycle_jitter.csv')
q2=x[x.reuse==2].groupby(['window_seconds','offset']).state_wins.mean().unstack().sort_index()
fig,ax=plt.subplots(figsize=(3.35,2.55))
im=ax.imshow(q2.values,aspect='auto',vmin=0,vmax=1)
ax.set_xticks(range(len(q2.columns)),[str(v) for v in q2.columns],fontsize=7)
ax.set_yticks(range(len(q2.index)),[f'{v/3600:g}' for v in q2.index],fontsize=7)
ax.set_xlabel('Window offset (s)',fontsize=8); ax.set_ylabel('Window length (h)',fontsize=8)
for i in range(q2.shape[0]):
  for j in range(q2.shape[1]): ax.text(j,i,f'{100*q2.iloc[i,j]:.0f}%',ha='center',va='center',fontsize=6.4)
fig.colorbar(im,ax=ax,label='Maintained-route win fraction')
fig.tight_layout(); fig.savefig(here/'B_r72_lifecycle_jitter.pdf',bbox_inches='tight')

"""Recreate the two integral-basis counts in INTEGRAL.md."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from generate import orders,det
names=['ord2_0','ord2_1','ord3_0','lower','cut1','cut2','cut5','ord3_1']
assert det([orders[k][:8] for k in names])==1
values=np.array([[34,14,9],[36,15,11]])
assert list(values.sum(axis=1))==[57,62]
fig,ax=plt.subplots(figsize=(10.5,2.92),facecolor='white')
ax.set_position([.02,.02,.96,.96])
navy='#153650'
colors=[navy,'#00796c','#a34c24']
ax.set(xlim=(-14.3,67.4),ylim=(-.6,2.12))
ax.axis('off')
for idx,(value,label) in enumerate(zip(values,['Rational\nconstants','With √5'])):
 y=1-idx
 ax.text(-14.2,y,label,fontsize=12.5,va='center',weight='semibold',color=navy)
 a=0
 for n,c in zip(value,colors):
  ax.barh(y,n,left=a,color=c,edgecolor='white',height=.61,linewidth=1.8)
  ax.text(a+n/2,y,str(n),ha='center',va='center',color='white',fontsize=14,weight='bold')
  a+=n
 ax.text(a+1.0,y,str(a),fontsize=16,color=navy,weight='bold',va='center')
for x,c,lab in zip([0,23.3,44.6],colors,['Labelled points','Other line points','Orbit limits']):
 ax.scatter(x+0.6,1.81,marker='s',s=102,color=c)
 ax.text(x+2.3,1.81,lab,color=c,va='center',fontsize=12)
fig.savefig(Path(__file__).with_name('basis-counts.png'),dpi=170)

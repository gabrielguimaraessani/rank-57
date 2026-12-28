"""The final residue tests. All inputs come from the nine specified observations."""
from common import *
from residues import test
from three import orbit_columns
from pole import pole_classes
from period5 import both
from motion import split_classes

def check(H,G,B):
 orbit=orbit_columns(H,G)
 poles=pole_classes(H,G)
 splits=split_classes(H,G)
 period=both(H,G)
 selected=[(label,z) for label,z in orbit if label not in ('cut1','cut2','cut3','ord3_1')]
 blocks=selected+poles+splits+period[:1]
 assert [k for k,_ in blocks]==['cut4','cut5','ord3_2','ord4_0','ord4_1','ord4_2','ord6_0',
     'pole0','pole1','pole2','pole3','pole4','pole5','pole6',
     '13_13','46_13','15_15','26_15','25_J','25_R','per5_False']
 # The first 822 columns are the 750 critical variables, 70 marks
 # and two cusp variables. Skip the critical sum (index 822).
 # At each order-five pair the unweighted trace is its divisor sum.
 for J in [[823,832],list(range(823,859))]:
  C=[r[:822]+[r[j] for j in J]+[int(z[i//321][i%321]) for key,z in blocks] for i,r in enumerate(B)]
  A=Mat(C,p)
  assert A.nrows()==2889 and A.ncols()==843+len(J)
  rank=A.rank()
  print('Basis test',A.nrows(),A.ncols(),rank,flush=True)
  assert rank==A.ncols()
 # Separate the conjugate degree-seven divisors using their two
 # distinct golden-ratio cross ratios as weights.
 from check_five import check as norm
 from jets import Jet, column, differentials
 from period5 import ratios, finding, equations
 L=norm(H)
 M,Y,_=diag(H,1,6)
 t=ZERO
 for m,e in L.factor()[1]:
  nd.M=m
  g=finding([ev(h,Y,m) for h in U],m)
  j=L//m
  t=(t-j*nd.inv(j)*g[0]*nd.inv(g[1]))%L
 nd.M=L
 W,Z,T=ratios([Jet(ev(h,Y,L)) for h in U],Jet(t))
 phi=(((1+W)*(Z-1))/((1+Z)*(W-1))).v
 assert (phi*phi-phi-1)%L==0
 vel=differentials(Y,[t],equations)
 weighted=column(H,G,L,Y,[v*phi%L for v in vel])
 D=Mat([r+[weighted[i//321][i%321]] for i,r in enumerate(C)],p)
 assert D.ncols()==880 and D.rank()==880
 print('Constant-field test',D.nrows(),D.ncols(),880,flush=True)
 # Different choice, keeping the ramification divisor and all eleven patterns.
 alt=orbit+poles[:4]+splits[2:]+period[:1]
 D=Mat([r[:823]+[r[823],r[832]]+[int(z[i//321][i%321]) for key,z in alt] for i,r in enumerate(B)],p)
 assert D.ncols()==845 and D.rank()==845
 print('Alternative basis with ramification sum: 845/845.')
 print('PASS. Both bases give 34 + 23 rational classes under the geometric and lifting hypotheses.')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Use ordinary Python with assertions enabled.')
 check(*test())

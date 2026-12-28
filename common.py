"""Shared local coordinates and finite-algebra operations."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root/'rank'),str(root/'rank/period')]
import verify_plane as vp, verify_nodes as nd, verify_sections as vs,refine as rf
from verify_plane import S,u,v,p,row,uni,cv
from verify_nodes import X,ONE,ZERO
from flint import nmod_poly as P,nmod_mat as Mat
from itertools import combinations
import marks
from math import prod
U=list(map(cv,vp.U))
ds=[b-a for a,b in zip(U,U[1:])]
ts=[[S.constant(1),a+b,a*b] for a,b in zip(U,U[1:])]
def ev(f,Y,M):
 co=f.to_dict()
 r=ZERO
 for j in range(f.degrees()[1],-1,-1):
  r=(r*Y+P([int(co.get((i,j),0)) for i in range(f.degrees()[0]+1)],p))%M
 return r
def diag(H,i,j):
 d=U[j]-U[i]
 Y=-uni(d.subs({'v':0}))*pow(int(d.derivative(1)(0,0)),-1,p)
 L=uni(H.compose(u,S.constant(int(Y[0]))+int(Y[1])*u))
 assert L.degree()==56
 L=L*pow(int(L[56]),-1,p)
 us=[uni(t.compose(u,S.constant(int(Y[0]))+int(Y[1])*u)) for t in U]
 rem=[]
 for a,b in combinations(range(8),2):
  if (a,b)==(i,j):continue
  l=us[a]-us[b];cnt=0
  while L%l==0: L=L//l;cnt+=1
  if cnt:rem.append((''+str(a)+str(b),cnt))
 for x in row: assert (L.gcd(X+2*x*Y+x*x)).degree()==0
 # On the lines used for the pole and period-five arguments the
 # removed length must equal exactly the known centre multiplicities.
 if j==i+1 or (i,j)==(1,6):
  assert sum(n for _,n in rem)==sum(t for k,t in rf.centres.items() if (i,j) in k)
 return L*pow(int(L.leading_coefficient()),-1,p),Y,rem

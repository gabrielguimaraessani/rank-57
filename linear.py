"""Nullspace of a matrix over a single residue field."""
from common import *
def basis(A,M,n):
 nd.M=M
 cols=list(range(n)); piv=[]; rows=[]
 for l in A:
  r=[w%M for w in l]
  for j,h in zip(piv,rows):
   if r[j]:r=[(a-b*r[j])%M for a,b in zip(r,h)]
  if any(r):
   k=next(j for j in cols if r[j])
   if r[k].gcd(M)!=1:raise RuntimeError
   si=nd.inv(r[k]);rows.append([a*si%M for a in r]);piv.append(k);cols.remove(k)
   if not cols:break
 out=[]
 for c in cols:
  z=[(ONE if j==c else ZERO) for j in range(n)]
  for i,l in zip(piv[::-1],rows[::-1]):z[i]=-sum(a*b for a,b in zip(l,z))%M
  out.append(z)
 return out
def at(Y,M):
 us=[ev(t,Y,M) for t in U]
 return [[ONE,a+b,a*b%M] for a,b in zip(us,us[1:])],[b-a for a,b in zip(us,us[1:])],us

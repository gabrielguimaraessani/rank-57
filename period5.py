"""A fourteen-point divisor over the line U_1 = U_6."""
from jets import *
def ratios(V,t):
 w=V[1]
 B,C,D,E=[V[j]-w for j in (2,3,4,5)]
 W=(B+C+t*B*C)/(C-B)
 Z=(C+D+t*C*D)/(D-C)
 T=(D+E+t*D*E)/(E-D)
 return W,Z,T
def equations(V,t):
 W,Z,T=ratios(V,t)
 a=(1+W)*(Z-1);b=(1+Z)*(W-1)
 c=(1-Z)*(W-T);d=(1-T)*(W-Z)
 return [V[1]-V[6],a*a-a*b-b*b,a*d-b*c]
def finding(V,M):
 nd.M=M
 V=[Jet(x) for x in V]
 n=5
 A=Mat([[pow(i,h,p) for h in range(n)] for i in range(n)],p).inv().tolist()
 f,g=[],[]
 for i in range(n):
  _,x,y=equations(V,Jet(i));f.append(x.v);g.append(y.v)
 def fit(vals):
  q=[sum(int(a)*b for a,b in zip(r,vals)) for r in A]
  while q and not q[-1]:q.pop()
  return q
 F=fit(f)
 assert len(F)==5 and F[-1].gcd(M)==1
 return nd.gcd(F,fit(g))
def both(H,G):
 out=[]
 for rev in (False,True):
  M,Y,_=diag(H,1,6)
  def orient(V):return V[::-1] if rev else V
  assert M.gcd(M.derivative())==1
  W=orient([ev(t,Y,M) for t in U])
  L=ONE;parts=[]
  assert len(M.factor()[1])>1 and M.degree()==50
  for m,e in M.factor()[1]:
   q=finding(W,m)
   assert len(q) in (1,2)
   if len(q)==1:continue
   y=-q[0]*nd.inv(q[1])%m
   x=orient([Jet(ev(t,Y,m)) for t in U])
   a,b,c=ratios(x,Jet(y))
   z=[-ONE,ONE,a.v,b.v,c.v]
   assert all((v-w).gcd(m)==1 for v,w in combinations(z,2))
   assert all((2+y*(d-W[1])).gcd(m)==1 for j,d in enumerate(W) if j not in (1,6))
   L*=m;parts.append((m,y))
  assert L.degree()==14
  t=ZERO
  for m,r in parts:
   nd.M=m; j=L//m; t=(t+r*j*nd.inv(j))%L
  nd.M=L
  if rev: assert L==original
  else: original=L
  print('Period five, reverse',rev,'degree',L.degree())
  vel=differentials(Y,[t],lambda V,s:equations(orient(V),s))
  out.append(('per5_'+str(rev),column(H,G,L,Y,vel)))
 assert out[0][1]==out[1][1]
 return out

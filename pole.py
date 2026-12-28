"""The seven diagonal divisors with a projective pole."""
from linear import *
def pole_basis(Y,m,i):
 t,d,us=at(Y,m)
 def tt(j,k):
  if j==i:return [d[k]]
  if k==i:return [-d[j]]
  return [(x*d[k]-y*d[j])%m for x,y in zip(t[j],t[k])]
 T={e:tt(*e) for e in vp.edges}
 def rows():
  for deg in (3,4):
   for rel in vp.identities(deg):
    D=deg-sum(i in e for e in rel[0][1])
    o={}
    for w,word in rel:
     line={(0,0):ONE*w}
     for e in word:
      new={}
      for (k,l),a in line.items():
       for (b,c),v in zip(((0,0),(1,0),(0,1)),T[e]):
        h=(k+b,l+c);new[h]=new.get(h,ZERO)+a*v
      line=new
     for h,v in line.items():o[h]=o.get(h,ZERO)+v
    for x,y in vp.triangle(4-D):
     yield [o.get((k-x,l-y),ZERO)%m for k,l in vp.triangle(4)]
 return basis(rows(),m,15)
from jets import *
def pole_classes(H,G):
 out=[]
 for i in range(7):
  M,Y,_=diag(H,i,i+1)
  group=ONE
  assert M.gcd(M.derivative())==1
  parts=[]
  for m,e in M.factor()[1]:
   K=pole_basis(Y,m,i)
   if not K:continue
   assert len(K)==1
   a=K[0]
   nd.M=m
   l=a[1]*nd.inv(a[0])%m
   k=a[5]*nd.inv(a[0])%m
   parts.append((m,k,l));group*=m
  L=group
  k=l=ZERO
  for m,r,s in parts:
   nd.M=m; t=L//m; t=t*nd.inv(t)%L
   k=(k+r*t)%L;l=(l+s*t)%L
  nd.M=L
  assert M.degree()>L.degree()==[25,25,16,12,16,25,25][i]
  t,d,us=at(Y,L)
  assert all((1+2*k*x+l*x*x).gcd(L)==1 for x in us)
  h=[(1+k*a+l*b)%L for _,a,b in t]
  assert all((h[j]*d[r]-h[r]*d[j]).gcd(L)==1 for j,r in combinations(range(7),2))
  def fun(V,b,c):return shifts(*equalities(V,b,c))+[V[i+1]-V[i]]
  vel=differentials(Y,[k,l],fun)
  print('pole',i,'deg',L.degree(),'complement',M.degree()-L.degree(),flush=True)
  out.append(('pole'+str(i),column(H,G,L,Y,vel)))
 return out

"""Weights for the variation matrices, exact arithmetic in the etale branch algebra."""
from flint import nmod_poly as P,nmod_mat as Mat,nmod_mpoly_ctx
import verify_plane as plane,verify_nodes as nd
from verify_sections import position,reflected
from verify_plane import p,row,uni,S,u,v
from verify_nodes import mul,inv,X,ONE,ZERO
from math import comb

def getH():
 return plane.verify()
def vector(f,n):return list(map(int,f.coeffs()))+[0]*(n-f.length())
def critical(H):
 D=uni(H.discriminant(1))
 parts={k:g for g,k in D.factor_squarefree()[1]}
 M=parts[1];nd.M=M
 assert M.degree()==750
 co=H.to_dict()
 F=[P([int(co.get((i,j),0)) for i in range(57)],p) for j in range(57)]
 G=[(i+1)*h for i,h in enumerate(F[1:])]
 K=nd.gcd(F[:],G[:])
 assert len(K)==2 and K[1]==ONE
 Y=-K[0]
 assert not nd.ev(F,Y) and not nd.ev(G,Y)
 Fx=nd.ev([f.derivative() for f in F],Y)
 Fyy=nd.ev([(i+1)*h for i,h in enumerate(G[1:])],Y)
 W=inv(mul(Fx,Fyy))
 print('750 branch values, units checked.')
 return M,Y,W,parts[7]
def pows(Y,d,M):
 yy=[ONE]
 for i in range(d):yy.append((yy[-1]*Y)%M)
 return Mat([vector(yy[j].left_shift(i)%M,M.degree()) for i in range(d+1) for j in range(d+1-i)],p)
d=12
triples=[(i,j,4-i-j) for i,j in plane.triangle(4)]
def matrices(which,ids):
 R=nmod_mpoly_ctx.get(('a','b','c','u','v','t'),p)
 a,b,c,u,v,t=R.gens()
 def U(i):
    l,r=row[i:i+2]
    h=pow(r-l,-1,p)
    w=h*(u+(l+r)*v+l*r)
    if which==i:return w+t*h*(v+r+w)
    if which==i+1:return w+t*h*(v+l-w)
    return w
 vec=[]
 E=plane.equations([U(i) for i in range(8)],a,b,c)
 for j in range(max(ids)+1):
    f,_=next(E)
    if j not in ids:continue
    co=f.to_dict()
    for B in triples:
        vec.append([int(co.get(B+(i,k,int(which>=0)),0)) for i in range(d+1) for k in range(d+1-i)])
 out=Mat(vec,p)*values
 data=out.tolist();return [[P([int(z) for z in r],p) for r in data[i:i+15]] for i in range(0,225,15)]
def kernels(A):
 n=len(A)
 a=[r[:]+[ONE if i==j else ZERO for j in range(n)] for i,r in enumerate(A)]
 cols=set(range(n));pivs=[]
 for i in range(n-1):
    j,k=next((j,k) for j in range(i,n) for k in sorted(cols) if a[j][k].gcd(nd.M)==1)
    cols.remove(k);pivs.append(k)
    a[i],a[j]=a[j],a[i]
    w=inv(a[i][k]);a[i]=[mul(w,r) for r in a[i]]
    for j in range(n):
        if j!=i and a[j][k]:
            a[j]=[r-mul(a[j][k],s) for r,s in zip(a[j],a[i])]
 assert not any(a[-1][:n])
 L=a[-1][n:]; k=cols.pop()
 R=[ONE]*n
 for i,t in enumerate(pivs):R[t]=-a[i][k]
 assert all(not sum(mul(w,v) for w,v in zip(r,R)) for r in A)
 assert all(not sum(mul(w,v) for w,v in zip(L,r)) for r in zip(*A))
 return L,R
def pair(B,L,R):
 return sum(mul(x,sum(mul(u,v) for u,v in zip(r,R))) for x,r in zip(L,B))
def rates(Y,M):
 global values
 values=pows(Y,d,M)
 ids=plane.MINORS[0]
 A=matrices(-1,ids)
 L,R=kernels(A)
 print('Kernel pair constructed')
 vals=values.tolist()
 def diff(var):
    a=[]
    for i in range(d+1):
        for j in range(d+1-i):
            h=i if var==0 else j
            k=i-(var==0);l=j-(var==1)
            a.append([0]*M.degree() if not h else [(int(z)*h)%p for z in vals[k*(d+1)-k*(k-1)//2+l]])
    return Mat(a,p)
 values=diff(0)
 du=pair(matrices(-1,ids),L,R)
 print('du nonunits',du.gcd(M).degree())
 values=diff(1);dv=pair(matrices(-1,ids),L,R)
 assert not dv
 values=Mat(vals,p)
 return [-mul(pair(matrices(i,ids),L,R),inv(du)) for i in range(9)]

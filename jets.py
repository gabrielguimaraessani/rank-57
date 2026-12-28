"""First order arithmetic in a squarefree algebra, for implicit differentiation."""
from common import *
from three import det
class Jet:
 def __init__(self,v,d=0):
    self.v=(ONE*v)%nd.M; self.d=(ONE*d)%nd.M
 def __add__(self,b):
    if not isinstance(b,Jet):b=Jet(b)
    return Jet(self.v+b.v,self.d+b.d)
 __radd__=__add__
 def __neg__(self):return Jet(-self.v,-self.d)
 def __sub__(self,b):return self+(-b)
 def __rsub__(self,b):return -self+b
 def __mul__(self,b):
    if not isinstance(b,Jet):b=Jet(b)
    return Jet(self.v*b.v,self.d*b.v+self.v*b.d)
 __rmul__=__mul__
 def __truediv__(self,b):
    if not isinstance(b,Jet):b=Jet(b)
    r=nd.inv(b.v)
    return Jet(self.v*r,(self.d-self.v*b.d*r)*r)
 def __rtruediv__(self,b):return Jet(b)/self
def differentials(Y,params,fun):
    n=2+len(params)
    A=[]
    for i in range(n+9):
        z=[Jet(t,int(j==i)) for j,t in enumerate([X,Y]+list(params)+row)]
        a,b=z[:2];r=z[n:]
        V=[(a+(x+y)*b+x*y)/(y-x) for x,y in zip(r,r[1:])]
        eq=fun(V,*z[2:n])
        assert len(eq)==n and not any(h.v for h in eq)
        A.append([h.d for h in eq])
    w=nd.inv(det(A[:n]))
    return [(-det([r]+A[1:n])*w)%nd.M for r in A[n:]]
def column(H,G,M,Y,motion):
    assert not ev(H,Y,M) and M.gcd(M.derivative())==1
    nd.M=M
    F=nd.inv(ev(H.derivative(1),Y,M))
    E=marks.evaluation(G,M,Y)
    return [[int(x) for x in (E*marks.hankel(r*F%M,M)).transpose().tolist()[0]] for r in motion]
def equalities(V,k,l):
    return [1+k*(x+y)+l*x*y for x,y in zip(V,V[1:])],[y-x for x,y in zip(V,V[1:])]
def shifts(h,d):
    def D(i,j):return h[i]*d[j]-h[j]*d[i]
    return [D(0,2)*D(1,j)*D(1,j+1)*D(2,3)-D(0,j)*D(1,2)*D(1,3)*D(2,j+1) for j in range(3,6)]

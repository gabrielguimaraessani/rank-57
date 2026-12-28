"""Differentiate the additional nonadjacent diagonal divisors."""
from jets import *
def forms(V,code):
 if code=='13':
    a,b,c=[x-V[1] for x in V[5:]]
    return a*(c-b)-c*(b-a)
 if code=='15':
    B,C,D,E,F=[V[i]-V[1] for i in (2,3,4,6,7)]
    Q=B*C*(F-E)-E*F*(C-B)
    P0=(E+F)*(C-B)-(B+C)*(F-E)
    S0=B*C*(E+F)-E*F*(B+C)
    T=Q*(C+D)+P0*C*D
    return (Q-3*S0)*(D-C)*Q+(3*Q-S0)*T
 A,B,C,D,E,F=[V[i]-V[2] for i in (0,1,3,4,6,7)]
 if code=='J':return (B-A)*C*D*E*F-2*(D-C)*A*B*E*F+(F-E)*A*B*C*D
 if code=='R':return (D-B)*F*C*(E-A)-(F-B)*D*E*(C-A)
 raise ValueError(code)
def split_classes(H,G):
 out=[]
 for code,i,j,deg in [('13',1,3,2),('15',1,5,7),('J',2,5,5),('R',2,5,4)]:
  for rev in ([False,True] if i==1 else [False]):
   def orient(V):return V[::-1] if rev else V
   a,b=(7-j,7-i) if rev else (i,j)
   M,Y,_=diag(H,a,b)
   W=orient([uni(t.compose(u,S.constant(int(Y[0]))+int(Y[1])*u)) for t in U])
   L=forms(W,code)
   assert L.degree()==deg and M%L==0
   if code!="J":assert (M//L).gcd(L)==1
   if code=='J':assert M%(L*L)==0
   L=L*pow(int(L[deg]),-1,p)
   nd.M=L
   def fun(V):
    V=orient(V)
    return [V[i]-V[j],forms(V,code)]
   vel=differentials(Y,[],fun)
   label=str(a)+str(b)+'_'+code
   print(label,deg,flush=True)
   out.append((label,column(H,G,L,Y,vel)))
 return out

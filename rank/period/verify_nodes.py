"""Verify 1,038 regular double lifts and two sets of nine fifth-root limits.
Every base-algebra unit is detected by gcd. The only external input
is the independently reproducible plane verifier next to this file.
"""
from verify_plane import p, row, edges, identities, combinations, uni, verify
from flint import nmod_poly as P

# Low-to-high polynomial coefficients for the two selected degree-nine divisors.
FIFTH = [P(coeffs,p) for coeffs in (
    [50521, 81092, 28820, 6608, 18358, 61344, 10410, 78059, 94175, 1],
    [72796, 96049, 45907, 81732, 39193, 57643, 28993, 72416, 91755, 1])]
X=P([0,1],p);ZERO=P([],p);ONE=P([1],p)
def inv(x):
    h,a,b=x.xgcd(M)
    if h.degree()!=0:raise ValueError(h.degree(),M.degree(),str(h)[:45])
    return a%M
def mul(x,y):return (x*y)%M
def ev(F,Y):
    z=ZERO
    for a in reversed(F):z=mul(z,Y)+a
    return z
def gcd(F,G):
    while len(G):
        y=inv(G[-1]);G=[mul(y,t) for t in G]
        while len(F)>=len(G):
            v=F.pop()
            for i,g in enumerate(G[:-1]):F[len(F)-len(G)+1+i]-=mul(v,g)
        while F and not F[-1]:F.pop()
        F,G=G,F
    return F

def data(H):
    global M
    D=uni(H.discriminant(1))
    M=next(g for g,e in D.factor_squarefree()[1] if e==2)
    print('degrees',[(f.degree(),k) for f,k in M.factor()[1]])
    co=H.to_dict()
    F=[P([int(co.get((i,j),0)) for i in range(57)],p) for j in range(57)]
    G=[(i+1)*h for i,h in enumerate(F[1:])]
    K=gcd(F[:],G[:])
    assert len(K)==2 and K[1]==ONE
    Y=-K[0]
    H1=[f.derivative() for f in F]
    assert not ev(F,Y) and not ev(G,Y)
    assert not ev(H1,Y)
    assert (ev([f.derivative() for f in H1],Y)*ev([(i+1)*g for i,g in enumerate(G[1:])],Y)-ev([g.derivative() for g in G],Y)**2).gcd(M)==1
    yl=[mul(X,inv((X+(a+b)*Y+a*b)*pow(b-a,-1,p)-Y)) for a,b in zip(row,row[1:])]

    # Distinct projected singularities. Remove two triple coincidences and
    # reserve two degree-nine factors for the separate orbit-limit proof.
    assert M.degree()==1058 and M.gcd(M.derivative())==1
    triples=(X+49856)*(X+38852)
    assert (yl[1]-yl[2]).gcd(M)==X+49856 and (yl[1]-yl[4]).gcd(M)==X+49856
    assert (yl[3]-yl[5]).gcd(M)==X+38852 and (yl[3]-yl[6]).gcd(M)==X+38852
    for i,j in combinations(range(8),2):
        assert (yl[i]-yl[j]).gcd(M//triples)==1
    assert all(f.degree()==9 for f in FIFTH)
    cut=triples*FIFTH[0]*FIFTH[1]
    assert M%cut==0
    print("All 1058 double-discriminant roots are ordinary nodes in reduction.")
    return M//cut,Y,yl

# Compute linear relations on 1,A,B,...,B^3. These merely find the
# candidate second axes. Subsequent steps verify them directly.
def cubics():
    n=[b-a for a,b in zip(yl,yl[1:])]
    den=[[ONE,a,mul(a,b)] for a,b in zip(yl,yl[1:])]
    L={(i,j):[mul(a,n[j])-mul(b,n[i]) for a,b in zip(den[i],den[j])] for i,j in edges}
    mon=[(i,j) for i in range(4) for j in range(4-i)]
    pos=[(0,0),(1,0),(0,1)]
    rows=[]
    for rel in identities(3):
        h={m:ZERO for m in mon}
        for coeff,word in rel:
            f={(0,0):ONE*coeff}
            for e in word:
                q={}
                for (i,j),xv in f.items():
                    for (a,b),yv in zip(pos,L[e]):
                        place=(i+a,j+b)
                        q[place]=q.get(place,ZERO)+mul(xv,yv)
                f=q
            for m,z in f.items():h[m]+=z
        rows.append(h)
    return rows,mon

def elimin(rows,mon):
    others=[t for t in mon if t not in ((0,0),(1,0))]
    H=[[r.get(c,ZERO) for c in others+[(0,0),(1,0)]] for r in rows]
    for i in range(len(others)):
        j=next((j for j in range(i,len(H)) if H[j][i].gcd(M)==1),None)
        if j is None:
            print('stuck',i,'gcd degrees',[h[i].gcd(M).degree() for h in H[i:]])
            return
        H[i],H[j]=H[j],H[i]
        q=inv(H[i][i])
        H[i]=[mul(z,q) for z in H[i]]
        for j,r in enumerate(H):
            if i!=j and r[i]:
                H[j]=[u-mul(r[i],v) for u,v in zip(r,H[i])]
    assert all(not any(h) for h in H[len(others):])
    return {m:[-H[i][-2],-H[i][-1]] for i,m in enumerate(others)}
def axes():

    rows,mon=cubics()
    rep=elimin(rows,mon)
    return rep

# Coordinates x+y*A in the quadratic algebra A^2=rr+ss*A. The fifth-root
# check uses only scalars, with y=0 throughout.
class Q:
    def __init__(self,x=0,y=0):
        self.x=(x*ONE)%M
        self.y=(y*ONE)%M
    def __add__(self,r):
        if not isinstance(r,Q):r=Q(r)
        return Q(self.x+r.x,self.y+r.y)
    __radd__=__add__
    def __neg__(self):return Q(-self.x,-self.y)
    def __sub__(self,r):return self+(-r)
    def __rsub__(self,r):return r+(-self)
    def __mul__(self,r):
        if not isinstance(r,Q):r=Q(r)
        a,b=self.x,self.y;c,d=r.x,r.y
        u=mul(b,d)
        return Q(mul(a,c)+mul(u,rr),mul(a,d)+mul(b,c)+mul(u,ss))
    __rmul__=__mul__
    def norm(self):return (mul(self.x,self.x+mul(ss,self.y))-mul(rr,mul(self.y,self.y)))%M
    def inverse(self):
        t=inv(self.norm())
        return Q(mul(t,self.x+mul(ss,self.y)),-mul(t,self.y))
    def __truediv__(self,r):
        if not isinstance(r,Q):r=Q(r)
        return self*r.inverse()
    def __rtruediv__(self,r):return self.inverse()*r
    def __bool__(self):return bool(self.x or self.y)
    def __eq__(self,r):return not(self-r)
    def unit(self):return self.norm().gcd(M)==1
    def report(self,tag):
        f=self.norm().gcd(M)
        assert not f.degree(),tag

def det3(cols):
    a,b,c=cols
    return sum((a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3)),Q())
def operate(A,B,u,v,tag):
    d=1+A*u+B*u*v
    d.report(tag+' denominator')
    z=(v-u)/d
    for k,vv in enumerate([u,v,z]):(1+A*vv+B*vv*vv).report(tag+' root '+str(k))
    (1-B*u*z).report(tag+' inverse')
    return z
def check():
    global rr,ss
    rep=axes()
    rr,ss=rep[2,0]
    assert (4*rr+ss*ss).gcd(M)==1
    A=Q(0,1);B=Q(*rep[0,1])
    A.report('A');B.report('B')
    x=list(map(Q,row))
    A1=2*Q(Y)/Q(X);B1=1/Q(X)
    y=[operate(A1,B1,u,v,'y'+str(i)) for i,(u,v) in enumerate(zip(x,x[1:]))]
    assert all(g==Q(t) for g,t in zip(y,yl))
    z=[operate(A,B,u,v,'z'+str(i)) for i,(u,v) in enumerate(zip(y,y[1:]))]
    for i,j in combinations(range(len(z)),2):
        (z[i]-z[j]).report('repeat '+str(i)+','+str(j))
    columns=[[Q(1)]*3,z[:3],[a*b for a,b in zip(z[:3],z[1:4])]]
    rhs=[b-a for a,b in zip(z[:3],z[1:4])]
    d=det3(columns);d.report('last rank')
    C,H,L=[det3(columns[:j]+[rhs]+columns[j+1:])/d for j in range(3)]
    C.report('C')
    a3,b3=H/C,L/C
    for i,(u,v) in enumerate(zip(z,z[1:])):assert operate(a3,b3,u,v,'C'+str(i))==C
    zn=(z[-1]+C+a3*z[-1]*C)/(1-b3*z[-1]*C)
    yn=(y[-1]+zn+A*y[-1]*zn)/(1-B*y[-1]*zn)
    xn=(x[-1]+yn+A1*x[-1]*yn)/(1-B1*x[-1]*yn)
    assert xn.y.gcd(M)==1
    return A1,B1,A,B,x,y,z

# Differentiate in A1,B1,A2,B2 at fixed raw observations.
def grad(A1,B1,A,B,x,y,z):
    out=[]
    for j in range(4):
        dy=[-u*w*(v if j==1 else 1)/(1+A1*u+B1*u*v) if j<2 else Q(0) for u,v,w in zip(x,x[1:],y)]
        dz=[(dv-du-w*(A*du+B*(u*dv+v*du)+(u if j==2 else u*v if j==3 else 0)))/(1+A*u+B*u*v)
            for u,v,w,du,dv in zip(y,y[1:],z,dy,dy[1:])]
        out.append(dz)
    return out
def cubgrad(z,dz):
    def gradpiece(i,w):
        terms=[z[i+a]-z[i+b] for a,b in w]
        slopes=[dz[i+a]-dz[i+b] for a,b in w]
        return sum([slopes[j]*terms[(j+1)%3]*terms[(j+2)%3] for j in range(3)])
    return [gradpiece(i,[(0,2),(1,4),(2,3)])-gradpiece(i,[(2,4),(0,3),(1,2)]) for i in range(3)]
def good():
    d=check()
    z=d[-1]
    n=[cubgrad(z,t) for t in grad(*d)]
    f,g=[det3([n[i],n[2],n[3]]) for i in (0,1)]
    assert M.gcd(f.x*g.y-f.y*g.x)==1
    print(M.degree(),'pairs of transverse regular branches with distinct predictions.')
def det4(c):
    return sum([(-1)**j*c[0][j]*det3([v[:j]+v[j+1:] for v in c[1:]]) for j in range(4)])

def fifth(Yall):
    global M,Y,rr,ss
    for reverse in (False,True):
        M=FIFTH[int(reverse)]
        Y=Yall%M
        rr=ss=ZERO
        x=list(map(Q,row))
        A1=2*Q(Y)/Q(X);B1=1/Q(X)
        y=[operate(A1,B1,u,v,'y'+str(i)) for i,(u,v) in enumerate(zip(x,x[1:]))]
        y2=y[::-1] if reverse else y
        drev=Q(-1 if reverse else 1)
        d=[(b-a)*drev for a,b in zip(y2,y2[1:])]
        c=[(a,b) for a,b in zip(y,y[1:])]
        if reverse:c=c[::-1]
        t=[(Q(1),u,u*v) for u,v in c]
        v,w=[[d[i]*t[0][j]-d[0]*t[i][j] for j in range(3)] for i in [2,3]]
        Z=v[1]*w[2]-v[2]*w[1]
        A=(v[2]*w[0]-v[0]*w[2])/Z
        B=(v[0]*w[1]-v[1]*w[0])/Z
        z=[operate(A,B,u,v,'z'+str(i)) for i,(u,v) in enumerate(zip(y,y[1:]))]
        g=grad(A1,B1,A,B,x,y,z)
        if reverse:z=z[::-1];g=[v[::-1] for v in g]
        assert all(z[i]==z[0] for i in [2,3,4,5])
        assert all((z[i]-z[j]).unit() for i,j in combinations([0,1,6],2))
        h=[[v[i]-v[0] for i in range(2,6)] for v in g]

        assert det4(h).unit()
        tangents=[[Q(1),Q(1),Q(),Q()],[Q(),Q(-1),Q(1),Q()]]
        assert det4(h[2:]+tangents).unit()
        print(M.degree(),'transverse pairs at a fifth-root limit, reversed =',reverse)

def verify_nodes(H):
    global M,Y,yl
    M,Yall,all_y=data(H)
    assert M.degree()==1038
    Y=Yall%M
    yl=[t%M for t in all_y]
    good()
    fifth(Yall)
    print("Verified 1056 transverse lifts. The two triple coincidences are excluded.")

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    verify_nodes(verify())

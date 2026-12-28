"""Exact classes from three-label orbit degenerations. Run with assertions."""
from common import *
from flint import fmpz_mpoly_ctx

def det(rs):
    if len(rs)==1:return rs[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rs[1:]]) for i,x in enumerate(rs[0]) if x)

def patterns():
    for i in range(1,6):yield 'cut'+str(i), [list(range(i)),list(range(i+1,7))]
    for d in (3,4,6):
        for c in range(d):
            cl=[j for j in range(7) if j%d==c]
            if len(cl)==2:
                yield f'ord{d}_{c}', [[j for j in range(7) if j not in cl]]

def minors(group,V):
    group=[t for t in group if len(t)>1]
    h=[]
    for j,t in enumerate(group):
        for i in t:
            x,y=V[i:i+2]
            h.append([1,x+y,x*y]+[x-y if k==j else 0 for k in range(len(group))])
    assert len(h)==len(h[0])+1
    return [det(h[:i]+h[i+1:]) for i in range(len(h))]

def commonus(D):
    A=sum(i*f for i,f in enumerate(D))
    C=None
    for f in D:
        r=uni(A.resultant(f,1))
        if r:C=r if not C else C.gcd(r)
    return C

def vpoly(f):
    n=f.total_degree()
    co=f.to_dict()
    return [P([int(co.get((i,j),0)) for i in range(n+1)],p) for j in range(f.degrees()[1]+1)]
def commonv(M,D):
    nd.M=M
    def mod(f):
        g=[c%M for c in vpoly(f)]
        while g and not g[-1]:g.pop()
        return g
    h=mod(D[0])
    for f in D[1:]:h=nd.gcd(h,mod(f))
    assert len(h)==2
    return -h[0]*nd.inv(h[1])%M
def classified(name,group):
    D=minors(group,U)
    n=11 if len(D)==5 else 16
    assert all(g.total_degree()==len(D)-1 for g in D)
    M=commonus(D)
    assert M.degree()==n and M.gcd(M.derivative())==1
    Y=ZERO
    for m,_ in M.factor()[1]:
        r=M//m
        Y=(Y+commonv(m,D)*r*nd.inv(r))%M
    assert all(not ev(f,Y,M) for f in D)
    V=[ev(g,Y,M) for g in U]
    remove=ONE
    T=fmpz_mpoly_ctx.get(tuple('V'+str(j) for j in range(8)))
    for m,k in M.factor()[1]:
        pairs=[(i,j) for i,j in combinations(range(8),2) if not (V[i]-V[j])%m]
        if not pairs:continue
        remove*=m
        if len(pairs)==3:
            assert m.degree()==1
            ids=sorted(set(sum((list(pair) for pair in pairs),[])))
            assert len(ids)==3
            # Check the coincidence ranks over the integers on the abstract triple.
            VV=list(T.gens())
            a,b,c=ids
            VV[b]=VV[c]=VV[a]
            assert not any(minors(group,VV))
            f,g=U[a]-U[b],U[a]-U[c]
            assert (f.derivative(0)*g.derivative(1)-f.derivative(1)*g.derivative(0))(0,0)
        else:
            assert m.degree()==2 and name in ('cut2','cut4')
            VV=V if name=='cut2' else V[::-1]
            assert not (VV[4]-VV[6])%m
            a,b,c=[(x-VV[4])%m for x in VV[:3]]
            assert not (a*(c-b)-c*(b-a))%m
            # Restriction of the extra quadratic to the line V4=V6.
            WW=U if name=='cut2' else U[::-1]
            f=WW[4]-WW[6]
            a,b,c=[x-WW[4] for x in WW[:3]]
            assert uni((a*(c-b)-c*(b-a)).resultant(f,1)).degree()==2
    M=M//remove
    assert all((V[i]-V[j]).gcd(M)==1 for i,j in combinations(range(8),2))
    assert all((X+2*x*Y+x*x).gcd(M)==1 for x in row)
    return M,Y%M

def motion(M,Y,group):
    nd.M=M
    V=[ev(g,Y,M) for g in U]
    d=[(y-x)%M for x,y in zip(V,V[1:])]
    t=[(ONE,x+y,x*y%M) for x,y in zip(V,V[1:])]
    eq=[(T[0],i) for T in group for i in T[1:]]
    rel=[[a*d[j]-b*d[i] for a,b in zip(t[i],t[j])] for i,j in eq]
    for (w,y,z),(s,u,v) in combinations(rel,2):
        de=(y*v-u*z)%M
        if de.gcd(M)==1:break
    inv=nd.inv(de)
    k=(s*z-w*v)*inv%M
    l=(w*u-y*s)*inv%M
    assert all((1+2*k*x+l*x*x).gcd(M)==1 for x in V)
    Z=[(1+k*b+l*c)*nd.inv(e)%M for e,(a,b,c) in zip(d,t)]
    for i,j in combinations(range(7),2):
        if any(i in T and j in T for T in group):assert Z[i]==Z[j]
        else:assert (Z[i]-Z[j]).gcd(M)==1
    def derivative(j):
        def dv(i):
            x,y=row[i:i+2]
            val=[ONE,ONE*(x+y),ZERO,ZERO][j] if j<4 else Y+y+V[i] if j-4==i else Y+x-V[i] if j-4==i+1 else ZERO
            return val*pow(y-x,-1,p)%M
        W=[dv(i) for i in range(8)]
        D=[]
        for i,(x,y,a,b) in enumerate(zip(V,V[1:],W,W[1:])):
            numer=k*(a+b)+l*(x*b+y*a)-Z[i]*(b-a)
            if j==2:numer+=x+y
            if j==3:numer+=x*y
            D.append(numer*nd.inv(d[i])%M)
        return [D[a]-D[b] for a,b in eq]
    rows=[derivative(j) for j in range(13)]
    inv=nd.inv(det(rows[:4])%M)
    return [-det([r]+rows[1:4])*inv%M for r in rows[4:]]

def orbit_columns(H,G):
    out=[]
    for name,group in patterns():
        M,Y=classified(name,group)
        V=motion(M,Y,group)
        assert not ev(H,Y,M)
        nd.M=M
        inv=nd.inv(ev(H.derivative(1),Y,M))
        E=marks.evaluation(G,M,Y)
        cols=[[int(x) for x in (E*marks.hankel(r*inv%M,M)).transpose().tolist()[0]] for r in V]
        print(name,'smooth orbit sum, degree',M.degree(),flush=True)
        out.append((name,cols))
    return out
if __name__=='__main__':
    for name,group in patterns():
        M,Y=classified(name,group)
        V=motion(M,Y,group)
        print(name,'smooth orbit sum, degree',M.degree(),flush=True)

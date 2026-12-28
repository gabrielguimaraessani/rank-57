"""Three repeated-value divisors on nonadjacent lines; run with assertions."""
from common import *
from refine import extra,coarsen,possible

def line25(w):
    A,B,C,D,E,F=[w[i]-w[2] for i in (0,1,3,4,6,7)]
    J=(B-A)*C*D*E*F-2*(D-C)*A*B*E*F+(F-E)*A*B*C*D
    R=(D-B)*F*C*(E-A)-(F-B)*D*E*(C-A)
    return J,R

def line15(w):
    B,C,D,E,F=[w[i]-w[1] for i in (2,3,4,6,7)]
    Q=B*C*(F-E)-E*F*(C-B)
    N=(E+F)*(C-B)-(B+C)*(F-E)
    A=B*C*(E+F)-E*F*(B+C)
    T=Q*(C+D)+N*C*D
    return (Q-3*A)*(D-C)*Q+(3*Q-A)*T

def line(W,i,j):
    uv=list(map(cv,W))
    d=uv[i]-uv[j]
    l=-d.subs({'v':0})*pow(int(d.derivative(1)(0,0)),-1,p)
    w=[uni(h.compose(u,l)) for h in uv]
    assert w[i]==w[j]
    return w,l

def deg(f):
    return tuple(sorted(g.degree() for g,e in f.factor()[1] for _ in range(e)))

def check(r):
    W=vp.getU(r)
    H=vs.compute(W)
    fs=rf.factors(H,r)
    def restrict(i,j):
        w,l=line(W,i,j)
        L=uni(H.compose(u,l))
        for support,m in rf.centres.items():
            if (i,j) in support:
                a,b=next(e for e in support if e!=(i,j))
                L,rem=divmod(L,(w[a]-w[b])**m)
                assert not rem
        assert deg(L)==fs[i,j]
        return w,L,l
    w,L,l=restrict(2,5)
    J,R=line25(w)
    assert J.degree()==5 and R.degree()==4
    T,rem=divmod(L,J**2*R)
    assert not rem and T.degree()==40
    if r==row:
        F=J*R*T
        assert F.gcd(F.derivative()).degree()==0
        assert F.gcd(uni(H.derivative(1).compose(u,l))).degree()==0
        for i,j in combinations(range(8),2):
            if (i,j)!=(2,5): assert F.gcd(w[i]-w[j]).degree()==0
    result=[deg(J),deg(R),deg(T)]
    for i,j in [(1,5),(2,6)]:
        w,L,l=restrict(i,j)
        A=line15(w if i==1 else w[::-1])
        T,rem=divmod(L,A)
        assert not rem and A.degree()==7 and T.degree()==42
        if r==row:
            assert L.gcd(L.derivative()).degree()==0
            assert A.gcd(uni(H.derivative(1).compose(u,l))).degree()==0
            for a,b in combinations(range(8),2):
                if (a,b)!=(i,j): assert A.gcd(w[a]-w[b]).degree()==0
        result.extend([deg(A),deg(T)])
    print('row',r,'profiles',result,flush=True)
    return result

def common_parts(lists):
    return sorted(t for t in coarsen(min(lists,key=len)) if all(possible(x,t) for x in lists))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    from flint import fmpz_mpoly_ctx
    ring=fmpz_mpoly_ctx.get(('B','C','D','E','F'))
    B,C,D,E,F=ring.gens()
    S0=line15([0,0,B,C,D,0,E,F])
    assert S0.total_degree()==7 and S0.degrees()[2]==1
    assert S0.gcd(S0.derivative(2)).total_degree()==0
    print('Septic primitive as a linear polynomial in D.')
    # A fourth row tests the septic only.
    aux=deg(line15(line(vp.getU(extra[5]),1,5)[0]))
    print('Auxiliary row',extra[5],'septic',aux)
    assert aux==(7,)
    vals=list(map(check,[row,extra[4],extra[6]]))
    allchecks=[common_parts([a[i] for a in vals for i in inds]+([aux] if inds==(3,5) else [])) for inds in [(0,),(1,),(2,),(3,5),(4,6)]]
    print('Coarsenings for J, R, residual 25, septic, residual 15',allchecks)
    assert allchecks==[[(5,)],[(4,)],[(40,)],[(7,)],[(1,41),(42,)]]
    print('PASS. The degree-five contact on 25 counts once. Upper bound m = 76.')

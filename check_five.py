"""Independent norm identity for the fourteen-point period-five locus."""
from common import *
from flint import fmpz_mpoly_ctx

def septics():
    ring=fmpz_mpoly_ctx.get(('b','c','d','e','phi'))
    b,c,d,e,f=ring.gens()
    l=b+d-c-e-2*f*(c-d)
    q=b*d-c*e-f*(c*c-d*d)
    g=(b*l-q)*(d*l-q)-f*(c*l-q)**2
    assert not g%(c-d)
    j=g/(c-d)
    # Lower powers using phi^2 = phi+1. The resulting coefficients are integers.
    a=ring.constant(0)
    h=ring.constant(0)
    for mon,val in j.terms():
        i=mon[-1]
        s,t=1,0
        for _ in range(i):s,t=t,s+t
        assert sum(mon[:4])==3
        z=ring.from_dict({mon[:4]+(0,):int(val)})
        a+=s*z
        h+=t*z
    assert not (j-a-f*h)%(f*f-f-1)
    assert (a+f*h).degrees()==(2,3,3,2,1)
    def clear(poly):
        coeff={}
        for mon,val in poly.terms():
            i=tuple(u-v for u,v in zip((2,3,3,2),mon))
            assert min(i)>=0 and sum(i)==7
            coeff[i]=int(val)
        return coeff
    return clear(a),clear(h)

def check(H):
    from period5 import finding
    M,Y,_=diag(H,1,6)
    assert M.degree()==50 and M.gcd(M.derivative())==1
    a,h=septics()
    for rev in (False,True):
        V=[uni(t.compose(u,S.constant(int(Y[0]))+int(Y[1])*u)) for t in U]
        if rev:V.reverse()
        vals=[w-V[1] for w in V[2:6]]
        def apply(coeff):
            return sum(v*prod(x**i for x,i in zip(vals,key)) for key,v in coeff.items())
        A,B=apply(a),apply(h)
        L=A*A+A*B-B*B
        assert L.degree()==14
        L=L*pow(int(L[14]),-1,p)
        assert not M%L and L.gcd(L.derivative())==1
        assert L.gcd(ev(H.derivative(1),Y,L))==1
        T=ONE
        for m,e in M.factor()[1]:
            assert e==1
            g=finding([v%m for v in V],m)
            assert len(g) in (1,2)
            if len(g)==2:T*=m
        assert T==L
        if rev:assert L==first
        else:first=L
        print('Norm agrees with the period-five system. Reverse',rev,'degree',L.degree())
    return first

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    print('Monic norm:',check(vs.compute(vp.U)))

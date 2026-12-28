"""Fixed-root witnesses. Combine with the irreducible factors in arith/verify_orbits.py."""
from common import p,row,vp,vs

def fixed(H,W,label,want):
    x,y,f=vs.tangent(H,W,label)
    assert f.degree()==sum(want) and f.gcd(f.derivative()).degree()==0
    profile=sorted(m.degree() for m,k in f.factor()[1] for _ in range(k))
    assert profile==want
    if label=='135':profile.remove(1)
    assert 1 in profile
    print(label, 'centre', (x,y), 'degrees',want,'test orbit',profile)

def check_labels(H):
    assert p==100003
    W=vp.getU(row)
    print('Reference row',row)
    for label,want in [('012',[1,1,1]),('123',[1,3]),('234',[1,1,5]),('135',[1,1,2,2])]:
        fixed(H,W,label,want)
    r=vs.inputs[0]
    assert r==[7412,12004,11124,47324,22162,96465,87782,40388,32975]
    print('First additional row',r)
    W=vp.getU(r)
    fixed(vs.compute(W),W,'136',[1,1,1])
    print('PASS. Each indicated arithmetic orbit has a simple fixed-root specialization.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use ordinary Python with assertions enabled.')
    check_labels(vs.compute(vp.getU(row)))

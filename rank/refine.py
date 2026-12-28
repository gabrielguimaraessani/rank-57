"""Bound the number of generic arithmetic closed points with repeated increments."""
import sys
from pathlib import Path
from itertools import combinations
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')
sys.path.insert(0,str(Path(__file__).resolve().parent/'period'))
import verify_plane as vp, verify_sections as vs
from flint import nmod_poly as Pol
p=vp.p
triples={'012':3,'123':4,'234':7,'135':6,'136':3,'147':3,'035':2,'124':2,
         '024':1,'235':1,'236':1,'134':1}
triples.update({vs.reflected(label):value for label,value in list(triples.items())})
centres={tuple(combinations(map(int,lab),2)):m for lab,m in triples.items()}
for tag in ('12 36','13 46','14 36','14 56'):
    centres[tuple(tuple(map(int,e)) for e in tag.split())]=1
assert len(centres)==28
def factors(H,row):
 W=vp.getU(row)
 def line(i,j):
    h=W[i]-W[j]
    c=int(h(0,0,0,0,0))
    return (int(h(0,0,0,1,0))-c,int(h(0,0,0,0,1))-c,c)
 lines={e:line(*e) for e in combinations(range(8),2)}
 raw=H.to_dict()
 out={}
 for pair,(a,b,c) in lines.items():
    assert b%p
    y=Pol([-c,-a],p)*pow(b,-1,p)
    L=Pol([],p)
    for j in range(56,-1,-1):
        L=L*y+Pol([int(raw.get((i,j),0)) for i in range(57-j)],p)
    assert L.degree()==56
    used=set()
    for support,m in centres.items():
        if pair not in support:continue
        other=next(i for i in support if i!=pair)
        d,e,f=lines[other]
        z=b*d-e*a
        assert z%p
        root=(e*c-b*f)*pow(z,-1,p)%p
        assert root not in used
        used.add(root)
        assert tuple(k for k,(aa,bb,cc) in lines.items() if (aa*root+bb*int(y(root))+cc)%p==0)==support
        L,rem=divmod(L,Pol([-root,1],p)**m)
        assert not rem
    fs=tuple(sorted(f.degree() for f,e in L.factor()[1] for _ in range(e)))
    assert sum(fs)==L.degree()
    if row==vp.row:
        allcuts=Pol([1],p)
        for e,(aa,bb,cc) in lines.items():
            if e!=pair:allcuts*=aa*Pol([0,1],p)+bb*y+cc
        for x in row:allcuts*=Pol([x*x,1],p)+2*x*y
        while (g:=L.gcd(allcuts)).degree()>0:L=L//g
        assert L.degree()>0
    out[pair]=fs
 return out
def reverse(e):
    return tuple(7-x for x in e[::-1])
@lru_cache(None)
def coarsen(t):
    if not t:return {()}
    h=t[:-1];v=t[-1]
    out=set()
    for q in coarsen(h):
        out.add(tuple(sorted(q+(v,))))
        for i in range(len(q)):
            out.add(tuple(sorted(q[:i]+q[i+1:]+(q[i]+v,))))
    return out
@lru_cache(None)
def possible(fine,coarse):
    if not fine:return not coarse
    if not coarse or len(fine)<len(coarse) or fine[-1]>coarse[-1]:return False
    v=fine[-1]
    for u in set(coarse):
        if v>u:continue
        a=list(coarse);a.remove(u)
        if v!=u:a.append(u-v)
        if possible(fine[:-1],tuple(sorted(a))):return True
    return False
def total(rows):
    s=0
    for e in rows[0]:
        lists=sorted({r[a] for r in rows for a in (e,reverse(e))},key=lambda x:(len(x),x))
        assert len(set(map(sum,lists)))==1
        # The points 134,346 have contact >=3 on lines 13,46.
        # Remove two known rational linear factors beyond the initial one.
        if e in ((1,3),(4,6)):
            assert all(x[:2]==(1,1) for x in lists)
            lists=[x[2:] for x in lists]
        valid=[q for q in coarsen(lists[0]) if all(possible(x,q) for x in lists)]
        best=max(valid,key=lambda t:(len(t)-t.count(1),t))
        s+=(len(best)-best.count(1))
        print(''.join(map(str,e)), 'refinements',lists,'upper',(len(best)-best.count(1)),'witness partition',best)
    print('Sum over 28 residual restrictions',s)
    # Exact arithmetic orbit counts established in arith/orbits.md.
    bounds=[1,1,1,2,1,2,1,2]
    special=12+2*sum(bounds)
    assert special==34
    print('Labelled centres upper bound',special,'combined',special+s)
    return s

extra=[[7412,12004,11124,47324,22162,96465,87782,40388,32975], [31190,77678,71333,17094,48490,79157,62135,82014,76133], [69328,46802,76775,3627,30056,3920,50994,47801,8463], [47231, 64549, 36377, 7732, 3520, 81983, 19265, 47307, 58217], [53717, 28970, 68160, 74302, 95960, 1975, 78434, 16705, 16421], [52702, 91532, 46336, 14534, 58754, 49397, 31064, 39851, 44482], [89, 87605, 75458, 18984, 18451, 2128, 4839, 50347, 90435], [30292, 41464, 3157, 74373, 66474, 46297, 63818, 29054, 67852]]

def sample(row):
    return factors(vs.compute(vp.getU(row)),row)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as pool:
        rows=list(pool.map(sample,[vp.row]+extra))
    print("snapshots",len(rows),flush=True)
    check=total(rows)
    assert check==43
    print("PASS. The revised upper bound on the generic rank is",34+check-19)
    print('All 28 fresh points certified and all nine specializations agree with the upper-bound test.')

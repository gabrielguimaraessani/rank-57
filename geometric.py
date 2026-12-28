"""Geometric splitting test with one fixed rational prime and nine independent rows."""
from common import *
from refine import extra, centres, coarsen, possible, reverse
from functools import lru_cache
from splits import line25
from flint import nmod_poly as Pol
def factors(H,row):
 W=vp.getU(row)
 def line(i,j):
    h=W[i]-W[j]
    c=int(h(0,0,0,0,0))
    return (int(h(0,0,0,1,0))-c,int(h(0,0,0,0,1))-c,c)
 lines={e:line(*e) for e in combinations(range(8),2)}
 raw=H.to_dict()
 out={}; special=None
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
    if pair==(2,5):
        w=[Pol([r*s,1],p)*pow(s-r,-1,p)+y*((r+s)*pow(s-r,-1,p)) for r,s in zip(row,row[1:])]
        J,R=line25(w)
        T,rem=divmod(L,J**2*R)
        assert not rem and (J.degree(),R.degree(),T.degree())==(5,4,40)
        assert (J*R*T).gcd((J*R*T).derivative())==1
        special=[tuple(sorted(q.degree() for q,e in g.factor()[1])) for g in (J,R,T)]
    else:
        test=L
        if pair in ((1,3),(4,6)):
            a,b=(1,4) if pair==(1,3) else (3,6)
            aa,bb,cc=lines[(a,b)]
            test,rem=divmod(L,(aa*Pol([0,1],p)+bb*y+cc)**2)
            assert not rem
        assert test.gcd(test.derivative())==1,(pair,row,fs)
    if row==vp.row:
        allcuts=Pol([1],p)
        for e,(aa,bb,cc) in lines.items():
            if e!=pair:allcuts*=aa*Pol([0,1],p)+bb*y+cc
        for x in row:allcuts*=Pol([x*x,1],p)+2*x*y
        while (g:=L.gcd(allcuts)).degree()>0:L=L//g
        assert L.degree()>0
    out[pair]=fs
 return out,special
@lru_cache(None)
def blocks(fine,b):
 # cycle with k blocks: lengths k*l1,..,k*ln with sum(li)=b
 if not fine:return {()}
 s=sum(fine)
 out=set()
 from itertools import combinations
 for k in range(1,s//b+1):
  if fine[-1]%k or fine[-1]>k*b:continue
  for j in range(min(len(fine),b)):
   for c in combinations(range(len(fine)-1),j):
    seq=tuple(fine[h] for h in c)+(fine[-1],)
    if sum(seq)!=k*b or any(x%k for x in seq):continue
    remain=tuple(x for i,x in enumerate(fine[:-1]) if i not in c)
    for f in blocks(remain,b):out.add(tuple(sorted((k,)+f)))
 return out
def pairs(f,d):
 x=set()
 for j in range(1,len(f)):
  for c in combinations(range(len(f)),j):
   if sum(f[i] for i in c)!=d:continue
   x.add((tuple(f[i] for i in c),tuple(t for i,t in enumerate(f) if i not in c)))
 return list(x)
def test(vals,special=False):
    assert all(vals)
    d=sum(next(iter(vals[0])))
    assert all(sum(f)==d for S0 in vals for f in S0)
    viable={b:set.intersection(*(set.union(*(blocks(f,b) for f in options)) for options in vals))
          for b in range(2,d) if not d%b}
    viable={b:s for b,s in viable.items() if s}
    print('degree',d,'possible nontrivial blocks',viable,flush=True)
    assert viable==({7:{(2,)}} if special else {})
def gather(r):
    return factors(vs.compute(vp.getU(r)),r)
def certify(rows):
    raw=[t[0] for t in rows]
    assert rf.total(raw)==43
    # Degree profiles before using the proven divisors.
    allowed={'01':{(26,27),(25,28),(53,)}, '12':{(21,25),(46,),(16,30)},
        '13':{(39,),(2,37)}, '14':{(1,43),(44,)},
        '15':{(7,42),(1,7,41),(49,),(8,41),(1,48)},
        '16':{(50,),(14,36),(2,48)},'23':{(43,),(16,27)},
        '34':{(40,),(1,39),(12,28)}}
    for e in raw[0]:
        if e>reverse(e):continue
        name=''.join(map(str,e))
        print('Line',name,flush=True)
        if name=='25':
            for k in range(3):
                vals=[{r[1][k]} for r in rows]
                test(vals)
            continue
        L=sorted({m[t] for m in raw for t in (e,reverse(e))})
        evidence=[f[2:] for f in L] if name=='13' else L
        candidates={q for q in coarsen(min(evidence,key=len)) if all(possible(f,q) for f in evidence)}
        assert candidates==allowed.get(name,{(sum(evidence[0]),)})
        print('Arithmetic candidates before using the new divisors',sorted(candidates),flush=True)
        # Test both possibilities for a single extra labelled contact.
        for n in {'13':[2],'14':[0,1],'15':[0,1]}.get(name,[0]):
            assert all(f[:n]==(1,)*n for f in L)
            pics=[f[n:] for f in L]
            part={'01':25,'12':25,'23':16,'34':12,'13':2,'15':7,'16':14}.get(name)
            if part is None:
                test([{f} for f in pics])
            else:
                opts=[pairs(f,part) for f in pics]
                test([{r[0] for r in sub} for sub in opts],name=='16')
                test([{r[1] for r in sub} for sub in opts])
    print('PASS. Only the two equal blocks of seven on line 16 survive.')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    if not __debug__:raise RuntimeError('Use ordinary Python with assertions.')
    with ProcessPoolExecutor(3) as pool: rows=list(pool.map(gather,[row]+extra))
    certify(rows)

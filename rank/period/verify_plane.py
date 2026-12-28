"""Reconstruct the degree and ramification certificate. Run with assertions on."""
from flint import nmod_poly

from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from math import prod, gcd
from flint import fmpz_mat, nmod_mat, nmod_mpoly_ctx, fmpz_mpoly_ctx
from functools import lru_cache
p = 100003
row = [66347,46495,50915,68802,87177,56834,93690,47655,71545]
edges = list(combinations(range(7),2))

@lru_cache(None)
def identities(d):
    groups=defaultdict(list)
    for word in combinations_with_replacement(edges,d):
        if any(b>k for (a,b),(j,k) in zip(word,word[1:])):continue
        groups[tuple(sorted(i for e in word for i in e))].append(word)
    output=[]
    for words in groups.values():
        if len(words)<2:continue
        rows=[]
        for w in words:
            v=[0]*(7*d+1)
            for mask in range(1<<d):
                v[sum(e[(mask>>j)&1] for j,e in enumerate(w))]+=(-1)**mask.bit_count()
            rows.append(v)
        M=fmpz_mat(rows).transpose()
        B,m=M.nullspace()
        assert (M*B).is_zero()
        for i in range(m):
            coeff=[int(B[j,i]) for j in range(len(words))]
            g=gcd(*coeff)
            output.append([(c//g,w) for c,w in zip(coeff,words) if c])
    return output

def equations(Y,a,b,c):
    d=[v-u for u,v in zip(Y,Y[1:])]
    h=[a+b*(u+v)+c*u*v for u,v in zip(Y,Y[1:])]
    L={(i,j):h[i]*d[j]-h[j]*d[i] for i,j in edges}
    for degree in (3,4):
        for rel in identities(degree):
            f=sum(k*prod(L[e] for e in word) for k,word in rel)
            if degree==3:
                for i,v in enumerate((a,b,c),1):yield v*f,i
            else:yield f,0

def triangle(t,top=False):
    return [(i,j) for i in range(t+1) for j in ([t-i] if top else range(t-i+1))]

# Check a rank bound on the middle diagonal over the integers.
T=fmpz_mpoly_ctx.get(('b','c')+tuple('Y'+str(i) for i in range(8)))
b,c,*Y=T.gens()
Y[3]=Y[4]=T.constant(0)
def binrank(b=b,c=c):
    rows=[]
    for f,w in equations(Y,T.constant(0),b,c):
        if not f:continue
        parts=[{} for _ in range(5)]
        for mo,v in f.terms():
            assert mo[0]+mo[1]==4
            parts[mo[0]][(0,0)+mo[2:]]=int(v)
        rows.append([T.from_dict(m) for m in parts])
    assert len(rows)==18
    piv=[]
    for h in rows:
        for j,l in piv:
            if h[j]:h=[l[j]*a-h[j]*d for a,d in zip(h,l)]
        if any(h):
            j=next(j for j in range(5) if h[j])
            piv.append((j,h))

    return len(piv)

# The first projective axis is in the chart Z = 1.
R=nmod_mpoly_ctx.get(('a','b','c','x','y'),p)
a,b,c,x,y=R.gens()

def getU(row):
    return [(x+(u+v)*y+(u*v)%p)*pow(v-u,-1,p) for u,v in zip(row,row[1:])]
U=getU(row)
F=list(equations(U,a,b,c))
def coeflist(f,d):
    parts={(i,j,d-i-j):{} for i,j in triangle(d)}
    for mo,z in f.terms():parts[mo[:3]][(0,0,0)+mo[3:]]=int(z)
    return [R.from_dict(r) for r in parts.values()]
f4=[coeflist(g,4) for g,w in F]

def detbareiss(m):
    m=[row[:] for row in m]
    o=R.constant(1);sg=1;n=len(m)
    for k in range(n-1):
        if not m[k][k]:
            j=next(i for i in range(k+1,n) if m[i][k])
            m[k],m[j]=m[j],m[k]
            sg=-sg
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=m[k][k]*m[i][j]-m[i][k]*m[k][j]
                m[i][j]=z/o
        o=m[k][k]
    return sg*m[n-1][n-1]

S=nmod_mpoly_ctx.get(('u','v'),p)
u,v=S.gens()
def cv(r):
    return S.from_dict({mon[3:]:val for mon,val in r.terms()})
def uni(h):
    assert h.degrees()[1] <= 0
    co = h.to_dict()
    return nmod_poly([int(co.get((i,0),0)) for i in range(h.degrees()[0]+1)],p)

MINORS=[
 [0,1,2,3,4,5,6,7,8,9,21,22,24,25,27],
 [0,1,2,3,4,5,6,7,8,9,15,16,18,19,27],
 [0,1,2,3,4,5,6,7,8,9,12,13,147,151,152],
 [0,1,2,3,4,5,6,7,8,12,13,14,37,42,65],
 [0,1,2,3,4,5,6,7,8,9,10,12,140,65,88]
]

def verify():
    assert (len(identities(3)), len(identities(4)), len(F)) == (10,208,238)
    assert binrank()==3
    print('Integer check: 10 cubics, 208 quartics, binary rank 3.')
    print('Prime and input:',p,row)
    g=R.constant(0)
    diag=(U[4]-U[3])**2
    for ids in MINORS:
        m=detbareiss([f4[i] for i in ids])
        deg=120-sum(F[i][1] for i in ids)
        assert m.total_degree()==deg and m%diag==0
        g=g.gcd(m/diag)
        print('Full degree:',deg,'running residual gcd degree:',g.total_degree())
    H=cv(g)
    assert H.total_degree()==56 and H.degrees()==(56,56) and len(H)==1653
    line = uni(H.subs({'v':118}))
    assert line.degree()==56 and line.factor()[1]==[(line/line.leading_coefficient(),1)]
    assert H(83483,1)==0 and H.derivative(0)(83483,1)!=0
    print('Degree 56, irreducible at v=118, smooth point (83483,1).')
    D=uni(H.discriminant(1))
    assert D.degree()==3080
    profile={e:g.degree() for g,e in D.factor_squarefree()[1]}
    assert profile == {1:750,2:1058,4:2,6:4,7:2,12:2,30:2,42:2}
    odd=sum(n for e,n in profile.items() if e%2)
    assert odd==752 and sum(e*n for e,n in profile.items())==3080
    print('Discriminant multiplicity -> degree:',profile)
    print('Odd support:',odd,'genus lower bound:',1-56+odd//2)
    return H

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    verify()

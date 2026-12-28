"""Specializations ruling out additional rational branches over singular points."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'collision'))
from verify_plane import (p,u,v,R,S,MINORS,detbareiss,nmod_mat,cv,uni,
                          equations,getU,a,b,c,coeflist,verify,row)
inputs=[
    [7412,12004,11124,47324,22162,96465,87782,40388,32975],
    [31190,77678,71333,17094,48490,79157,62135,82014,76133],
    [69328,46802,76775,3627,30056,3920,50994,47801,8463]]
expected={'012':(3,6),'123':(4,12),'234':(7,42),'135':(6,30),
          '136':(3,6),'147':(3,7),'035':(2,4),'124':(2,2)}
def reflected(tag):
    return ''.join(str(7-int(i)) for i in tag[::-1])
def position(W,tag):
    i,j,k=map(int,tag)
    d=[W[i]-W[j],W[k]-W[j]]
    B=nmod_mat([[f(0,0,0,1,0)-f(0,0,0,0,0),f(0,0,0,0,1)-f(0,0,0,0,0)] for f in d],p)
    return [int(r) for r in (-B.inv()*nmod_mat([[f(0,0,0,0,0)] for f in d],p)).entries()]
def compute(W):
    fs=list(equations(W,a,b,c))
    mat=[coeflist(g,4) for g,w in fs]
    g=R.constant(0)
    for ids in MINORS:
        h=detbareiss([mat[i] for i in ids])
        assert h.total_degree()==120-sum(fs[i][1] for i in ids)
        diag=(W[4]-W[3])**2
        assert h%diag==0
        g=g.gcd(h/diag)
        if g.total_degree()==56:break
    H=cv(g)
    assert H.total_degree()==56 and H.degrees()==(56,56)
    return H
def tangent(H,W,tag):
    x0,y0=position(W,tag)
    F=H.compose(u+x0,v+y0)
    m=min(sum(k) for k,t in F.terms())
    low=S.from_dict({k:t for k,t in F.terms() if sum(k)==m})
    # v = 1 in tangent coordinates, so no tangent is lost when degree=m.
    t=uni(low.subs({'v':1}))
    assert t.degree()==m
    return x0,y0,t
def controls(H):
    W=getU(row)
    D=uni(H.discriminant(1))
    pieces={e:g for g,e in D.factor_squarefree()[1]}
    pos=[]
    for tag,(m,d) in expected.items():
        for label in (tag,reflected(tag)):
            X,Y,t=tangent(H,W,label)
            assert t.degree()==m and not pieces[d](X)
            assert t.gcd(t.derivative()).degree()==int(tag in ('035','147'))
            w=[int(h(0,0,0,X,Y)) for h in W]
            assert len(set(w))==6
            assert all((X+2*Y*e+e*e)%p for e in row)
            print(label,'point',(X,Y),'mult',m,'disc order',d)
            pos.append(X)
    assert len(set(pos))==16
    assert sum(2*(d//2) for m,d in expected.values())==108
    print('Genus',1485-1056-108)
def check():
    for index,r in enumerate(inputs):
        W=getU(r)
        H=compute(W)
        print('Additional row',index+1,r)
        if index<2:
            for tag,n in ({'012':0,'123':0,'234':0,'135':1} if index==0 else {'136':0}).items():
                X,Y,t=tangent(H,W,tag)
                assert t.degree()==expected[tag][0]
                assert t.gcd(t.derivative()).degree()==0
                assert len(t.roots())==n
                print(tag,'simple tangent form of degree',t.degree(),'rational directions',n)
        else:
            D=uni(H.discriminant(1))
            pieces={e:g for g,e in D.factor_squarefree()[1]}
            assert {e:f.degree() for e,f in pieces.items()}=={1:750,2:1058,4:2,6:4,7:2,12:2,30:2,42:2}
            roots=sorted(int(t) for t,k in pieces[2].roots())
            assert len(roots)==2
            assert roots==sorted(position(W,t)[0] for t in ('124','356'))
            print('Only two rational double-discriminant roots',roots,'at 124 and 356')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    controls(verify())
    check()

"""Test divisor classes by infinitesimal residues on the nine-entry family."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'period'))
from vari import getH,adj,critical,evaluation,rates,hankel,Mat,plane,p,row,X,P
from math import comb
def centres():
    for label in ('012','123','234','135','136','147','035','124','024','235','236','134'):
        for name in (label, ''.join(str(7-int(x)) for x in label[::-1])):
            yield name,[(int(name[j]),int(name[1])) for j in (0,2)]
    for name in ('12 36','13 46','14 36','14 56'):
        yield name,[tuple(map(int,part)) for part in name.split()]
def motion(eq):
    def coeff(j):
        x,y=row[j:j+2]
        h=pow(y-x,-1,p)
        return [h,(x+y)*h%p,(x*y)*h%p]
    lines=Mat([[(a-b)%p for a,b in zip(coeff(i),coeff(j))] for i,j in eq],p).tolist()
    inv=Mat([r[:2] for r in lines],p).inv()
    a,b=map(int,(-inv*Mat([[r[2]] for r in lines],p)).entries())
    def diff(j):
        x,y=row[j:j+2]; h=pow(y-x,-1,p)
        L=(a+(x+y)*b+x*y)*h%p
        return [0]*j+[(b+y+L)*h%p,(b+x-L)*h%p]+[0]*(7-j)
    rates=-inv*Mat([[(a-b)%p for a,b in zip(diff(i),diff(j))] for i,j in eq],p)
    return a,b,list(map(int,rates.tolist()[0]))
def mark_columns(H,G):
    U,V=plane.u,plane.v
    # Use plane coordinates u,v, and z=(v-b)/(u-a) at a marked centre.
    cc=[]; names=[]; degrees=[]; speeds=[]; nuisance=[]
    for name,eq in centres():
        a,b,v=motion(eq)
        co=H.compose(U+a,V+b).to_dict()
        m=min(i+j for i,j in co)
        def Hpart(h):
            return P([int(co.get((h-j,j),0)) for j in range(h+1)],p)
        f=Hpart(m)
        assert f.degree()==m
        print(name, 'multiplicity',m,'tangent factors',[(r.degree(),j) for r,j in f.factor()[1]])
        def Gpart(h):
            def coeff(i,j,k):
                l=h-k
                return 0 if l>i or k>j else comb(i,l)*comb(j,k)*pow(a,i-l,p)*pow(b,j-k,p)%p
            B=Mat([[coeff(i,d-i,k) for k in range(h+1)] for d in range(54) for i in range(d+1)],p)
            return [P(list(map(int,r)),p) for r in (G*B).tolist()]
        g=Gpart(m-1)
        def add(tag,q,w,extra=False):
            q=q*pow(int(q.leading_coefficient()),-1,p)
            # Each basis element pairs with all geometric marks by the trace.
            for j in range(q.degree()):
                def trace(T):
                    return int(((T*(X**j)%q)*q.derivative()%q)[q.degree()-1])
                cc.append([trace(y) for y in w])
                names.append(name+tag+'_'+str(j))
                degrees.append(trace(P([1],p)) if not extra else 0)
                speeds.append(v)
                if extra:nuisance.append(len(names)-1)
        D=f.gcd(f.derivative())
        q=f//(D*D)
        if q.degree()>0:
            c,s,_=f.derivative().xgcd(q);assert c==1
            add('simple',q,[y*s%q for y in g])
        if D.degree()==0:continue
        assert D.degree()==1
        z=int(D.roots()[0][0])
        f2=int(f.derivative().derivative()(z))
        assert f2
        if m==2:
            assert name in ('035','247')
            B=Hpart(3)
            assert not B(z) and not any(y(z) for y in g)
            Q=P([int(Hpart(4)(z)),int(B.derivative()(z)),f2*pow(2,-1,p)%p],p)
            c,s,_=Q.derivative().xgcd(Q);assert c==1
            w=[P([int(h(z)),int(y.derivative()(z))],p)*s%Q for y,h in zip(g,Gpart(2))]
            add('tac',Q,w)
        elif m==3:
            assert name in ('147','036') and Hpart(4)(z)
            f3=int(f.derivative().derivative().derivative()(z))
            w=[P([(int(y.derivative()(z))*pow(f2,-1,p)-int(y(z))*f3*pow(3*f2*f2,-1,p))%p],p) for y in g]
            add('cusp',X,w)
            add('free',X,[P([int(y(z))],p) for y in g],True)
        else:raise ValueError
    print('centre column count',len(cc),len(nuisance))
    return cc,names,degrees,speeds,nuisance

def test():
    H=getH();G=adj(H)
    cc,names,degrees,speeds,nuisance=mark_columns(H,G)
    assert len(cc)==72 and len(nuisance)==2
    import verify_nodes as nd
    Yall=nd.data(H)[1]
    M,Y,W,q=critical(H)
    E=evaluation(G,M,Y)
    V=rates(Y,M)
    n=M.degree()
    assert M.leading_coefficient()==1 and len(V)==9 and E.rank()==321
    # Differentiate the adjoint in v and evaluate at the critical points.
    Gv=Mat([[int(g[(d+1)*(d+2)//2+j])*(d+1-j)%p if d<53 else 0
             for d in range(54) for j in range(d+1)] for g in G.tolist()],p)
    Ev=evaluation(Gv,M,Y)
    co=H.to_dict()
    Fvv=nd.ev([P([int(co.get((i,j),0))*j*(j-1) for i in range(57)],p) for j in range(2,57)],Y)
    iv=nd.inv(Fvv)
    Gu=Mat([[int(g[(d+1)*(d+2)//2+j+1])*(j+1)%p if d<53 else 0
             for d in range(54) for j in range(d+1)] for g in G.tolist()],p)
    from fifth import fifth_columns
    extra=fifth_columns(H,G,Gu,Gv,Yall)
    matrix=[]
    for i,r in enumerate(V):
        A=E*hankel(r,M)
        B=Mat([[int(x)*v[i]%p for x in column] for column,v in zip(cc,speeds)],p).transpose()
        # The extra divisor consists of all smooth affine critical points.
        C=(Ev*hankel(r*iv%M,M)).transpose().tolist()[0]
        D,F=extra[0][i];J,K=extra[1][i]
        matrix.extend([a+b+[c]+d+j+f+k for a,b,c,d,j,f,k in zip(A.tolist(),B.tolist(),C,D.tolist(),J.tolist(),F.tolist(),K.tolist())])
        if i in (2,4,8):
            print('directions',i+1,'rank',Mat(matrix,p).rank(),flush=True)
    names.append("critical")
    names.extend("fifth"+str(i) for i in range(36))
    L=Mat(matrix,p)
    print('main rank',L.rank(),L.ncols())
    print('orbit-sum rank',Mat([a[:823]+[a[823],a[832]] for a in matrix],p).rank())
    assert L.nrows()==2889 and L.ncols()==859 and L.rank()==859
    assert Mat([a[:823]+[a[823],a[832]] for a in matrix],p).rank()==825
    print("PASS. The 106 mark columns, 752 free columns and one critical-divisor column are independent.")
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    test()

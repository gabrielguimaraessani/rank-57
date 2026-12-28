from period import *
from adj import adj
def fixed_centres(M,du):
    # Motion of cuspidal branch values interpolated by an affine vector field.
    A=plane.getU(row)
    U=position(A,'147')[0];V=position(A,'036')[0]
    print('centres',U,V)
    assert U!=V and (X-U)*(X-V)==du
    def diff(i,label):
        a,b=position(A,label)
        k,l,m=map(int,label)
        def delta(j):
            x,y=row[j:j+2]
            h=pow(y-x,-1,p)
            L=(a+(x+y)*b+x*y)*h%p
            return (h,(x+y)*h%p,((b+y+L)*h if i==j else (b+x-L)*h if i==j+1 else 0)%p)
        C=[[ (a-b)%p for a,b in zip(delta(j),delta(l))] for j in (k,m)]
        return int((Mat([r[:2] for r in C],p).inv()*Mat([[-r[2]] for r in C],p))[0,0])
    return [((X-V)*diff(i,'147')-(X-U)*diff(i,'036'))*pow(U-V,-1,p) for i in range(9)]
def evaluation(G,M,Y):
    slices=[ONE]
    for k in range(53):slices.append(slices[-1]*Y%M)
    E=Mat([vector(slices[h-i].left_shift(i)%M,M.degree()) for h in range(54) for i in range(h+1)],p)
    return G*E
def hankel(W,M):
    # trace(U^j W), j=0,...,2n-2, by the coefficient at U^(n-1)
    n=M.degree();t=W*M.derivative()%M
    a=[]
    for j in range(2*n-1):
        a.append(int(t[n-1]))
        t=t.left_shift(1)%M
    return Mat([a[i:i+n] for i in range(n)],p)
def Krylov(A,v):
    S=[v]
    for i in range(320): S.append(A*S[-1])
    return Mat([[int(z) for z in v.entries()] for v in S],p).transpose()
def prove(matrices):
    M0,M1,M2=matrices[:3]
    print('M0 rank',M0.rank())
    I=M0.inv()
    A=I*M1;B=I*M2
    e=Mat([[int(i==0)] for i in range(321)],p)
    K=Krylov(A,e)
    print('cyclic',K.rank())
    L=B*K-Krylov(A,B*e)
    print('commutation test',L.rank())
    assert L.rank()==320 and K.rank()==321
def run():
    H=getH()
    G=adj(H)
    print('canonical generated',G.nrows(),G.ncols())
    M,Y,W,q=critical(H)
    E=evaluation(G,M,Y)
    assert E.rank()==321
    V=rates(Y,M)
    Z=fixed_centres(M,q)
    matrices=[]
    for i,(r,z) in enumerate(zip(V,Z)):
        B=E*hankel(W*(r-z)%M,M)*E.transpose()
        print(i,'rank',B.rank(),'first',int(B[0,0]))
        assert B==B.transpose()
        matrices.append(B)
    for j in range(3):
        assert sum((pow(x,j,p)*B for x,B in zip(row,matrices)),Mat(321,321,p))==Mat(321,321,p)
    print('All three projective symmetry checks passed')
    rho=Mat([A.entries() for A in matrices],p).rank()
    print('rank of variation',rho)
    assert rho==6
    prove(matrices)
    print('PASS')
if __name__=='__main__':
    run()

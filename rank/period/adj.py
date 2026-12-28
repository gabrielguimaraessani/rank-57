"""Evaluate plane adjoint conditions of degree 47 at all singularities."""
from math import comb
from verify_sections import p,verify,getU,row,tangent,reflected,expected,nmod_mat
import verify_nodes as nodes

def adj(H):
    _,Y,_=nodes.data(H)
    M=nodes.M
    W=getU(row)
    jets=[]
    # The degree-1058 algebra already includes the points 124 and 356.
    for label,(m,d) in expected.items():
        if label=='124':continue
        for tag in [label,reflected(label)]:
            a,b,t=tangent(H,W,tag)
            for k in range(m-1):
                for i in range(k+1):
                    jets.append((a,b,i,k-i,None))
            if label=='035':
                lin=t.gcd(t.derivative())
                assert lin.degree()==1
                slope=int(lin.roots()[0][0])
                jets.append((a,b,0,0,slope))
    assert len(jets)+M.degree()==1164
    def deriv(i,j,a,b,r,s):
        if i<r or j<s:return 0
        return comb(i,r)*comb(j,s)*pow(a,i-r,p)*pow(b,j-s,p)%p
    def value(i,j,a,b,r,s,slope):
        if slope is None:return deriv(i,j,a,b,r,s)
        return (slope*deriv(i,j,a,b,1,0)+deriv(i,j,a,b,0,1))%p
    powers=[nodes.ONE]
    for k in range(53):powers.append(nodes.mul(Y,powers[-1]))
    matrix=[]
    for h in range(54):
        for i in range(h+1):
            j=h-i
            r=(powers[j].left_shift(i))%M
            z=[int(e) for e in r.coeffs()]
            z.extend([0]*(M.degree()-len(z)))
            z.extend(value(i,j,*t) for t in jets)
            matrix.append(z)
        if h in (46,47):
            mat=nmod_mat(matrix,p)
            rk=mat.rank()
            assert mat.ncols()==1164 and rk=={46:1128,47:1164}[h]
            print(h,'shape',mat.nrows(),mat.ncols(),'rank',rk,'adjoints',mat.nrows()-rk)

    A=nmod_mat(matrix,p)
    kernel,n=A.transpose().nullspace()
    assert n==321
    G=nmod_mat([r[:n] for r in kernel.tolist()],p)
    assert G.rank()==321 and A.transpose()*G==nmod_mat(1164,321,p)
    return G.transpose()

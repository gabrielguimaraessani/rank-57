"""Build the original residue blocks afresh from the earlier project."""
from common import *
from marks import *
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
    assert len(matrix)==2889 and len(matrix[0])==859
    return H,G,matrix

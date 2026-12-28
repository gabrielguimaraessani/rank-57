"""Compute ranks of the exceptional orbit valuation matrix. Standard Python."""
from fractions import Fraction
from math import gcd

edges = [(i,i+j) for j in (1,2) for i in range(7-j)]
rows = []
for middle in range(1,6):
    rows.append((f'cut {middle}', [max(middle-j, i-middle, 0) for i,j in edges]))
for r in range(2,7):
    phi = sum(gcd(i,r)==1 for i in range(1,r+1))
    for a in range(min(r,7-r)):
        row = [int(i%r!=a and j%r!=a)*(1+int((j-i)%r==0)) for i,j in edges]
        if r==2:
            assert all(x%2==0 for x in row)
            row = [x//2 for x in row]
        for h in range(max(1,phi//2)):
            rows.append((f'period {r} class {a} root {h}',row))

def pivots(matrix):
    mat=[list(map(Fraction,row)) for row in matrix]
    r=0
    piv=[]
    for j in range(len(mat[0])):
        i=next((h for h in range(r,len(mat)) if mat[h][j]),None)
        if i is None:
            continue
        mat[i],mat[r]=mat[r],mat[i]
        mat[r]=[x/mat[r][j] for x in mat[r]]
        for h in range(r+1,len(mat)):
            m=mat[h][j]
            mat[h]=[x-m*y for x,y in zip(mat[h],mat[r])]
        piv.append(j)
        r+=1
    return piv

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    print('Columns',edges)
    for label,row in rows:
        print(label, row)
    M=[row for label,row in rows]
    assert len(M)==18 and len(edges)==11
    J=pivots(M)
    I=pivots(list(zip(*M)))
    print('Pivot row indices',I)
    print('Pivot column indices',J)
    print('Rank',len(J))
    assert len(I)==len(J)==8
    assert len(pivots([[M[i][j] for j in J] for i in I]))==8
    Krows=[row for label,row in rows if not label.endswith('root 1')]
    assert len(Krows)==16 and len(pivots(Krows))==8
    print('Rational rows',len(Krows),'rank',len(pivots(Krows)))
    print('PASS')

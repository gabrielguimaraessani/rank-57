"""Exact small minors for the orbit and lower-root elimination. Standard Python."""
from itertools import combinations
from fractions import Fraction

gaps = [(i, i+j) for j in (1, 2) for i in range(7-j)]
orders = {}
for d in range(1,6):
    orders[f'cut{d}'] = [max(d-j, i-d, 0) for i,j in gaps]
for n in range(2,7):
    for c in range(min(n,7-n)):
        row = [int(i%n != c and j%n != c)*(1+int((j-i)%n == 0)) for i,j in gaps]
        if n==2:
            assert all(x%2==0 for x in row)
            row=[x//2 for x in row]
        orders[f'ord{n}_{c}'] = row
assert len(orders)==16 and len(gaps)==11
orders['lower']=[-1]*11

def det(m):
    if not m:return 1
    assert all(len(r)==len(m) for r in m)
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in m[1:]]) for i,x in enumerate(m[0]) if x)

def rank(m):
    mat = [list(map(Fraction, r)) for r in m]
    k = 0
    for j in range(len(mat[0])):
        i = next((i for i in range(k,len(mat)) if mat[i][j]),None)
        if i is None:continue
        mat[i],mat[k] = mat[k],mat[i]
        mat[k] = [x/mat[k][j] for x in mat[k]]
        for i in range(k+1,len(mat)):
            mat[i] = [x-mat[i][j]*y for x,y in zip(mat[i],mat[k])]
        k += 1
    return k

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    omit=['ord2_0','ord2_1','ord3_0']
    more=['cut1','cut2','cut3','ord3_1']
    for arg,piv,target in [([], [0,1,6,7], -1), (more, list(range(8)), 2)]:
        rows=omit+arg+['lower']
        val=det([[orders[a][i] for i in piv] for a in rows])
        print('Rows',rows)
        print('Columns',[gaps[k] for k in piv])
        print('Determinant',val)
        assert val==target
        print('Orbit generators retained',[a for a in orders if a not in rows])
    A=list(orders.values())
    assert rank(A)==8
    extra=[a for a in orders if a not in omit+['lower']]
    n=sum(rank([orders[j] for j in omit+list(choice)+['lower']])==8 for choice in combinations(extra,4))
    assert n==364
    print('PASS. Rank eight. Valid four-element extra omissions', n)

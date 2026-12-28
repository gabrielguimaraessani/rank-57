"""Integral elimination in the ordered-chain Picard group. Python standard library."""
from generate import det,orders,gaps

def check():
    removed=['ord2_0','ord2_1','ord3_0','lower','cut1','cut2','cut5','ord3_1']
    kept=[name for name in orders if name not in removed]
    assert kept==['cut3','cut4','ord3_2','ord4_0','ord4_1','ord4_2','ord5_0','ord5_1','ord6_0']
    assert gaps[:8]==[(i,i+1) for i in range(6)]+[(0,2),(1,3)]
    A=[orders[name][:8] for name in removed]
    assert det(A)==1
    print('Unimodular minor, determinant +1. Retained orbit classes',kept)
    print('Generator counts for Picard groups',1+34+14+9,1+36+15+11)
    print('Degree-zero basis counts',34+14+9,36+15+11)
    print('Fixed singleton basis elements',36+15+11-2*5,'conjugate pairs',5)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()

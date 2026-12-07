# SPDX-License-Identifier: GPL-3.0-only
"""Exact checks of explicit cube kernels and grouped families (standard library)."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import comb
from verify_even_boolean import kraw

def terms(d, groups):
    # groups: (coordinate blocks and subset sizes, coefficient)
    out = Counter()
    for blocks, weight in groups:
        for subsets in product(*(list(combinations(ids, j)) for ids,j in blocks)):
            mask=sum(1<<i for subset in subsets for i in subset)
            out[mask]+=F(weight)
    return out

def check(name,d,coeff,groups,expected):
    f=terms(d,groups); den=sum(f.values()); assert den>0
    assert all(w>=0 for w in f.values())
    f={m:w/den for m,w in f.items()}
    values=Counter(sum(w*(-1)**((m&k).bit_count()) for m,w in f.items()) for k in range(1<<d))
    assert min(values)>=0 and sum(f.values())==1
    # Point 0 and d basis vectors. Each monomial is a character.
    R=sum(w*(sum(coeff)-2*sum(coeff[i+1] for i in range(d) if m>>i&1))**2 for m,w in f.items())/sum(coeff)**2
    assert R==expected,(name,R,expected)
    print(name, 'R=',R,'vertices=',dict(sorted(values.items())))

def verify():
    g=range(7)
    check('original 8-point',7,[-1]+[1]*7, [([],21)]+[([(g,k)],w) for k,w in [(2,4),(3,4),(4,1)]],F(11,90))
    u=range(2);v=range(2,7)
    check('weighted 8-point',7,[-5,5,5,4,4,4,4,4], [([],3), ([(v,2)],1), ([(v,4)],1), ([(u,1),(v,2)],1), ([(u,2)],2)],F(3,25))
    u=range(5);v=range(5,7)
    check('signed 8-point',7,[1]*6+[-1]*2,[([],6), ([(u,2)],2), ([(u,3),(v,1)],1), ([(u,4),(v,2)],2)],F(3,28))
    g=range(8)
    check('signed 9-point',8,[-1]+[1]*8,[([],14)]+[([(g,k)],w) for k,w in [(2,1),(3,2),(4,1)]],F(5,49))
    for q in range(0,23):
        # historical axis construction P_q; separate from final Q_2.
        p=q+3; D=2**(q+3)-4
        assert F(q+1)+sum(F(comb(p,j+2)*comb(q,j),comb(q,j)) for j in range(q+1))==D
        U=[kraw(p,k,q+2) for k in range(p+1)]; V=[kraw(q,l,q) for l in range(q+1)]
        for x in U:
            for y in V:
                assert q+1+sum(F(x[j+2]*y[j],comb(q,j)) for j in range(q+1))>=0
        # final full cube Q_2 and pointwise upper certificate
        m=q+2;p=q+4;D2=2**(m+1)-4
        U=[kraw(p,k,q+2) for k in range(p+1)]
        for k,x in enumerate(U):
            for l,y in enumerate(V):
                Q=F(m-1,D2)*(1+sum(F(x[j+2]*y[j],comb(m-1,j)) for j in range(q+1))/m)
                assert 0<=Q<=F((2-k+l)**2,4)
                if k==l==0: assert Q==1
    print('Historical P_q and final Q_2: exact grouped checks q=0..22 passed.')
    assert F(8)-14*F(9,35)*F(39,40)==F(449,100)
    print('Compact-support window example: quadratic form 449/100.')

if __name__=='__main__': verify()

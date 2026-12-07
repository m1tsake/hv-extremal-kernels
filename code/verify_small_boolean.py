# SPDX-License-Identifier: GPL-3.0-only
"""Reconstruct and check exact LP primal/dual certificates for n=2..12.
SciPy locates candidate solutions; Fraction arithmetic checks every inequality.
"""
from fractions import Fraction as F
from math import comb
from scipy.optimize import linprog
import numpy as np

def K(n,k,j):
    return sum((-1)**i*comb(k,i)*comb(n-k,j-i) for i in range(max(0,j-n+k),min(j,k)+1))

def solve(n,q, export=False):
    p=n-q;s=p-q
    states=[(k,l) for k in range(p+1) for l in range(q+1)]
    orders=[(i,j) for i in range(p+1) for j in range(q+1) if i+j and (i+j)%2==0]
    # Overall sign symmetrization makes odd moments zero.
    A=[[F(K(p,k,i)*K(q,l,j),comb(p,i)*comb(q,j)) for k,l in states] for i,j in orders]
    c=[F((s-2*k+2*l)**2,s*s) for k,l in states]
    res=linprog(np.array(c,float),A_ub=-np.array(A,float) if A else None,b_ub=np.zeros(len(A)) if A else None,A_eq=np.ones((1,len(states))),b_eq=[1],bounds=(0,None),method='highs')
    assert res.success
    x=[F(float(v)).limit_denominator(10**8) for v in res.x]
    d=[F(float(-v)).limit_denominator(10**8) for v in res.ineqlin.marginals]
    y=F(float(res.eqlin.marginals[0])).limit_denominator(10**8)
    assert sum(x)==1 and min(x)>=0 and all(v>=0 for v in d)
    assert all(sum(a*b for a,b in zip(row,x))>=0 for row in A)
    assert all(y+sum(d[i]*A[i][j] for i in range(len(A)))<=cj for j,cj in enumerate(c))
    assert sum(a*b for a,b in zip(x,c))==y
    if export:
        return {"n":n,"q":q,"probability": [str(v) for v in x],"dual": [str(v) for v in d],"value":str(y)}
    return y
if __name__=='__main__':
    for n in range(2,13):
        vals=[solve(n,q) for q in range((n-1)//2+1)]
        print(n,str(min(vals)), 's=',[n-2*q for q,r in enumerate(vals) if r==min(vals)],'all=',','.join(map(str,vals)))

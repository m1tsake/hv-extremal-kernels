# SPDX-License-Identifier: GPL-3.0-only
"""Check exported small-size LP certificates with no external dependencies."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

def K(n,k,j):
    return sum((-1)**i*comb(k,i)*comb(n-k,j-i) for i in range(max(0,j-n+k),min(j,k)+1))

records=json.loads((Path(__file__).resolve().parent.parent/'results/small_certificates.json').read_text())
assert {(r['n'],r['q']) for r in records}=={(n,q) for n in range(2,13) for q in range((n-1)//2+1)}
assert len(records)==len({(r['n'],r['q']) for r in records})
mins={}
for r in records:
    n,q=r['n'],r['q'];p=n-q;s=p-q
    states=[(k,l) for k in range(p+1) for l in range(q+1)]
    orders=[(i,j) for i in range(p+1) for j in range(q+1) if i+j and (i+j)%2==0]
    A=[[F(K(p,k,i)*K(q,l,j),comb(p,i)*comb(q,j)) for k,l in states] for i,j in orders]
    c=[F((s-2*k+2*l)**2,s*s) for k,l in states]
    x=list(map(F,r['probability']));d=list(map(F,r['dual']));y=F(r['value'])
    assert len(x)==len(states) and len(d)==len(orders)
    assert sum(x)==1 and all(v>=0 for v in x+d)
    assert all(sum(a*b for a,b in zip(row,x))>=0 for row in A)
    assert all(y+sum(d[i]*A[i][j] for i in range(len(A)))<=cj for j,cj in enumerate(c))
    assert sum(a*b for a,b in zip(x,c))==y
    mins[n]=min(mins.get(n,y),y)
assert list(mins.values())==list(map(F,['1/2','1/3','1/4','1/5','1/6','1/7','3/28','5/49','1/15','2/27','5/124']))
print(f'{len(records)} stored certificates passed exact checks; minima:',mins)

# SPDX-License-Identifier: GPL-3.0-only
"""Exact finite part of the even Boolean ±1 bound; Python 3, standard library only.
Verifies n=2m, 2<=m<64, excluding cases already handled by elementary bounds.
All comparisons are integer comparisons (no floating point).
"""
from math import comb, lcm

def kraw(n, k, maxdegree):
    out = [1]
    if maxdegree:
        out.append(n - 2*k)
    for j in range(1, maxdegree):
        z = (n-2*k)*out[j] - (n-j+1)*out[j-1]
        assert z % (j+1) == 0
        out.append(z // (j+1))
    return out

def verify():
    counts = dict(pair=0, parity=0, certificate=0, configurations=0)
    for m in range(2,64):
        D = 2**(m+1)-4
        for a in range(1,m+1):
            p,q=m+a,m-a
            # 1/(2a*2^q) >= (m-1)/D
            if D >= (m-1)*2*a*2**q:
                counts['pair']+=1
                continue
            # E[S^2] >= 2 if a is odd
            if a%2 and D >= 2*a*a*(m-1):
                counts['parity']+=1
                continue
            C=[comb(m-1,j) for j in range(q+1)]
            L=lcm(*C)
            U=[kraw(p,k,q+2)[2:] for k in range(p+1)]
            V=[[v*(L//c) for v,c in zip(kraw(q,l,q),C)]
               for l in range(q+1)]
            for k,row in enumerate(U):
                for l,col in enumerate(V):
                    N=sum(x*y for x,y in zip(row,col))
                    t=a-k+l
                    assert (m-1)*a*a*(m*L+N) <= t*t*m*L*D, (m,a,k,l)
                    if t==0:
                        assert m*L+N==0, (m,a,k,l)
                    counts['configurations']+=1
            counts['certificate']+=1
    print(counts)
    assert sum(counts[key] for key in ('pair','parity','certificate')) == sum(range(2,64))
if __name__=='__main__':
    verify()

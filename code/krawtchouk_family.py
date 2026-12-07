# SPDX-License-Identifier: GPL-3.0-only
"""Recompute spectral constructions (integer recurrence; exact rational output).
This is a newly written reproducibility tool, not a recovered historical log.
"""
from math import comb, isqrt
from fractions import Fraction as F
import argparse

def value(d,k,r):
    a,b=1,d-2*k
    if r==0:return a
    for j in range(1,r):
        a,b=b,((d-2*k)*b-(d-j+1)*a)//(j+1)
    return b

def construct(d,r):
    if not (0<r<=d and r%2==0): raise ValueError('r must be positive, even and <=d')
    v=min(value(d,k,r) for k in range(d//2+1))
    assert v<0
    return F(-v,comb(d,r)-v)

def odd(d):
    b=10*isqrt(d)
    b+=(d-b)%4
    if b>=d: raise ValueError('use larger d')
    r=(d-b)//2
    n=d+b+1;s=d-b+1
    R=(1+(d-b)**2*construct(d,r))/(s*s)
    return n,R

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--d',type=int,default=64);ap.add_argument('--r',type=int,default=16);ap.add_argument('--odd',action='store_true');args=ap.parse_args()
    if args.odd:
        n,R=odd(args.d); print('n=',n,'R=',R,'n^2 R≈',float(n*n*R))
    else:
        R=construct(args.d,args.r);print('n=',args.d+1,'R=',R,'approx=',float(R))

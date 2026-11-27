"""Exact affine and bulk-count calibration of L9494.

Run with uv run --no-sync python on this main.py from the repository root.
Quick mode has full coverage. Python exact integers, about two seconds.
These finite checks do not prove the analytic separator or limiting estimates.
"""
from collections import Counter

from tools import Checker, evidence_parser

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def affine(word):
    a,c,q = 1,0,1
    for bit in word:
        if bit == '1':
            a,c = 3*a,3*c+q
        q *= 2
    return a,c,q

def replay(n, word):
    for bit in word:
        require(n > 1 and n % 2 == int(bit), 'actual positive source parity')
        n = (3*n+1)//2 if n % 2 else n//2
    return n

def literal_families():
    count = 0
    for r in range(1,65):
        for z in (1,7,41,110):
            n = 3*2**r*z-1
            require(replay(n,'1'*r) == 3**(r+1)*z-1, 'literal odd-chain endpoint')
            count += 1
    for k in range(1,13):
        word = '1101110'*(k+1)
        a,c,q = affine(word)
        r = (-c*pow(a,-1,q)) % q
        r += q*next(t for t in range(3) if (r+q*t) % 3 == 1)
        size = 6**(8*(k+1))
        aa,cc,qq = affine('1101110'*k)
        for z in (size,size+1,2*size-1):
            n = 3*q*z+r
            y = replay(n,'1101110'*k)
            require(y == 3*128*243**k*z+(aa*r+cc)//qq, 'same-source AP target')
            require(n % 3 == y % 3 == 1, 'unit AP endpoints')
            require(replay(y,'1101110') > y, 'remaining legal block')
            require((115*n+287)*243**k == (115*y+287)*128**k, 'valuation identity')
            count += 1
    return count

def free_bulk():
    count = 0
    for h,r in ((5,1),(6,2),(7,3)):
        size,cut,upper = 6**h,6**(r+1),6**(h-r-1)
        for m in (3*2**r,3**(r+1)):
            counts = Counter()
            for z in range(size,2*size):
                x = m*z-1
                counts[x % cut,(x//cut) % upper] += 1
            require(len(counts) == size//m, 'full coset coverage')
            require(set(counts.values()) == {m}, 'equal joint multiplicity')
            low = {a for a,b in counts}
            high = {b for a,b in counts}
            require(len(low) == cut//m and len(high) == upper, 'full marginal coverage')
            require(len(counts) == len(low)*len(high), 'exact free product')
            count += 1
    return count

def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('256 literal odd chains and 36 single-block AP controls', literal_families() == 292)
    cc.check('six exact joint counts after subtraction of one', free_bulk() == 6)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())

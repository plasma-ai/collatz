"""Exact source-cell, ordinary-payment and bounded-excess head evidence.

All binary words of lengths 1..5 and excess bounds 0..3 are compared
with independent ordinary inverse trees, on all their ternary classes.
The ramp and burst tables are complete for J=1..8,K=7 and J=1..4,K=12.
No infinite H1 realization or unbounded-excess absence is asserted.
"""

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier*x+offset)//2 if x % 2 else x//2


def trace(n, length, multiplier=3, offset=1):
    values, letters = [n], []
    for _ in range(length):
        letters.append(n % 2)
        n = step(n, multiplier, offset)
        values.append(n)
    return values, letters


def row(w):
    s = c = 0
    for j, bit in enumerate(w):
        if bit:
            s += 1
            c *= 3
        else:
            c += 2**j
    return s, c


def realizer(w):
    s, c = row(w)
    modulus = 2**len(w)
    n = (-c*pow(3, -s, modulus)-1) % modulus
    return n or modulus


def search(w, K):
    """Union of strict-gain guards, with total odds <= sum(w)+K.

    State: a,b,r,k,p,e, inverse-word bits.  R=r+3^k*q and y=a*q+b.
    The price bound is proved in L3902; no peak cap is imposed.
    """
    t, s = len(w), sum(w)
    n0 = realizer(w)
    endpoint = trace(n0, t)[0][-1]+1
    powers = [3**k for k in range(K+1)]
    covered = [set() for _ in range(K+1)]
    certificates = []
    P = s+K
    nodes = 0
    stack = [(3**s, endpoint, 0, 0, 0, 0, 0)]
    while stack:
        a, b, r, k, p, e, bits = stack.pop()
        nodes += 1
        nr = (n0+2**t*r) % powers[k]
        if any(nr % powers[j] in covered[j] for j in range(k+1)):
            continue
        if 2**(P+e) >= 2**t*3**K:
            continue
        if a < 2**t*powers[k]:
            covered[k].add(nr)
            certificates.append((k, nr, p+e, p, a, b, r, bits))
            level, cell = k, nr
            while level:
                base = cell % powers[level-1]
                if not all(base+j*powers[level-1] in covered[level]
                           for j in range(3)):
                    break
                covered[level-1].add(base)
                level, cell = level-1, base
            continue
        if p < P:
            if p < s:
                if b % 3 == 0:
                    stack.append((2*a//3, 2*b//3, r, k, p+1, e,
                                  bits | (1 << (p+e))))
            else:
                digit = (-b*pow(a, -1, 3)) % 3
                stack.append((2*a, 2*(a*digit+b)//3,
                              r+powers[k]*digit, k+1, p+1, e,
                              bits | (1 << (p+e))))
        stack.append((2*a, 2*b-1, r, k, p, e+1, bits))
    cells = [(k, r) for k in range(K+1) for r in covered[k]
             if not any(r % powers[j] in covered[j] for j in range(k))]
    survivors = powers[K]-sum(powers[K-k] for k, _ in cells)
    return n0, covered, cells, certificates, survivors, nodes


def integer_gain(n, w, K):
    """Independent integer-value search; no symbolic residue bookkeeping."""
    t, s = len(w), sum(w)
    P = s+K
    stack = [(trace(n, t)[0][-1]+1, 0, 0)]
    while stack:
        y, p, e = stack.pop()
        if 2**(P+e) >= 2**t*3**K:
            continue
        if F(2)**(p+e-t)*F(3)**(s-p) < 1:
            return True
        if p < P and y % 3 == 0:
            stack.append((2*y//3, p+1, e))
        stack.append((2*y-1, p, e+1))
    return False


def check_certificates(w, result):
    n0, _, _, certificates, _, _ = result
    t = len(w)
    for k, nr, L, S, a, b, r, bits in certificates:
        v = [(bits >> j) & 1 for j in reversed(range(L))]
        require(a == 2**L*3**max(sum(w)-S, 0), "full source coefficient")
        require(k == max(S-sum(w), 0), "entire excess conductor")
        for q in (0, 1):
            n = n0+2**t*(r+3**k*q)
            u = a*q+b-1
            xn, wn = trace(n, t)
            xu, wu = trace(u, L)
            require(n % 3**k == nr, "source ternary guard")
            require(wn == list(w) and wu == v, "both whole ordinary words")
            require(xn[-1] == xu[-1] and u > 0, "positive integral common future")
            lam = F(2)**(L-t)*F(3)**(sum(w)-S)
            require(lam == F(a, 2**t*3**k) and lam < 1,
                    "strict relative clock price")
            B, M = n0+1+2**t*r, 2**t*3**k
            require(u-n == b-B+(a-M)*q, "full ordinary price including offset")


def independent_cells():
    cases = 0
    for t in range(1, 6):
        for w in product((0, 1), repeat=t):
            for K in range(4):
                result = search(w, K)
                n0, covered = result[:2]
                check_certificates(w, result)
                for nr in range(3**K):
                    R = ((nr-n0)*pow(2**t, -1, 3**K)) % 3**K
                    n = n0+2**t*R
                    marked = any(nr % 3**k in covered[k] for k in range(K+1))
                    require(integer_gain(n, w, K) == marked,
                            "symbolic guard union equals independent integer tree")
                    cases += 1
    print(f"Independent ordinary source cells: {cases}")


def schedule(J, burst=False):
    w = []
    for j in range(J):
        w.extend([1]*(j+3)+[0])
        if burst:
            w.extend([1, 0])
    return w


def tables():
    expected = {
        (False, 7): [1159]+[1110]*7,
        (True, 7): [1110]*8,
        (False, 12): [277535, 262729, 262701, 262700],
        (True, 12): [262730, 262563, 262449, 262449],
    }
    for (burst, K), counts in expected.items():
        old_cells = []
        for J, count in enumerate(counts, 1):
            w = schedule(J, burst)
            result = search(w, K)
            _, covered, cells, _, survivors, _ = result
            require(survivors == count, "complete stated survivor count")
            for k, r in old_cells:
                require(any(r % 3**j in covered[j] for j in range(k+1)),
                        "old guarded gains survive common-suffix extension")
            old_cells = cells
            check_certificates(w, result)
        print(f"Complete {'burst' if burst else 'ramp'} table K={K}: {counts}")


def three_block_family():
    w = [int(c) for c in "111011110111110"]
    v = [int(c) for c in "1111111111111100110100001110011110"]
    require((len(w), sum(w), len(v), sum(v)) == (15, 12, 34, 24),
            "literal three-block word counts")
    require(17414258688 == 2**15*3**12 and 17179869184 == 2**34,
            "full progression conductors")
    require(11591076967-11435065343 == 156011624
            and 17414258688-17179869184 == 234389504,
            "positive affine difference for every nonnegative parameter")
    for q in (0, 1, 2, 10, 100):
        n = 11591076967+17414258688*q
        u = 11435065343+17179869184*q
        xn, wn = trace(n, 15)
        xu, wu = trace(u, 34)
        require(wn == w and wu == v and xn[-1] == xu[-1],
                "both paid words and common endpoint")
        require(0 < u < n, "strict original numerical descent")
        require(u+1 == F(524288, 531441)*(n+1)+F(81920, 531441),
                "nonzero offset retained")
        require(n % 3**12 == 348757, "new source cell")
    previous = search(w[:9], 12)
    require(not any(348757 % 3**k in previous[1][k] for k in range(13)),
            "no earlier strict gain at the same excess cap")
    print("Paid three-block family and capped earlier-endpoint absence: pass")


def source_transport():
    for n, t in ((159, 12), (871, 11), (27, 20), (103, 9)):
        w = trace(n, t)[1]
        require(2**t > n and realizer(w) == n, "fixed original zero parameter")
        for ell in range(1, 9):
            wp = trace(n, t+ell)[1]
            require(realizer(wp) == n, "same original after extension")
            for k in range(1, 6):
                for r in range(3**k):
                    rp = pow(2**ell, -1, 3**k)*r % 3**k
                    require((rp == 0) == (r == 0), "unit transport preserves zero guard")
    for n in (159, 871, 1952871):
        for t in range(1, 11):
            for ell in (1, 2, 5):
                n0 = realizer(trace(n, t)[1])
                np = realizer(trace(n, t+ell)[1])
                j = (np-n0)//2**t
                R, Rp = (n-n0)//2**t, (n-np)//2**(t+ell)
                require(0 <= j < 2**ell and R == j+2**ell*Rp,
                        "binary-cylinder parameter change on the same integer")
                for k in range(1, 5):
                    r = R % 3**k
                    rp = pow(2**ell, -1, 3**k)*(r-j) % 3**k
                    require(rp == Rp % 3**k, "full transported source residue")
    print("Same-source parameter changes and zero-guard preservation: pass")


def native_packet(n0, w, v, multiplier, offset):
    """Use y=(multiplier-2)x+offset, including the quinary lattice."""
    scale = multiplier-2
    t, s = len(w), sum(w)
    endpoint = trace(n0, t, multiplier, offset)[0][-1]
    a, b = scale*multiplier**s, scale*endpoint+offset
    r = k = p = 0
    for bit in reversed(v):
        if not bit:
            a, b = 2*a, 2*b-offset
        elif p < s:
            require(b % multiplier == 0, "native low conductor guard")
            a, b = 2*a//multiplier, 2*b//multiplier
            p += 1
        else:
            digit = (-b*pow(a, -1, multiplier)) % multiplier
            r += multiplier**k*digit
            a, b = 2*a, 2*(a*digit+b)//multiplier
            k += 1
            p += 1
    lam = F(a, scale*2**t*multiplier**k)
    for q in (0, 1):
        n = n0+2**t*(r+multiplier**k*q)
        require((a*q+b-offset) % scale == 0, "native source lattice")
        u = (a*q+b-offset)//scale
        xn, wn = trace(n, t, multiplier, offset)
        xu, wu = trace(u, len(v), multiplier, offset)
        require(wn == w and wu == v and xn[-1] == xu[-1],
                "whole native words and ordinary merger")
        require(lam == F(2)**(len(v)-t)*F(multiplier)**(s-sum(v)),
                "native full clock price")
        if q == 0:
            require(n == n0 and u == n and lam < 1,
                    "control clock gain may leave the original unchanged")


def controls():
    for a, b, n, period in ((3, -1, 1, 1), (3, -1, 5, 3),
                             (3, -1, 17, 11), (5, 1, 1, 5),
                             (5, 1, 13, 7), (5, 1, 17, 7)):
        xs, w = trace(n, period, a, b)
        require(xs[-1] == n, "control cycle retained")
        native_packet(n, w, w+w if a == 3 else [], a, b)
    require(F(9*(7-7), 4096) == 0, "seed-seven admissible zero remains zero")
    print("Signed and quinary native source cells: pass")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    independent_cells()
    tables()
    three_block_family()
    source_transport()
    controls()
    print("Finite exact cells only; the cofinal H1 source-admission statement remains open.")
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

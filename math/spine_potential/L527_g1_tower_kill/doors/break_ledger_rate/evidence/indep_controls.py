"""Three controls the ATTACK did not run.

(A) DERIVED LAW, checked exhaustively.  Reducing THEOREM U mod p:
    m' 2^{d'+g} = 3^d m + (2^g - 1).  If p | m and p | m' (p != 3) then
    p | 2^g - 1, i.e. ord_p(2) | g.  So *continuous* p-memory across a hop
    FORCES ord_p(2) | g at that hop.  This is the ord-lattice's actual
    content; the census only checked ord_p(2) | g at the carry hop itself.

(B) SIGN-SITE MUTATION (twin lane).  Replace the carry 2^g - 1 by 2^g + 1 --
    the corpus's twin lane (L379 THEOREM U's mirror).  The bridge must fail
    at every hop; if it did not, the identity would be sign-blind.

(C) INFORMATIVENESS CONTROL on the ord-memory table.  Compare the later-retouch
    rate of TRUE carry primes p | 2^g - 1 against a matched control set
    p | 2^{g+1} - 1 (same construction, wrong gap).  If the two rates agree,
    the memory channel carries no signal beyond base rates.

Corpus: seeds 1 <= n < 100000 (stated; the giant saturation seeds are omitted
here for runtime and this is recorded as the control's scope).
"""
from __future__ import annotations

from collections import Counter
from sympy import factorint, n_order


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def hops(seed: int):
    x = seed
    while x % 2 == 0:
        x //= 2
    d = v2(x + 1)
    m = (x + 1) >> d
    while x != 1:
        g = v2(3 ** d * m - 1)
        xn = (3 ** d * m - 1) >> g
        dn = v2(xn + 1)
        mn = (xn + 1) >> dn
        yield (d, m, g, dn, mn)
        x, d, m = xn, dn, mn


ORD = {}


def ord2(p: int) -> int:
    if p not in ORD:
        ORD[p] = n_order(2, p)
    return ORD[p]


PRIMES = {}


def carry_primes(g: int) -> list[int]:
    if g not in PRIMES:
        PRIMES[g] = sorted(factorint(2 ** g - 1)) if g >= 2 else []
    return PRIMES[g]


lawA_checked = lawA_viol = 0
lawB_broken = lawB_held = 0
# (C) bookkeeping: prime -> [blocks, retouch] for true and control sets
trueC = Counter()
ctrlC = Counter()

for seed in range(1, 100000):
    chain = list(hops(seed))
    # (A) + (B) over every hop
    for i, (d, m, g, dn, mn) in enumerate(chain):
        if mn * 2 ** (dn + g) != 3 ** d * m + (2 ** g - 1):
            raise AssertionError("true bridge failed", seed, i)
        if mn * 2 ** (dn + g) == 3 ** d * m + (2 ** g + 1):
            lawB_held += 1
        else:
            lawB_broken += 1
        for p in carry_primes(max(g, 2)):
            if p == 3:
                continue
            if m % p == 0 and mn % p == 0:
                lawA_checked += 1
                if g % ord2(p) != 0:
                    lawA_viol += 1
        # also test the law on primes that do NOT divide the carry
        for p in (5, 7, 11, 13, 31, 127):
            if p != 3 and m % p == 0 and mn % p == 0:
                lawA_checked += 1
                if g % ord2(p) != 0:
                    lawA_viol += 1
    # (C) retouch rates, true vs control carry primes, at block exits
    run = 0
    for i, (d, m, g, dn, mn) in enumerate(chain):
        if g == 1 and mn <= m:
            run += 1
            continue
        if run >= 1 and g >= 2:                        # a type-A block exit
            later = [h[4] for h in chain[i + 1:]]      # later mantissas
            for p in carry_primes(g):
                trueC[(p, "blocks")] += 1
                if any(mm % p == 0 for mm in later):
                    trueC[(p, "retouch")] += 1
            for p in carry_primes(g + 1):              # matched control set
                ctrlC[(p, "blocks")] += 1
                if any(mm % p == 0 for mm in later):
                    ctrlC[(p, "retouch")] += 1
        run = 0

print("(A) derived law  p|m and p|m' (p!=3)  =>  ord_p(2) | g")
print(f"    instances checked = {lawA_checked}, violations = {lawA_viol}")
print()
print("(B) twin-lane sign mutation: carry 2^g-1 replaced by 2^g+1")
print(f"    bridge broken at {lawB_broken} hops, still held at {lawB_held} hops")
print()
print("(C) later-retouch rate, TRUE carry primes vs matched CONTROL primes")
print(f"    {'p':>5} {'ord':>4} | {'true blk':>9} {'rate':>8} | {'ctrl blk':>9} {'rate':>8}")
for p in sorted({k[0] for k in trueC} | {k[0] for k in ctrlC}):
    tb, tr = trueC[(p, "blocks")], trueC[(p, "retouch")]
    cb, cr = ctrlC[(p, "blocks")], ctrlC[(p, "retouch")]
    if tb + cb < 200:
        continue
    t = f"{tr/tb:.4f}" if tb else "  --  "
    c = f"{cr/cb:.4f}" if cb else "  --  "
    print(f"    {p:>5} {ord2(p):>4} | {tb:>9} {t:>8} | {cb:>9} {c:>8}")

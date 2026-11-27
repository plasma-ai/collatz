"""Exact author evidence for L2281.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2281_sparse_decorated_return_exclusion/evidence/main.py
Checks the two period-tail base cases, tail monotonicity, decorated context
bounds on the declared finite controls, and every full conductor in the
n<=63 mechanical one-minority remainder. Uses exact integers, the Python
standard library, and tools.Checker; runtime is seconds. Reads and writes
no data files. The published L328 premise is not re-proved by this script.
"""

from __future__ import annotations

import json
from collections import Counter
from math import gcd

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

ROWS = ((2, 3, 5), (3, 5, 19), (3, 5, 31))


def require(condition: bool, message: str) -> None:
    """Record each obligation and stop on an invalid prerequisite."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def row(w: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose the complete affine row of a return-block word."""
    K = E = C = 0
    for t in w:
        k, e, r = ROWS[t]
        C = 3**k*C + (1 << E)*r
        K += k
        E += e
    return K, E, C


def contexts(w: tuple[int, ...], length: int) -> Counter[tuple[int, ...]]:
    """Count cyclic windows with their exact multiplicities."""
    n = len(w)
    return Counter(tuple(w[(i+j) % n] for j in range(length)) for i in range(n))


def context_test(n: int, c: int, defects: set[int], lengths: tuple[int, ...]) -> dict[str, object]:
    """Check the context and exponentiated entropy bounds on one input."""
    base = tuple((i+1)*c//n-i*c//n for i in range(n))
    require(all(base[j] for j in defects), 'defects must be C slots')
    w = tuple(0 if not t else (1 if i in defects else 2) for i, t in enumerate(base))
    r = len(defects)
    results = []
    for length in lengths:
        bc, wc = contexts(base, length), contexts(w, length)
        require(len(bc) <= length+1, 'mechanical complexity')
        require(min(sum(t) for t in bc) >= length*c//n, 'mechanical balance')
        require(len(wc) <= (r+1)*length+1, 'minority-window count')
        # Exponentiated Shannon bound, with 0**0 interpreted as 1.
        left = n**n * r**(length*r) * (c-r)**(length*(c-r))
        right = (length+1)**n * c**(length*c)
        for freq in wc.values():
            right *= freq**freq
        require(left <= right, 'exact context entropy inequality')
        results.append({'length': length, 'skeleton_contexts': len(bc),
                        'decorated_contexts': len(wc),
                        'minimum_odd_steps': 2*length+length*c//n,
                        'maximum_multiplicity': max(wc.values())})
    return {'n': n, 'c': c, 'minority_count': r, 'contexts': results}


def finite_remainder() -> dict[str, int]:
    """Check every full conductor in the complete n<=63 remainder."""
    necklaces = words = 0
    for n in range(2, 64):
        for c in range(1, n):
            if gcd(n, c) != 1:
                continue
            bits = tuple((i+1)*c//n-i*c//n for i in range(n))
            K, E = 2*n+c, 3*n+2*c
            D = (1 << E)-3**K
            if D <= 0:
                continue
            necklaces += 1
            slots = [i for i, t in enumerate(bits) if t]
            for majority in (1, 2):
                w = tuple(majority if t else 0 for t in bits)
                k, e, C = row(w)
                require((k, e) == (K, E), 'expanded totals')
                require(C % D != 0, 'monochromatic-C finite integer countercycle')
                words += 1
                for j in slots:
                    kb, eb, _ = row(w[:j])
                    ka = K-kb-3
                    sign = 1 if majority == 1 else -1
                    C1 = C+sign*12*(1 << eb)*3**ka
                    w1 = (*w[:j], 3-majority, *w[j+1:])
                    require(row(w1)[2] == C1, 'full-conductor defect formula')
                    require(C1 % D != 0, 'one-minority finite integer countercycle')
                    words += 1
    require(19 % 5 != 0 and 31 % 5 != 0, 'one-block contractions not integral')
    return {'n_max': 63, 'positive_conductor_skeletons': necklaces,
            'full_conductor_words': words, 'integral_words': 0}


def controls() -> None:
    """Reconstruct the literal control maps and their full conductors."""
    for q, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        carry = total = 0
        for i, x in enumerate(orbit):
            nx = q*x+offset
            e = (nx & -nx).bit_length()-1
            require(nx >> e == orbit[(i+1) % len(orbit)], 'literal ordinary control cycle')
            carry = q*carry+offset*(1 << total)
            total += e
        D = (1 << total)-q**len(orbit)
        require(carry == D*orbit[0], 'control full-conductor closure')


def main() -> int:
    """Run the complete evidence domain and propagate its failure status."""
    evidence_parser(__doc__, quick=False).parse_args()
    # Positive conductor forces c/n>2/5.
    require(3**12 > 2**19, 'log2(3)>19/12')
    # The L328 consumer gives spread <155*(3n)^(143/10).
    # For one minority decoration, length floor((n-2)/2) has a repeated context.
    for n in (64, 65):
        length = (n-2)//2
        kappa = 2*length+(2*length)//5
        require((4*3**kappa)**10 > 155**10*(3*n)**143,
                'exact period-tail base comparison')
    require(33**15 < 2*32**15, 'period-tail monotonicity by two')
    require(2**98 < 7**35, 'h2(1/8)<11/20')
    controls()

    outputs = []
    base = [(i+1)*43//105-i*43//105 for i in range(105)]
    slots = [i for i, t in enumerate(base) if t]
    outputs.append(context_test(105, 43, {63}, (1, 2, 3, 10, 30, 51)))
    for r in (0, 2, 5, 21):
        chosen = {slots[(j*len(slots))//r] for j in range(r)} if r else set()
        outputs.append(context_test(105, 43, chosen, (1, 3, 10, 30, 51)))
    remainder = finite_remainder()
    require(remainder['positive_conductor_skeletons'] == 724
            and remainder['full_conductor_words'] == 44694, 'finite remainder coverage')
    print(json.dumps({'context_tests': outputs, 'one_minority_remainder': remainder}, indent=2))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

"""L558 leg B: the C(eps,v) fiber classification, partition, and density.

Attacks the classification clauses of part (i): that the fibers (maximal
constancy classes) of the JUMP_X1 read vector D(t) on t >= 2 are exactly
C(eps,v) = {t == eps + 2^v mod 2^(v+1)}, that the C(eps,v) partition
Z \\ {0,1}, the exact per-class vectors, the density 2^-(v+1), the
(t mod 2, nu2(t(t-1))) determination, and the C(1,1) instance.

D(t) is computed from DIRECT big-integer valuations of 3^j -+ 1 (the vector
formula itself is verified against forward simulation in leg A up to t=400
and spot-simulated here at four larger t). Fibers are extracted empirically
by grouping equal vectors — the leg does not presuppose the claimed classes
when grouping — then compared exactly against the claimed classes.

Failing inputs exist: a t whose vector escaped its claimed class, two classes
sharing a vector, an integer outside {0,1} missed by every class, or a class
count off by more than the exact floor-formula allows would each fail a
named check.

Exact arithmetic: integers and Fractions only.
"""

import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Check, k_horizon, nu2, u_reads, window_affine

TFIB = 4096
VMAX = 13           # 2^(13+1) > 2*TFIB, enough to classify the whole window


def main():
    c = Check("l558-B")
    pow3 = [1]
    for _ in range(TFIB + 2):
        pow3.append(pow3[-1] * 3)
    lm = [None] + [nu2(pow3[j] - 1) for j in range(1, TFIB + 2)]
    lp = [None] + [nu2(pow3[j] + 1) for j in range(1, TFIB + 2)]

    def vec(t):
        return (-1, 1, 1 + lm[t - 1], 1 + lp[t - 1], 1 + lm[t])

    # Tie the vector formula to actual windows at four larger parameters.
    def sim_vec(t):
        x0 = 2 * ((1 << t) - 1)
        _, e = window_affine(x0, k_horizon(x0))
        a, b = u_reads(x0), u_reads(e)
        return tuple(y - x for x, y in zip(a, b))

    c.ok("formula==simulation at t in {1000, 2048, 4095, 4096}",
         all(vec(t) == sim_vec(t) for t in (1000, 2048, 4095, 4096)))

    # Empirical fibers on [2, TFIB]: group equal vectors, no class assumed.
    fibers = defaultdict(list)
    for t in range(2, TFIB + 1):
        fibers[vec(t)].append(t)

    def class_members(eps, v, lo, hi):
        base = eps + (1 << v)
        mod = 1 << (v + 1)
        first = base if base >= lo else base + ((lo - base + mod - 1) // mod) * mod
        return list(range(first, hi + 1, mod))

    # Every empirical fiber must be exactly one claimed class intersection,
    # with the claimed per-parity vector.
    fib_ok = True
    seen_classes = set()
    for vector, ts in fibers.items():
        t0 = ts[0]
        eps = t0 % 2
        v = nu2(t0 - eps)
        expected = ((-1, 1, 3 + v, 2, 2) if eps == 1 else (-1, 1, 2, 3, 3 + v))
        fib_ok &= vector == expected
        fib_ok &= ts == class_members(eps, v, 2, TFIB)
        seen_classes.add((eps, v))
    c.ok(f"each empirical fiber on [2,{TFIB}] is exactly one C(eps,v) "
         "intersection carrying its claimed parity-split vector", fib_ok)
    c.ok("distinct fibers carry distinct vectors (grouping is by vector)",
         len(fibers) == len(seen_classes))
    c.ok("C(1,1) fiber is exactly t==3 mod 4 with vector (-1,1,4,2,2)",
         fibers.get((-1, 1, 4, 2, 2), []) == list(range(3, TFIB + 1, 4)))

    # Determination by (t mod 2, nu2(t(t-1))).
    inv = {}
    det_ok = True
    for t in range(2, TFIB + 1):
        key = (t % 2, nu2(t * (t - 1)))
        if key in inv:
            det_ok &= inv[key] == vec(t)
        else:
            inv[key] = vec(t)
    det_pairs = len({(k, v) for k, v in inv.items()})
    c.ok(f"D(t) is a function of (t mod 2, nu2(t(t-1))) on [2,{TFIB}] "
         f"({det_pairs} distinct keys), and distinct keys give distinct vectors",
         det_ok and len(set(inv.values())) == len(inv))

    # Partition of Z \ {0,1} on a symmetric window, negatives included.
    part_ok = True
    missed = []
    for t in range(-TFIB, TFIB + 1):
        hits = [(eps, v) for eps in (0, 1) for v in range(1, VMAX + 1)
                if (t - (eps + (1 << v))) % (1 << (v + 1)) == 0]
        if t in (0, 1):
            part_ok &= hits == []
        elif len(hits) != 1:
            missed.append(t)
    c.ok(f"C(eps,v) with v<={VMAX} hit each t in [-{TFIB},{TFIB}]\\{{0,1}} "
         "exactly once and miss 0 and 1", part_ok and missed == [])

    # Exact density: |C(eps,v) cap [1,N]| within 1 of N * 2^-(v+1), and the
    # densities sum to 1.
    N = 1 << 20
    dens_ok = True
    for eps in (0, 1):
        for v in range(1, 9):
            base, mod = eps + (1 << v), 1 << (v + 1)
            count = (N - base) // mod + 1 if base <= N else 0
            dens_ok &= abs(Fraction(count) - Fraction(N, mod)) <= 1
    total = 2 * sum(Fraction(1, 1 << (v + 1)) for v in range(1, 60))
    c.ok(f"class counts in [1,2^20] match N*2^-(v+1) within 1 (v<=8), and "
         "densities sum to 1 - 2^-59 under truncation at v=59",
         dens_ok and total == 1 - Fraction(1, 1 << 59))

    return c.finish()


if __name__ == "__main__":
    sys.exit(main())

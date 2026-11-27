"""First test: repeated source blocks, with both clocks checked exactly.

The finite panels do not give a bridge for all run lengths or mixed inputs.
"""

from fractions import Fraction as F
from affine_checks import affine, compose, comps, cover, fixed, cycle


def carry(w):
    C = 0
    A = 0
    for b in w:
        C = 3 * C + 2**A
        A += b
    return C


def anchor(a, t, k):
    u = (2,) * a + (1,) * t
    n, A = (k * len(u), k * sum(u))
    D = 2**A - 3**n
    scale = (fixed(u) - 1) * D
    if not scale.denominator == 1:
        raise RuntimeError("Failed obligation: scale.denominator == 1")
    scale = int(scale)
    odd = scale
    for p in (2, 3):
        while odd % p == 0:
            odd //= p
    cand = []
    tested = 0
    for v in comps(A, n):
        tested += 1
        num = carry(v) - D
        if num > 0 and num % odd == 0:
            cand.append(F(num, scale))
    if not len(cand) == len(set(cand)):
        raise RuntimeError("Failed obligation: len(cand) == len(set(cand))")
    return (u, cand, tested)


def main():
    for k, limit in [(2, 4), (3, 2)]:
        all_nonrot = []
        for a in range(1, limit + 1):
            for t in range(1, limit + 1):
                u, candidates, tested = anchor(a, t, k)
                kept = []
                for lam in candidates:
                    if all(
                        (
                            cover(lam, a + r, t + s, k)
                            for r in range(3)
                            for s in range(3)
                        )
                    ):
                        v = cover(lam, a, t, k)
                        H = (lam, 1 - lam)
                        if not compose(affine(v), H) == compose(H, affine(u * k)):
                            raise RuntimeError(
                                "Failed obligation: compose(affine(v), H) == compose(H, affine(u * k))"
                            )
                        for r in range(3):
                            for s in range(3):
                                root = cover(lam, a + r, t + s, 1)
                                if not root is not None:
                                    raise RuntimeError(
                                        "Failed obligation: root is not None"
                                    )
                                if not cover(lam, a + r, t + s, k) == root * k:
                                    raise RuntimeError(
                                        "Failed obligation: cover(lam, a + r, t + s, k) == root * k"
                                    )
                        kept.append(lam)
                rot = {F(3, 4) ** j for j in range(0, 2 * a + 1)}
                nonrot = sorted(set(kept) - rot)
                all_nonrot.extend(((a, t, l) for l in nonrot))
                print(
                    "k,a,t",
                    k,
                    a,
                    t,
                    "words",
                    tested,
                    "free",
                    len(candidates),
                    "3x3_kept",
                    sorted(kept),
                    "nonrot",
                    nonrot,
                    flush=True,
                )
        print("k", k, "nonrotation panel survivors", all_nonrot, flush=True)
    bad = (2,) * 5 + (1,) * 4 + (2,) * 4 + (1,) * 3
    if not fixed(bad) < 0:
        raise RuntimeError("Failed obligation: fixed(bad) < 0")
    good = (2,) * 6 + (1,) * 4 + (2,) * 4 + (1,) * 3
    xs = cycle(good)
    lam = F(121, 256)
    vs = cover(lam, 6, 4) + cover(lam, 4, 3)
    ys = cycle(vs)
    print(
        "source-conditioned replacement input",
        good,
        "min_source",
        min(xs),
        "min_phase",
        xs.index(min(xs)),
        "min_target",
        min(ys),
        "denominator",
        fixed(good).denominator,
        flush=True,
    )


if __name__ == "__main__":
    main()

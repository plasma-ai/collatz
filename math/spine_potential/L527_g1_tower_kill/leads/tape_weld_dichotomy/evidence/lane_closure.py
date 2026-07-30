"""CONVERGE 5.10, result N4 -- the tape lane's re-encoding program is exhausted.

The rung numerators X_j are coherent:  X_j === -3^{K_j - K_{j+1}} X_{j+1}
(mod 2^{A_j}), and that relation is EQUIVALENT to prefix compatibility of the
inverse-cylinder residues R_{A_j}.  With Lemma 1 (prefix <-> X_j bijective at
each rung), the whole family (X_j)_j is a bijective re-encoding of nu(w).  So no
functional of the family carries information beyond nu(w) itself, and the
tail-fed lift rule the weld dichotomy leaves open cannot be built from bridge
data alone.

Every check is exit-determining.
"""

from __future__ import annotations

import sys


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


RUNGS = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665)]


def sgn(n: int) -> int:
    return 1 if n > 0 else (-1 if n < 0 else 0)


def eps_of(A: int, K: int) -> int:
    return sgn((1 << A) - 3**K)


def cond(A: int, K: int) -> int:
    return abs((1 << A) - 3**K)


def residue(bits, N: int) -> int:
    mod = 1 << N
    c, o = 0, 0
    for n in range(N):
        if bits(n):
            c = (3 * c + (1 << n)) % mod
            o += 1
        c %= mod
    return (-c * pow(pow(3, o, mod), -1, mod)) % mod


def numerator(bits, A: int, K: int) -> int:
    mod = 1 << A
    return residue(bits, A) * (cond(A, K) % mod) % mod


# ---- N4(i): the convergent signs alternate --------------------------------

signs = [eps_of(A, K) for (A, K) in RUNGS]
check(all(signs[i] == -signs[i + 1] for i in range(len(signs) - 1)),
      "N4(i) the convergent conductor signs alternate along the ladder",
      f"eps = {signs}")

# ---- N4(ii): the coherence relation, over a word family ------------------


def finite_support(mask: int):
    return lambda n: (mask >> n) & 1 if n < 12 else 0


def periodic11(mask: int):
    return lambda n: (mask >> (n % 11)) & 1


FAM = ([("fs", m, finite_support(m)) for m in range(0, 1 << 12, 7)]
       + [("p11", m, periodic11(m)) for m in range(0, 1 << 11, 5)])

bad = None
cells = 0
for kind, m, wb in FAM:
    for i in range(len(RUNGS) - 1):
        A, K = RUNGS[i]
        A2, K2 = RUNGS[i + 1]
        mod = 1 << A
        want = (-pow(3, K2 - K, mod) if K2 >= K
                else -pow(pow(3, K - K2, mod), -1, mod))
        # -3^{K_j - K_{j+1}} = -(3^{K_{j+1}-K_j})^{-1}
        twist = pow(pow(3, K2 - K, mod), -1, mod)
        lhs = numerator(wb, A, K)
        rhs = (-twist) * numerator(wb, A2, K2) % mod
        cells += 1
        if lhs != rhs:
            bad = (kind, m, (A, K), (A2, K2), lhs, rhs)
            break
        del want
    if bad:
        break
check(bad is None,
      "N4(ii) coherence: X_j === -3^{K_j-K_{j+1}} X_{j+1} (mod 2^{A_j})",
      f"{cells} consecutive-rung cells over {len(FAM)} words"
      if bad is None else str(bad))

# ---- N4(iii): the relation is EQUIVALENT to prefix compatibility of R ----
# i.e. it holds for a family (x_j) iff x_j D_j^{-1} is prefix-compatible.
bad = None
cells = 0
for kind, m, wb in FAM[:200]:
    for i in range(len(RUNGS) - 1):
        A, K = RUNGS[i]
        A2, K2 = RUNGS[i + 1]
        mod, mod2 = 1 << A, 1 << A2
        r1 = numerator(wb, A, K) * pow(cond(A, K) % mod, -1, mod) % mod
        r2 = numerator(wb, A2, K2) * pow(cond(A2, K2) % mod2, -1, mod2) % mod2
        cells += 1
        if r1 != r2 % mod or r1 != residue(wb, A):
            bad = (kind, m, (A, K), (A2, K2))
            break
    if bad:
        break
check(bad is None,
      "N4(iii) unwinding the twist returns exactly prefix compatibility of R",
      f"{cells} cells; X_j D_j^{{-1}} = R_{{A_j}} = R_{{A_{{j+1}}}} mod 2^{{A_j}}"
      if bad is None else str(bad))

# ---- N4(iv): a coherent family is determined by, and determines, nu ------
# Exhaustive at the two shallowest rungs: the map prefix -> (X_3, X_4) is
# injective, and X_4 alone already determines X_3 through the twist.
A3, K3 = RUNGS[0]
A4, K4 = RUNGS[1]
pairs = set()
determined = True
for mask in range(1 << A4):
    bits = tuple((mask >> i) & 1 for i in range(A4))
    wb = lambda n, b=bits: b[n]
    x3, x4 = numerator(wb, A3, K3), numerator(wb, A4, K4)
    pairs.add((x3, x4))
    mod = 1 << A3
    twist = pow(pow(3, K4 - K3, mod), -1, mod)
    if x3 != (-twist) * x4 % mod:
        determined = False
check(len(pairs) == (1 << A4) and determined,
      "N4(iv) exhaustive at A=19: prefix -> (X_3, X_4) injective and X_4 alone "
      "determines X_3",
      f"{len(pairs)} distinct pairs over {1 << A4} prefixes; twist relation "
      f"holds at every one")

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")

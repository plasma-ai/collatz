"""Exact whole-run common-trunk formula and retained-energy nonclosure.

The formula is valid for every even n>2, not an independent cone of profile
coordinates. Tests below check all profile rows and each actual run guard.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from util.energies import cd, exit_odd, qenergy

HERE = Path(__file__).resolve().parents[1] / "assets"


def signed_word(n, H):
    out = [0] * (H + 1)
    if n:
        for h, d in enumerate(bin(n)[2:], 1):
            out[h] = 1 - 2 * int(d)
    return out


@lru_cache(maxsize=2000)
def profile(n):
    H = n.bit_length()
    out = [0] * (H + 1)
    while n:
        s = signed_word(n, H)
        out = [a + b for a, b in zip(out, s)]
        n //= 3
    return tuple(out)


def qstate(n):
    return cd.model.observations(n)[0][0] if n else 0


def run_data(n):
    cd.require(n > 2 and n % 2 == 0, "even nonhalt run source")
    k = cd.model.valuation(n + 2) - 1
    u = (n + 2) >> (k + 1)
    e = 3**k * u - 1
    cd.require((e, k) == exit_odd(n // 2), "actual composed exit and odd clock")
    H = max(n.bit_length(), e.bit_length())
    base = profile(u - 1)
    B = list(base) + [0] * (H + 1 - len(base))
    P = list(profile(n))
    P += [0] * (H + 1 - len(P))
    Y = list(profile(e))
    Y += [0] * (H + 1 - len(Y))
    D = [a - b for a, b in zip(P, B)]
    I = [0] * (H + 1)
    for j in range(1, k + 1):
        s = signed_word(3**j * u - 1, H)
        I = [a + b for a, b in zip(I, s)]
    cd.require(
        Y == [b + i for b, i in zip(B, I)], "exact insertion profile of the odd run"
    )
    # Recover D by actually deleting the last k+1 bits from every row.
    deletion = [0] * (H + 1)
    row = n
    while row:
        old = signed_word(row, H)
        new = signed_word(row >> (k + 1), H)
        deletion = [a + b - c for a, b, c in zip(deletion, old, new)]
        row //= 3
    cd.require(D == deletion, "common source trunk from literal simultaneous deletions")
    cd.require(
        qenergy(n)
        == tuple(sum(h**p * P[h] ** 2 for h in range(2, H + 1)) for p in (0, 1)),
        "independent source-energy recomputation",
    )
    for p in (0, 1):
        diff = sum(
            h**p * (2 * B[h] * (D[h] - I[h]) + D[h] ** 2 - I[h] ** 2)
            for h in range(2, H + 1)
        )
        cd.require(
            diff == qenergy(n)[p] - qenergy(e)[p], "common-trunk energy identity"
        )
    target = qstate(u - 1)
    table = cd.model.transition_table()
    for _ in range(k):
        target = table[target][2]
    cd.require(target == qstate(e), "literal target-state append formula")
    if k >= 8:
        cd.require(target == 41, "long odd run target reset")
    return {
        "source": n,
        "target": e,
        "k": k,
        "u": u,
        "source_q": qstate(n),
        "target_q": target,
        "H": [n.bit_length(), e.bit_length()],
        "Q": [qenergy(n), qenergy(e)],
    }


def check():
    table = cd.model.transition_table()
    for q in range(len(table)):
        target = q
        for _ in range(8):
            target = table[target][2]
        cd.require(target == 41, "all-state eight-digit reset")
    tested = 0
    for n in range(4, 2000, 2):
        if n % 3:
            run_data(n)
            tested += 1
    for k in (8, 9, 16, 31, 64, 127):
        for u in (1, 3, 5, 17, 65):
            n = (1 << (k + 1)) * u - 2
            if n % 3:
                run_data(n)
                tested += 1
    seen = {}
    collision = None
    for n in range(2, 200000, 2):
        if n % 3 == 0:
            continue
        f = (*cd.model.observations(n)[0], *qenergy(n))
        if f in seen:
            m = seen[f]
            deltas = [
                tuple(a - b for a, b in zip(qenergy(x), qenergy(x // 2)))
                for x in (m, n)
            ]
            if deltas[0] != deltas[1]:
                collision = {
                    "sources": [m, n],
                    "returned_source_data": f,
                    "deletion_flux": deltas,
                    "halves": [m // 2, n // 2],
                    "half_Q": [qenergy(m // 2), qenergy(n // 2)],
                    "exits": [exit_odd(m // 2), exit_odd(n // 2)],
                }
                break
        else:
            seen[f] = n
    out = {
        "all_state_reset": True,
        "literal_run_tests": tested,
        "flux_nonclosure": collision,
    }
    return out

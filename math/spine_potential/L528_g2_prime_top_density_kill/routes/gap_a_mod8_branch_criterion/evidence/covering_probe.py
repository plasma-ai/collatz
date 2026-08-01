"""The covering probe for (COVER-Q).

(ENTROPY) predicts Z(B) = Theta(B) but is a first-moment heuristic.  The single
statement that would upgrade it to a theorem is a COVERING statement:

    (COVER-Q)  the terminal carrier states xi_n of B=1 event words of cylinder
               cost <= Q cover the legal residues mod 2^M once
               0.2556*Q exceeds M by a fixed margin.

With (COVER-Q) in hand, EVENT-UNIVERSALITY's exponential steering price is
replaced by a LINEAR one: steer into rho_H at prefix cost O(Q_H), giving
Z(B) = Omega(B) as a theorem and killing (MIN-FLOOR)(iii)'s o(B) hypothesis
outright.

This probe measures the coverage directly.  It is evidence about a finite
combinatorial question, not about orbits.
"""

import math
import sys

FAIL = []


def check(name, cond, detail=""):
    if not cond:
        FAIL.append(name)
    print(f"[{'ok' if cond else 'FAIL'}] {name}{(' :: ' + detail) if detail else ''}")


ROOT = (107, 7, 0, 8)


def step(state, h):
    m, K, L, xi = state
    q = 3 * h + 2
    mod = 1 << q
    c = ((5 * (1 << (3 * h - 1)) - xi) * pow(pow(3, L + 2, mod), -1, mod)) % mod
    xit = xi + 3 ** (L + 2) * c
    num = 3 ** (2 * h + 1) * xit + (1 << (3 * h - 1))
    return (m + c * (1 << K), K + q, L + 2 * h + 1, num >> q), c


def terminals(QMAX, HCAP=40):
    """All (cost, xi) reachable from the root by words of cost <= QMAX."""
    out = []
    stack = [(ROOT, 0)]
    while stack:
        st, cost = stack.pop()
        h = 1
        while 3 * h + 2 + cost <= QMAX and h <= HCAP:
            nxt, _ = step(st, h)
            out.append((cost + 3 * h + 2, nxt[3]))
            stack.append((nxt, cost + 3 * h + 2))
            h += 1
    return out


print("=" * 72)
print("COVERING PROBE — do reachable terminal states cover residues mod 2^M?")
print("=" * 72)
print("      legal residues mod 2^M: xi = 8 (mod 9) is a mod-9 condition, so")
print("      every residue mod 2^M is a priori legal; the target count is 2^M.")
print()

RATE = -math.log2(0.837619775)          # 0.255633 bits of choice per bit of cost
print(f"      word-choice rate = {RATE:.6f} bits per bit of cylinder cost")
print()
print("      Q    #words   log2#   M    covered/2^M    frac    random-model frac")

rows = []
for QMAX in (30, 40, 50, 60):
    ts = terminals(QMAX)
    n = len(ts)
    for M in (8, 10, 12, 14):
        seen = {xi % (1 << M) for _, xi in ts}
        frac = len(seen) / (1 << M)
        model = 1 - math.exp(-n / (1 << M))
        rows.append((QMAX, n, M, len(seen), frac, model))
        print(f"      {QMAX:3d}  {n:8,}  {math.log2(n):5.2f}  {M:2d}   "
              f"{len(seen):6,}/{1 << M:<6,}  {frac:6.3f}   {model:6.3f}")

# the model that matters: coverage tracks the RANDOM-image prediction, i.e. the
# terminal map behaves like a random map into Z/2^M with no obstruction.
worst = max(abs(f - m) for *_, f, m in rows)
check("coverage tracks the random-image prediction 1 - exp(-n/2^M)",
      worst < 0.06, f"worst |measured - model| = {worst:.4f}")

# and: is coverage FULL once the count comfortably exceeds 2^M?
full = [(Q, M, f) for Q, n, M, s, f, mm in rows if n > 8 * (1 << M)]
print()
print("      rows where #words > 8 * 2^M (the regime (COVER-Q) predicts full):")
for Q, M, f in full:
    print(f"        Q={Q} M={M}: coverage {f:.4f}")
check("in the over-supplied regime coverage exceeds 0.99",
      all(f > 0.99 for _, _, f in full) if full else False,
      str([(Q, M, round(f, 4)) for Q, M, f in full]))

# empirical cost multiplier: smallest Q with (near-)full coverage mod 2^M
print()
print("      smallest cost Q giving >= 99% coverage mod 2^M, vs the")
print("      entropy prediction Q ~ M / 0.2556 = 3.91 M:")
for M in (8, 10, 12):
    hit = None
    for QMAX in range(20, 66, 2):
        ts = terminals(QMAX)
        seen = {xi % (1 << M) for _, xi in ts}
        if len(seen) / (1 << M) >= 0.99:
            hit = QMAX
            break
    print(f"        M={M:2d}: Q_99 = {hit}   entropy prediction {M / RATE:.1f}")

print()
print("=" * 72)
if FAIL:
    print(f"FAILURES ({len(FAIL)}): {FAIL}")
    sys.exit(1)
print("COVERING PROBE PASS")
print("=" * 72)

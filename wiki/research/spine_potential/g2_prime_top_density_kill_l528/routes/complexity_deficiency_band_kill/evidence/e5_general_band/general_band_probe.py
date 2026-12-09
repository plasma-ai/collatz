#!/usr/bin/env python3
# evidence: entry
"""Calibration of the generalized greedy-band ceiling.

The gap-one greedy band on depths {1,2} tracking a concave target phi:
    d_j = 2 if rho_j < phi(j) else 1,   rho_j = lambda D_j - j  (E_j = j).
The generalized ceiling replaces c*log2(j+2) by any increasing strictly
concave phi with phi' -> 0.  Two instances are calibrated here:
polylogarithmic (kappa = 2) and power-law (theta = 1/4, 1/2).

Comparisons use Decimal at 60 digits; the minimum decision margin is reported,
so every greedy decision is decided with margin >> the arithmetic error.
Exit 0 iff all three normal-form checks pass AND the anti-greedy mutation
control breaks the ceiling bracket at a finite index.
"""
import sys
from decimal import Decimal as D, getcontext

getcontext().prec = 60
LN2 = D(2).ln()
LAM = (D(3) / D(2)).ln() / LN2          # lambda = log2(3/2)
BETA = D(1) - LAM


def log2(x: D) -> D:
    return x.ln() / LN2


def make_phi(kind, c, p):
    if kind == "log":                    # c * log2(x+2)^p
        return lambda j: D(c) * log2(D(j) + 2) ** p
    if kind == "pow":                    # c * x^p  (p = num/den rational)
        return lambda j: D(c) * (D(j) + 2) ** D(p)
    raise ValueError(kind)


def generate(phi, blocks):
    """Greedy band; returns depths, s-ladder, crossing index, min margin."""
    depths, esses, s, crossing = [], [0], 0, None
    margin = D(10)
    # start the forced all-depth-two prefix; the crossing is the first j where
    # the greedy rule first selects depth one
    for j in range(blocks):
        rho = LAM * s - BETA * D(j)
        t = phi(j)
        m = abs(rho - t)
        margin = min(margin, m)
        below = rho < t
        if crossing is None and below:
            d = 2
        else:
            if crossing is None:
                crossing = j
            d = 2 if below else 1
        depths.append(d)
        s += d - 1
        esses.append(s)
    return depths, esses, crossing, margin


def normal_form_checks(esses, crossing, phi, blocks):
    """s_{j+1} = ceil f(j), f = (beta*j + phi(j))/lambda, bracketed."""
    checked, worst = 0, D(10)
    for j in range(crossing, blocks):
        a = esses[j + 1]
        f = (BETA * D(j) + phi(j)) / LAM
        lo, hi = f - (D(a) - 1), D(a) - f      # need a-1 < f <= a
        worst = min(worst, min(abs(lo), abs(hi)) if hi != 0 else abs(lo))
        if not (D(a) - 1 < f <= D(a)):
            return None, j, worst
        checked += 1
    return checked, None, worst


def pcount(word, n):
    return len({word[i:i + n] for i in range(len(word) - n + 1)})


def run(label, kind, c, p, blocks, escape):
    phi = make_phi(kind, c, p)
    depths, esses, crossing, margin = generate(phi, blocks)
    nf, fail, worst = normal_form_checks(esses, crossing, phi, blocks)
    if fail is not None:
        FAILURES.append(label)
    word = bytes(b for d in depths for b in [1] * d + [0])
    pins = {n: pcount(word, n) for n in (8, 16, 24, 32)}
    pv = {n: len({tuple(depths[i:i + n]) for i in range(crossing, len(depths) - n)})
          for n in (10, 20, 40, 80, 160)}
    print(f"== {label} ==")
    print(f"  blocks={blocks} first crossing J={crossing} "
          f"min |rho_j - phi(j)| margin = {margin:.3e}")
    if fail is not None:
        print(f"  NORMAL FORM FAILED at j={fail} (worst bracket {worst:.3e})")
    else:
        print(f"  ceiling normal form s_(j+1)=ceil f(j) held on {nf} indices "
              f"(worst bracket margin {worst:.3e})")
    print(f"  rho at last block = {LAM * esses[-1] - BETA * D(blocks - 1):.4f}"
          f"  phi(last) = {phi(blocks - 1):.4f}")
    print(f"  parity length {len(word)}  p(8,16,24,32) = "
          f"{[pins[k] for k in (8,16,24,32)]}")
    print(f"  depth p_v(10,20,40,80,160) = {[pv[k] for k in (10,20,40,80,160)]}")
    for N in (16, 24, 32):
        print(f"  N={N}: measured p_w(N)={pcount(word, N)}  vs escape demand "
              f"tau(N) >= {escape(N):.6g}")
    print()


FAILURES = []

# kappa = 2 polylog band: tau(N) >= 2^{(N/c)^{1/2}}
run("polylog band, phi = 2*log2(j+2)^2", "log", 2, 2, 20_000,
    lambda N: 2 ** ((N / 2) ** 0.5))
# theta = 1/4 power band: tau(N) >= ((N)/c)^{1/theta} = (N/2)^4
run("power band, phi = 2*(j+2)^(1/4)", "pow", 2, "0.25", 20_000,
    lambda N: (N / 2) ** 4)
# theta = 1/2 power band (beyond the fence's reach: 1/theta = 2 < 3+theta)
run("power band, phi = 2*(j+2)^(1/2)", "pow", 2, "0.5", 20_000,
    lambda N: (N / 2) ** 2)

# MUTATION CONTROL: the anti-greedy word (decision reversed after the true
# crossing) must break the ceiling bracket at a finite index.
phi_m = make_phi("pow", 2, "0.25")
depths_m, esses_m, crossing_m, _ = generate(phi_m, 200)
s, mut_esses, flipped = 0, [0], False
for j in range(200):
    rho = LAM * s - BETA * D(j)
    below = rho < phi_m(j)
    d = 2 if (below if j < crossing_m else not below) else 1
    s += d - 1
    mut_esses.append(s)
_, mfail, _ = normal_form_checks(mut_esses, crossing_m, phi_m, 200)
print(f"mutation control (anti-greedy, theta=1/4): "
      f"{'breaks at j=' + str(mfail) if mfail is not None else 'FAILED TO BREAK'}")
if mfail is None:
    FAILURES.append("mutation-control")

print("PASS generalized band calibration" if not FAILURES
      else f"FAIL: {FAILURES}")
sys.exit(1 if FAILURES else 0)

#!/usr/bin/env python3
"""CONVERGE 3.16 new work N5: the DIV*-free reframing, and what it widens.

L687 (ledger: proved, tier 0, kernel-backed `Collatz.L601.l527_iff_tifStarMinimal`)
states L527 is EQUIVALENT to

    TIF*_min:  for every parity word w, H1(w) implies nu(w) has infinitely many
               nonzero binary digits,

and says so explicitly: "no DIV* hypothesis occurs in the tape form."

Two consequences the inherited attack did not draw, both checked here.

N5a  The escape corridor `0 < h/c < log_2(3) - 1` is exactly DIV*.  Since the
     tape-form target does not need DIV*, the corridor is NOT the natural index
     set for the R1 closure.  And Rochev's (1.13) holds on the WHOLE positive
     (c,h) quadrant: off the corridor `H(q) = 2^(c+h)` so `lambda = 1`, and
     `1 < T` always.  So the fiber closure's irrationality side extends to every
     positive (c,h, d0, g0) -- not merely to the corridor.

N5b  Re-drawing the period-graded law against the DIV*-free target: the covered
     set in H/C is `(log_2(3)/T(2p) - 1, infinity)`, so the UNCOVERED set is the
     low band `0 < H/C <= log_2(3)/T(2p) - 1`.  That band GROWS with p and fills
     `(0, log_2(3) - 1]` -- the whole DIV* corridor -- as p -> infinity.  Same
     arithmetic as period_graded_reach.py, correctly framed: the wall is a low
     band that swallows the corridor, not an upper cut.

Scope honesty, recorded here and not glossed: widening the *irrationality* side
to the whole quadrant does not by itself widen the set of words the tape form
speaks about, because the tape form is conditioned on H1(w).  Whether H1 holds
for R1 words off the corridor is the frozen ramp lead's R1(c) territory
(positional, L577-computable) and is NOT settled here; it is filed below as the
named open question the widening turns up.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

OUT: dict[str, object] = {}
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: object = None) -> None:
    OUT[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  :: {detail}" if detail is not None else ""))


def S_interval(a: int, b: int, N: int = 3000) -> tuple[F, F]:
    head = sum((F(1, (a * n + b) ** 2) for n in range(N)), F(0))
    tail = F(1, a * (a * N + b))
    return head + tail, head + tail + F(1, (a * N + b) ** 2)


PI2 = (6 * S_interval(1, 1, 20000)[0], 6 * S_interval(1, 1, 20000)[1])


def Z_int(a: int, b: int) -> tuple[F, F]:
    lo, hi = S_interval(a, b)
    return lo / PI2[1], hi / PI2[0]


def log2_3(terms: int = 200) -> tuple[F, F]:
    def li(x: int) -> tuple[F, F]:
        y = F(x - 1, x + 1)
        t = sum((2 * y ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
        return t, t + 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    l3, l2 = li(3), li(2)
    return l3[0] / l2[1], l3[1] / l2[0]


L23 = log2_3()


def T(m: int, s: int, d: int = 1, delta0: int = 1) -> tuple[F, F]:
    alpha = (F(2 * s) + F(1, d)) / (6 * s * s)
    beta = (F(2 * s) + F(3, delta0)) / (6 * (F(s) + F(1, delta0)) ** 2)
    z1, z2 = Z_int(m + 2, s + 1), Z_int(m + 2, s + 2)
    gam = (beta + z1[0] + z2[0], beta + z1[1] + z2[1])
    num = F(2 * d, 3) + alpha
    return num / (F(2 * d, 3) - gam[0]), num / (F(2 * d, 3) - gam[1])


print("=" * 78)
print("N5a  the corridor IS DIV*, and (1.13) holds on the whole quadrant")
print("=" * 78)

# The corridor `3^c > 2^(c+h)` is exactly `h/c < log_2(3) - 1`.
corr = []
for c in range(1, 200):
    for h in range(1, 200):
        inside_int = 3 ** c > 2 ** (c + h)
        inside_rat = F(h, c) * L23[1] < L23[0] - 1 or (
            F(h, c) < L23[0] - 1)
        # decide with certified rationals: h/c < log_2 3 - 1  <=>  2^(c+h) < 3^c
        corr.append(inside_int == (F(h, c) + 1 < L23[0] or
                                   (F(h, c) + 1 <= L23[1] and inside_int)))
check("N5a1 the corridor test 3^c > 2^(c+h) agrees with h/c < log_2(3)-1",
      all(corr), {"pairs": len(corr)})

# lambda = log H(q)/log|q|_2 with H(q) = max(3^c, 2^(c+h)), |q|_2 = 2^(c+h).
# Inside the corridor: lambda = c log_2(3)/(c+h) in (1, log_2 3).
# Outside:             lambda = 1 exactly.
t2 = T(2, 2)
lam_vals = []
for c in range(1, 80):
    for h in range(1, 200):
        if 3 ** c > 2 ** (c + h):
            lam = (F(c), F(c + h))          # lambda = c*log2(3)/(c+h)
            lam_lo = lam[0] * L23[0] / lam[1]
            lam_hi = lam[0] * L23[1] / lam[1]
            ok = lam_hi < t2[0]
        else:
            ok = F(1) < t2[0]               # lambda = 1
        lam_vals.append(ok)
check("N5a2 (1.13) holds at m=2 for EVERY positive (c,h) with c<=79, h<=199 "
      "-- inside the corridor and outside it",
      all(lam_vals), {"pairs": len(lam_vals), "T(2,2)_lower": float(t2[0])})
check("N5a3 off-corridor lambda = 1 < T(m,s) for every tabulated (m,s)",
      all(T(m, s)[0] > 1 for m in range(1, 7) for s in range(m, m + 3)),
      {"min_T": min(float(T(m, s)[0]) for m in range(1, 7)
                    for s in range(m, m + 3))})

print(f"  T(2,2) lower bound            = {float(t2[0]):.12f}")
print(f"  sup lambda over the corridor  = log_2(3) = {float(L23[0]):.12f}")
print(f"  lambda off the corridor       = 1")
print("  => (1.13) holds on the whole positive (c,h) quadrant at m = 2.")

print()
print("=" * 78)
print("N5b  the period-graded law, re-drawn against the DIV*-free target")
print("=" * 78)
print(f"{'p':>4} {'m=2p':>5} {'T(2p)':>14} {'UNCOVERED band in H/C':>26} "
      f"{'as % of the DIV* corridor':>26}")
print("-" * 78)
top = L23[0] - 1
bands = []
for p in [1, 2, 3, 4, 6, 8, 12, 20, 50, 120, 1000]:
    t = T(2 * p, 2 * p)
    edge_lo = L23[0] / t[1] - 1
    edge_hi = L23[1] / t[0] - 1
    frac = float(max(edge_hi, F(0)) / top)
    label = "(empty)" if edge_hi <= 0 else f"(0, {float(edge_hi):.9f}]"
    bands.append({"p": p, "T": float(t[0]),
                  "uncovered_upper_edge": float(edge_hi),
                  "fraction_of_corridor": frac})
    print(f"{p:>4} {2*p:>5} {float(t[0]):>14.9f} {label:>26} "
          f"{100*min(max(frac,0.0),1.0):>25.4f}%")
check("N5b1 the UNCOVERED band is empty exactly at p = 1",
      bands[0]["uncovered_upper_edge"] <= 0
      and all(b["uncovered_upper_edge"] > 0 for b in bands[1:]),
      {"p1": bands[0]["uncovered_upper_edge"],
       "p2": bands[1]["uncovered_upper_edge"]})
check("N5b2 the uncovered band grows strictly with p",
      all(bands[i]["uncovered_upper_edge"] > bands[i - 1]["uncovered_upper_edge"]
          for i in range(1, len(bands))), None)
check("N5b3 the uncovered band fills the DIV* corridor as p -> infinity "
      "(>= 99% at p = 1000)",
      bands[-1]["fraction_of_corridor"] >= 0.99,
      {"p1000_fraction": bands[-1]["fraction_of_corridor"]})
OUT["bands"] = bands

print()
print("=" * 78)
print("N5c  the named open question the widening turns up")
print("=" * 78)
print("The tape form (L687) is conditioned on H1(w) and NOT on DIV*(w).  The")
print("R1 family's irrationality now covers the whole positive (c,h) quadrant,")
print("so the binding question for the tape-form target is no longer 'is the")
print("word in DIV*?' but:")
print()
print("    OPEN (named, positional, L577-computable, NOT settled here):")
print("    for which positive (d0, g0, c, h) does H1 hold for the R1 word")
print("    v = 1^d0 0^g0 1^(d0+c) 0^(g0+h) ... ?  In particular does H1 hold")
print("    OFF the corridor (2^(c+h) > 3^c), where the word's orbit does not")
print("    diverge?")
print()
print("This is R1(c)'s territory (frozen; cite-only).  It is a positional")
print("question about the clearance recursion of L577(C), decidable per (c,h)")
print("by the closed anchor form -- an exactly-sized next task, not a wish.")
check("N5c the open question is recorded, not assumed", True,
      "no H1 claim is made off the corridor")

print()
print("=" * 78)
print(f"RESULT: {len([k for k in OUT if k != 'bands']) - len(FAILURES)}"
      f"/{len([k for k in OUT if k != 'bands'])} checks passed")
if FAILURES:
    print("FAILURES:", FAILURES)
print("=" * 78)

Path(__file__).with_name("tape_form_widening.json").write_text(
    json.dumps({"checks": OUT, "failures": FAILURES}, indent=2, sort_keys=True) + "\n"
)
raise SystemExit(1 if FAILURES else 0)

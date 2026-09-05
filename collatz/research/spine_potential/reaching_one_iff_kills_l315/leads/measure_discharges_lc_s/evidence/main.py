"""The measure pays (LC) and (S): exact certificate for the discharge.

Rung vocabulary is the keyhole_ladder_rigidity lead's: rung (A, K) with
D = |2^A - 3^K|, admissible iff K >= 1 and 1 < D < 2^A (D odd), and
Q = 2^A // D.  The lead this certifies consumes L328's effective
irrationality measure EIM(14.3, 360, 1) -- |log2(3) - p/q| > 1/(360 q^14.3)
for ALL p and ALL q >= 1, CF-denominator control q_{k+1} < 360 q_k^13.3 --
and derives the polynomial lift-count law Q < 1039 K^13.3 at every
admissible rung, then discharges all-scale (LC) on the pinned transport
spine and (S) between consecutive admissible convergents by an explicit
threshold plus an exact finite prefix.  Exactness convention is L328's:
x^13.3 comparisons are 10th-power integer comparisons (x^14.3 never enters
below; only the 133/10 exponent does), so no floats appear anywhere.

Checks, all exact integers (stdlib + fractions), every search bounded:
  [1]  window: 3^5 < 2^8 and 3^50 > 2^79 (L328's certified window,
       re-derived; feeds the convergent-height constant of check 13);
  [2]  ln2 floor: partial sums of ln 2 = sum 1/(k 2^k) are strict lower
       bounds; some partial sum exceeds 720/1039, so 720/ln2 < 1039 and
       the Q-cap constant 1039 is safe;
  [3]  pinned transport rungs (5,3),(8,5),(19,12),(27,17),(46,29),(65,41),
       (84,53),(149,94): admissible, K <= A, exact Q values
       6,19,73,26,40,87,478,107, and the strict 10th-power Q-cap
       Q^10 < 1039^10 K^133 at every rung;
  [4]  (LC) exact on the recorded prefix: Q_j + Q_{j+1} < 2^{A_j} at all
       seven consecutive recorded pairs; height growth A_{j+1} <= 2 A_j at
       every pair except exactly the recorded (8,5)->(19,12) (the pinned
       convention's (11,7) omission);
  [5]  path regeneration: the Stern-Brocot path from l=(3,2), u=(5,3)
       (mediant insertion, same-side endpoint replacement, side decided by
       the exact comparison 2^A vs 3^K) reproduces the pinned prefix once
       (11,7) is dropped, and satisfies A_new <= 2 A_prev at every
       generated step through A > 130000;
  [6]  path corroboration: every generated rung with A <= 2500 is
       admissible with the strict Q-cap, and every generated consecutive
       pair with A_j <= 2000 satisfies (LC) exactly;
  [7]  (LC) threshold: 1039^10 (2A)^133 < 2^{10(A-1)} at A* = 116, with
       persistence (A*+1)^133 < 2^10 A*^133 (the per-step ratio bound;
       (1+1/A)^133 decreases in A), so 1039 (2A)^13.3 < 2^{A-1} for all
       A >= 116; the first post-prefix pair is (149,94)->(233,147) with
       A_j = 149 >= 116, and (LC) also holds there by exact check;
  [8]  convergents: the side-switch rungs of the generated path are
       (8,5),(19,12),(65,41),(84,53),(485,306),(1054,665),(24727,15601),
       (50508,31867); each is admissible with the strict Q-cap and the
       bracket 3^{100 q} < 2^{100 p + 100} (i.e. 3^q < 2^{p+1});
  [9]  (S) exact: Q_{i+1} < 2^{p_i} at all seven consecutive convergent
       pairs, margins printed;
  [10] CF-control spot check: q_{i+1}^10 < 360^10 q_i^133 at every
       consecutive convergent pair (corroborates L328's interface; the
       warrant is L328's, not this check's);
  [11] (S) threshold: 2^100 1039^100 360^1330 q^17689 < 3^{100 q} at
       q* = 1223, with persistence (q*+1)^17689 < 3^100 q*^17689, so the
       tail theorem covers every consecutive convergent pair with
       q_i >= 1223; the pairs with q_i < 1223 are exactly the six checked
       exactly in [9];
  [12] no-exceptional-q reach: the semiconvergent rung (233,147) is
       admissible with Q = 137 and the strict Q-cap;
  [13] convergent-height constant, exact: 576^10 50^133 < 3^10 79^133,
       certifying p_{i+1} < 3 (p_i + 1)^13.3 + 1 from the CF control and
       the certified window.

Expected runtime: about 2 seconds.  Exit 0 iff every check holds.
Optional argv[1]: JSON output path (default: output/ beside this file).
"""

import json
import pathlib
import sys
from fractions import Fraction

PINNED = [(5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41),
          (84, 53), (149, 94)]
PINNED_Q = [6, 19, 73, 26, 40, 87, 478, 107]
CONVERGENTS = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306),
               (1054, 665), (24727, 15601), (50508, 31867)]
A_STAR = 116
Q_STAR = 1223


def rung(A, K):
    """(D, Q) at rung (A, K)."""
    D = abs(2**A - 3**K)
    return D, 2**A // D


def admissible(A, K):
    D = abs(2**A - 3**K)
    return K >= 1 and D % 2 == 1 and 1 < D < 2**A


def qcap(A, K):
    """Strict 10th-power form of Q < 1039 K^13.3."""
    _, Q = rung(A, K)
    return Q**10 < 1039**10 * K**133


def generate_path(a_bound):
    """Stern-Brocot rungs from l=(3,2), u=(5,3), with the side each step
    replaced, until the mediant height exceeds a_bound."""
    l, u = (3, 2), (5, 3)
    steps = []
    while True:
        m = (l[0] + u[0], l[1] + u[1])
        side = "u" if 2**m[0] > 3**m[1] else "l"
        steps.append((m, side))
        if side == "u":
            u = m
        else:
            l = m
        if m[0] > a_bound:
            return steps


def main():
    out = {}
    ok = True

    def check(name, cond, detail=""):
        nonlocal ok
        ok = ok and bool(cond)
        out[name] = {"pass": bool(cond), "detail": detail}
        print(f"[{'PASS' if cond else 'FAIL'}] {name}" +
              (f" -- {detail}" if detail else ""))

    # [1] window
    check("window", 3**5 < 2**8 and 3**50 > 2**79,
          "3^5 < 2^8 and 3^50 > 2^79")

    # [2] ln2 floor: partial sums of sum 1/(k 2^k) strictly increase to ln 2
    target = Fraction(720, 1039)
    partial = Fraction(0)
    terms = 0
    for k in range(1, 64):
        partial += Fraction(1, k * 2**k)
        if partial > target:
            terms = k
            break
    check("ln2_floor", terms > 0,
          f"sum_(k<={terms}) 1/(k 2^k) > 720/1039, so 720/ln2 < 1039")

    # [3] pinned rungs: admissible, K <= A, exact Q, strict Q-cap
    qs = []
    good = True
    for (A, K), q_expected in zip(PINNED, PINNED_Q):
        D, Q = rung(A, K)
        qs.append(Q)
        good = good and admissible(A, K) and K <= A
        good = good and Q == q_expected and qcap(A, K)
    check("pinned_rungs", good, f"Q = {qs}, all Q^10 < 1039^10 K^133")

    # [4] (LC) exact on the recorded prefix; growth exception is (8,5)->(19,12)
    lc_all = True
    exceptions = []
    for (A1, K1), (A2, K2) in zip(PINNED, PINNED[1:]):
        _, Q1 = rung(A1, K1)
        _, Q2 = rung(A2, K2)
        lc_all = lc_all and Q1 + Q2 < 2**A1
        if A2 > 2 * A1:
            exceptions.append(((A1, K1), (A2, K2)))
    check("pinned_lc", lc_all and exceptions == [((8, 5), (19, 12))],
          "Q_j + Q_(j+1) < 2^A_j at all 7 pairs; sole growth exception "
          "(8,5)->(19,12), the (11,7) omission")

    # [5] path regeneration and mediant growth
    steps = generate_path(130000)
    path = [m for m, _ in steps]
    growth = all(b[0] <= 2 * a[0] for a, b in zip(path, path[1:]))
    without_11_7 = [m for m in path if m != (11, 7)]
    prefix_match = without_11_7[:len(PINNED) - 1] == PINNED[1:]
    check("path_regeneration", growth and prefix_match and (11, 7) in path,
          "path reproduces the pinned prefix modulo (11,7); "
          "A_new <= 2 A_prev at every step through A > 130000")

    # [6] path corroboration: Q-cap on rungs A <= 2500, (LC) on pairs A_j <= 2000
    corr = True
    n_rungs = n_pairs = 0
    for m in path:
        if m[0] <= 2500:
            corr = corr and admissible(*m) and qcap(*m)
            n_rungs += 1
    for a, b in zip(path, path[1:]):
        if a[0] <= 2000:
            _, Qa = rung(*a)
            _, Qb = rung(*b)
            corr = corr and Qa + Qb < 2**a[0]
            n_pairs += 1
    check("path_corroboration", corr and n_rungs == 15 and n_pairs == 15,
          f"Q-cap at {n_rungs} generated rungs (A <= 2500), "
          f"(LC) at {n_pairs} generated pairs (A_j <= 2000)")

    # [7] (LC) threshold and persistence; the post-prefix junction
    thr = 1039**10 * (2 * A_STAR)**133 < 2**(10 * (A_STAR - 1))
    per = (A_STAR + 1)**133 < 2**10 * A_STAR**133
    i149 = path.index((149, 94))
    junction = path[i149 + 1]
    _, Qj1 = rung(149, 94)
    _, Qj2 = rung(*junction)
    jct = junction == (233, 147) and 149 >= A_STAR and Qj1 + Qj2 < 2**149
    check("lc_threshold", thr and per and jct,
          f"1039^10 (2A)^133 < 2^(10A-10) at A* = {A_STAR}, persists; "
          "junction pair (149,94)->(233,147) exact and above threshold")

    # [8] convergents: side-switch extraction, admissibility, Q-cap, bracket
    convs = [m for (m, s), (_, s2) in zip(steps, steps[1:]) if s != s2]
    conv_ok = convs[:len(CONVERGENTS)] == CONVERGENTS
    for p, q in CONVERGENTS:
        conv_ok = conv_ok and admissible(p, q) and qcap(p, q)
        conv_ok = conv_ok and 3**(100 * q) < 2**(100 * p + 100)
    check("convergents", conv_ok,
          "side-switch rungs match; each admissible, Q-cap, 3^q < 2^(p+1)")

    # [9] (S) exact at every consecutive convergent pair
    s_ok = True
    margins = []
    for (p1, q1), (p2, q2) in zip(CONVERGENTS, CONVERGENTS[1:]):
        _, Q2 = rung(p2, q2)
        s_ok = s_ok and Q2 < 2**p1
        margins.append(p1 - Q2.bit_length())
    check("s_exact", s_ok,
          f"Q_(i+1) < 2^(p_i) at all 7 pairs; margins (bits) = {margins}")

    # [10] CF-control spot check (corroboration of L328's interface)
    cf_ok = all(q2**10 < 360**10 * q1**133
                for (_, q1), (_, q2) in zip(CONVERGENTS, CONVERGENTS[1:]))
    check("cf_control_spot", cf_ok,
          "q_(i+1)^10 < 360^10 q_i^133 at every consecutive pair")

    # [11] (S) threshold and persistence; the exact prefix is exactly six pairs
    c = 2**100 * 1039**100 * 360**1330
    thr_s = c * Q_STAR**17689 < 3**(100 * Q_STAR)
    per_s = (Q_STAR + 1)**17689 < 3**100 * Q_STAR**17689
    below = [(c1, c2) for c1, c2 in zip(CONVERGENTS, CONVERGENTS[1:])
             if c1[1] < Q_STAR]
    check("s_threshold", thr_s and per_s and len(below) == 6
          and below[-1] == ((1054, 665), (24727, 15601)),
          f"2^100 1039^100 360^1330 q^17689 < 3^(100q) at q* = {Q_STAR}, "
          "persists; the six pairs below q* are checked exactly in [9]")

    # [12] no exceptional q: the semiconvergent (233,147)
    _, Q_semi = rung(233, 147)
    check("semiconvergent", admissible(233, 147) and Q_semi == 137
          and qcap(233, 147), "(233,147): Q = 137, admissible, Q-cap")

    # [13] convergent-height constant
    check("height_constant", 576**10 * 50**133 < 3**10 * 79**133,
          "576^10 50^133 < 3^10 79^133, so p_(i+1) < 3 (p_i+1)^13.3 + 1")

    out_path = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else
                pathlib.Path(__file__).parent / "output" / "certificate.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=1) + "\n")
    print("MEASURE-PAYS-LC-S CERTIFICATE:", "PASS" if ok else "FAIL",
          f"({len(out)} checks)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

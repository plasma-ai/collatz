#!/usr/bin/env python3
"""V12 independent attack on L235 (Theorem BA repaired pin).

Second-route verification, sharing NO series, code, or interval
helpers with evidence/main.py:

- ln 2 = sum_{k>=1} 1/(k 2^k) (Mercator at 1/2), tail bound
  1/((T+1) 2^T); ln(3/2) = sum_{k>=1} 1/(k 3^k), tail bound
  1/(2 (T+1) 3^T); ln 3 = ln 2 + ln(3/2). (main.py uses the atanh
  route ln 2 = 2 atanh(1/3), ln 3 = 2 atanh(1/2) -- disjoint.)
- Own CF extraction and own convergent recurrences.
- Re-derives: q_37, q_38, q_39 = s_37 (a_39 = 1), n*(X_0, 92) = 37
  with BOTH sides certified (s_36 strictly below the threshold,
  s_37 strictly above), the headline firing 92 q_37 > K_ceil(92)
  with the registry bracket, the m = 93 non-firing with ratio
  bracket, and the full fire set {91, 92} on m = 91..140 at X_0.
- Floor-dimension probe (region evidence/main.py never exercises):
  Fire(2^70, 92) is TRUE and Fire(2^69, 92) is FALSE -- brackets the
  'live since ~2^69.06' claim; also Fire(1, 92) is FALSE (trivial
  floor gives rung q_0 = 1) and the mirrored vacuity n*(1, m) = 0.
- Theorem BA spot battery BEYOND the evidence's depth (n = 9..13,
  deterministic stratified q-sample in [1, q_{n+1})), decided by my
  own enclosures.

Exact Fractions everywhere; every decided comparison is an interval
decision that raises on insufficient width. Exit 0 iff all pass.
Runtime ~2 s.
"""

import sys
from fractions import Fraction

X0 = 2 ** 71 - 1
FAILURES = []


def check(label, ok):
    print(("[ok] " if ok else "[FAIL] ") + label)
    if not ok:
        FAILURES.append(label)


# --- independent enclosures -------------------------------------------

def ln2_enclosure(terms):
    """Mercator at 1/2: ln 2 = sum 1/(k 2^k); tail < 1/((T+1) 2^T)."""
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 2 ** k)
    return total, total + Fraction(1, (terms + 1) * 2 ** terms)


def ln32_enclosure(terms):
    """ln(3/2) = -ln(1 - 1/3) = sum 1/(k 3^k); tail < 1/(2 (T+1) 3^T)."""
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 3 ** k)
    return total, total + Fraction(1, 2 * (terms + 1) * 3 ** terms)


def lt(a, b):
    """Certified a < b on intervals (tuples) or exacts."""
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if bhi < alo:
        return False
    raise ArithmeticError("undecided comparison -- widen the enclosures")


def cf_from_interval(lo, hi, max_terms):
    out = []
    while len(out) < max_terms:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            break
        out.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)
    return out


def conv(quots):
    ps, qs = [quots[0]], [1]
    pp, qp = 1, 0
    for a in quots[1:]:
        pp, ps_last = ps[-1], a * ps[-1] + pp
        qp, qs_last = qs[-1], a * qs[-1] + qp
        ps.append(ps_last)
        qs.append(qs_last)
    return ps, qs


TERMS2, TERMS3 = 600, 400  # widths ~1e-180 / ~1e-190
ln2 = ln2_enclosure(TERMS2)
ln3_lo = ln2[0] + ln32_enclosure(TERMS3)[0]
ln3_hi = ln2[1] + ln32_enclosure(TERMS3)[1]
delta = (ln3_lo / ln2[1], ln3_hi / ln2[0])

quots = cf_from_interval(*delta, 120)
check(f"certified >= 100 partial quotients (got {len(quots)})",
      len(quots) >= 100)
check("CF head [1;1,1,2,2,3,1,5,2,23]",
      quots[:10] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23])
ps, qs = conv(quots)

# --- ladder anchors ---------------------------------------------------

check("q_37 = 4640282259296926456", qs[37] == 4640282259296926456)
check("q_39 = q_37 + q_38 = s_37 = 27444133206411171953 (a_39 = 1)",
      quots[39] == 1 and qs[39] == qs[37] + qs[38] == 27444133206411171953)

# --- n*(X_0, 92) = 37, both sides certified ---------------------------

threshold = (Fraction(X0) * ln2[0] / 92, Fraction(X0) * ln2[1] / 92)
s36, s37 = qs[36] + qs[37], qs[37] + qs[38]
check("s_36 < X_0 ln2 / 92 (below threshold)", lt(Fraction(s36), threshold))
check("s_37 > X_0 ln2 / 92 (above threshold)", lt(threshold, Fraction(s37)))
check("s_n strictly increasing through the certified range",
      all(qs[n] + qs[n + 1] < qs[n + 1] + qs[n + 2]
          for n in range(len(qs) - 2)))

# --- headline and non-firing ------------------------------------------

BAND = Fraction(14784, 10 ** 4)


def k_ceil(m):
    return (BAND * m * delta[0] ** m, BAND * m * delta[1] ** m)


headline = 92 * qs[37]
check("92 q_37 = 426905967855317233952",
      headline == 426905967855317233952)
check("headline fires: 92 q_37 > K_ceil(92)",
      lt(k_ceil(92), Fraction(headline)))
check("K_ceil(92) in [3.4302597e20, 3.4302598e20]",
      lt(Fraction(34302597 * 10 ** 13), k_ceil(92))
      and lt(k_ceil(92), Fraction(34302598 * 10 ** 13)))
ratio92 = (Fraction(headline) / k_ceil(92)[1],
           Fraction(headline) / k_ceil(92)[0])
check("firing ratio in (1.2444, 1.2446)",
      lt(Fraction(12444, 10 ** 4), ratio92)
      and lt(ratio92, Fraction(12446, 10 ** 4)))
non = 93 * qs[37]
check("93 q_37 = 431546250114614160408", non == 431546250114614160408)
check("m = 93 does NOT fire: 93 q_37 < K_ceil(93)",
      lt(Fraction(non), k_ceil(93)))
ratio93 = (Fraction(non) / k_ceil(93)[1], Fraction(non) / k_ceil(93)[0])
check("non-firing ratio in (0.7851, 0.7853)",
      lt(Fraction(7851, 10 ** 4), ratio93)
      and lt(ratio93, Fraction(7853, 10 ** 4)))

# --- fire set on the band head ----------------------------------------


def n_star(x_floor, m):
    thr = (Fraction(x_floor) * ln2[0] / m, Fraction(x_floor) * ln2[1] / m)
    for n in range(len(qs) - 1):
        if lt(thr, Fraction(qs[n] + qs[n + 1])):
            return n
    raise RuntimeError("ladder exhausted")


def fires(x_floor, m):
    rung = qs[n_star(x_floor, m)]
    per_m = (BAND * delta[0] ** m, BAND * delta[1] ** m)
    return not lt(Fraction(rung), per_m)


fire_set = {m for m in range(91, 141) if fires(X0, m)}
check("fire set at X_0 on m = 91..140 is exactly {91, 92}",
      fire_set == {91, 92})

# --- floor-dimension probe (region main.py never sweeps) --------------

check("Fire(2^70, 92) TRUE (live above X_fire(92) ~ 2^69.06)",
      fires(2 ** 70, 92))
check("Fire(2^69, 92) FALSE (floor 2^69 < X_fire(92) ~ 2^69.06)",
      not fires(2 ** 69, 92))
check("Fire(1, 92) FALSE (trivial floor: rung q_0 = 1)", not fires(1, 92))
check("mirrored vacuity: n*(1, m) = 0 for m = 1, 2",
      n_star(1, 1) == 0 and n_star(1, 2) == 0)

# --- Theorem BA spot battery beyond the evidence depth ----------------

viol = 0
tested = 0
for n in range(9, 14):
    rn = (qs[n] * delta[0] - ps[n], qs[n] * delta[1] - ps[n])
    rn_abs = (min(abs(rn[0]), abs(rn[1])), max(abs(rn[0]), abs(rn[1]))) \
        if rn[0] * rn[1] > 0 else None
    if rn_abs is None:
        raise ArithmeticError("residue sign undecided")
    stride = max(1, (qs[n + 1] - 1) // 400)
    for q in range(1, qs[n + 1], stride):
        if q == qs[n]:
            continue
        mid = q * (delta[0] + delta[1]) / 2
        p = int(mid) + (1 if mid - int(mid) >= Fraction(1, 2) else 0)
        err = (q * delta[0] - p, q * delta[1] - p)
        err_abs = (min(abs(err[0]), abs(err[1])),
                   max(abs(err[0]), abs(err[1]))) \
            if err[0] * err[1] > 0 else None
        if err_abs is None:
            raise ArithmeticError("error sign undecided")
        tested += 1
        if lt(err_abs, rn_abs):
            viol += 1
check(f"Theorem BA stratified battery n = 9..13 ({tested} samples): "
      f"no violations", viol == 0)

# ----------------------------------------------------------------------

if FAILURES:
    print(f"FAILURES ({len(FAILURES)}): " + "; ".join(FAILURES))
    sys.exit(1)
print("ALL ATTACK CHECKS PASS -- L235 headline arithmetic survives the "
      "independent route")
sys.exit(0)

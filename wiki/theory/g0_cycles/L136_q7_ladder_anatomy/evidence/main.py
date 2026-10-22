#!/usr/bin/env python3
"""Evidence for L136 (q7 ladder anatomy).

What this checks
----------------
1. Certified constants: the continued fraction of delta = log_2 3
   opens [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]; the local
   delta enclosure is contained in the shared certified log2
   enclosure from tools; and 70.17 < LG < 70.19 for
   LG = log_2((162/97) X_0) (pinning the corrected constant 70.18).
2. Least-denominator mechanism (Part C): on fixed-seed rational open
   intervals, the CF-divergence formula
   K' = (min(a_k, b_k) + 1) q_{k-1} + q_{k-2} equals the
   Stern--Brocot minimum denominator and obeys the cap
   q_min <= floor(1/eps) + 1.
3. H-mono: S(m2)/m2 is strictly increasing (certified over
   m2 = 1..119), so the step-1 predicate holds on an initial segment
   and m2* is well defined.
4. Calibration gate (the acceptance gate for Parts A-D): the ladder
   at m = 91, X_0 = 695*2^60, entry 7*10^11 reproduces all seven
   printed rounds exactly -- m2* = 47/67/77/82/86/88/91 and the
   printed integer outputs -- and the seventh output is certified
   above the ceiling 1.4784 * 91 * delta^91.
5. Part A epsilon floor: on every pre-flip calibration round,
   eps > 73/(162 ln2 * K X_0) certified (the composite floor of the
   statement; the intermediate eps >= B1/(3 K ln2) is definitional).
6. Part B flip-vs-ceiling: T_flip(92) < ceiling(92) certified, with
   enclosures pinning T_flip(92) = 3.0257...e20,
   ceiling(92) = 3.4302...e20, and T_flip(91) = 1.90905...e20; and
   the corrected band claim: with the range-anatomy constants
   (1.3993 on 78 <= m <= 90, 1.4784 on 91 <= m <= 515619),
   T_flip(m) < ceiling(m) is certified FALSE for m = 78..85 and
   certified TRUE for m = 86..92 -- the first m is 86.
7. Part F stall at m = 92: rounds 1-5 reproduce the m = 91 rounds
   verbatim, round 6 outputs its own input (fixpoint) at
   K = 77692117359936589403, and the stall value is certified below
   T_flip(92) (ratio in (3.8, 4.0)) and below ceiling(92) (ratio in
   (4.3, 4.5)). The default run adds m = 93 (same stall value).
8. Part E witnesses W1-W3 at m = 92 for both
   q = 77692117359936589403 and q = 205632218873398596256: each q is
   a certified upper-side convergent denominator of delta
   (Lambda = p ln2 - q ln3 > 0 certified); W1: E <= q < T_flip(92);
   W2: Lambda < 92/X_0; W3: Lambda < B1(q, 92)/3. Negative control:
   W3 is certified FALSE at m = 91 for the stall witness --
   consistent with the m = 91 exclusion.
9. Part D monotone-transfer leg: for both witnesses, over
   m = 92..300 (92..150 quick), m2*(q, m) is nonincreasing and the
   exact-rational B1(q, m) is nondecreasing -- the transfer
   mechanism the witness theorem consumes.
10. Coverage tails: the shallower upper-side convergent denominators
    cover exactly the recorded tails -- W2 and W3 certified at m_j
    and certified violated at m_j - 1 -- for (q ~ 2.74e19,
    m_j = 99), (q ~ 4.64e18, m_j = 118), and in the default run also
    (q ~ 3.98e17, m_j = 277) and (q ~ 1.30e17, m_j = 2467).
11. F' Rhin-tail boundary: with ln c_0 = -13.3 * 0.46057 exactly
    ([SdW] Lemma 12 printed form), C = ln2/c_0,
    Psi(A) = C^14.3 * A^176.89 and A_1 = (162 ln2/73) X_0:
    Psi(A_1) < delta^(m-1) LG certified at m = 18823 and
    Psi(A_1) > delta^(m-1) LG certified at m = 18822, so
    M_1 = 18823 exactly. The default run prints the required-floor samples
    log10 X_0_req(m) at m = 10^3..10^6 and checks they increase.
12. Stall sweep (omitted under --quick): m in {95, 98, 100, 105, 110, 120,
    150, 200} all STALL below flip and ceiling, with the recorded
    stall values 77692117359936589403 (m <= 98),
    27444133206411171953 (100..110), 4640282259296926456 (120..200).
13. Mutation falsifiability: a corrupted printed calibration integer
    is caught by the gate comparator; a corrupted witness numerator
    p+1 breaks W2; a corrupted witness denominator q-2 is not a
    certified convergent denominator of delta.

Exact arithmetic only: integers, Fractions, and outward-rounded
dyadic intervals (evidence/util/exactreal.py); certified predicates
return True/False only when the enclosures decide them; no floats on
any claim-bearing path. Deterministic. Exit 0 iff all checks pass.

Runtime: ~7 s by default, with the m-sweep at higher precision and the
F' floor samples; ~2 s with --quick, reduced coverage. --full is
accepted and runs the default. Single-threaded.
"""

import os
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util.exactreal import (  # noqa: E402  (path shim above)
    Dyad,
    atanh2,
    cf_of_dyad,
    cf_of_fraction,
    convergents,
    ln_fraction,
    ln_of_dyad,
    min_denominator_in_open,
    pow2,
)


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


# ------------------------------------------------------------------ #
# Published constants of the per-m line (map: T; margin              #
# Lambda = n ln2 - K ln3; delta = log_2 3, the ceiling base).        #
# ------------------------------------------------------------------ #

X0 = 695 * 2 ** 60          # the published verification floor
ENTRY = 7 * 10 ** 11        # Thm 23's m-free entry bound

# Simons--de Weger Thm 3(d) ceiling range anatomy (L116 pins the
# ranges; each constant is stated on its range only).
CEILING_BANDS = (
    (78, 90, Fraction(13993, 10000)),
    (91, 515619, Fraction(14784, 10000)),
    (515620, 527875034, Fraction(15109, 1000)),
    (527875035, None, Fraction(15108, 1000)),
)

# The seven printed [H] Thm 23 rounds at m = 91 (the calibration
# gate): per-round m2* and the exact integer outputs K_2..K_8.
PRINTED_M2 = (47, 67, 77, 82, 86, 88, 91)
PRINTED_K = (
    5267319278509397,
    397560349370386783,
    4640282259296926456,
    27444133206411171953,
    77692117359936589403,
    205632218873398596256,
    7941964418702608664581,
)

# CF opening of delta as printed in [SdW].
CF_PREFIX = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55)

# The two M_w = 92 witnesses of Part E (upper-side convergent
# denominators of delta; the first is the m = 92 stall value).
WITNESS_STALL = 77692117359936589403
WITNESS_NEXT = 205632218873398596256

# Coverage tails of shallower upper-side convergents: q -> m_j.
TAILS_CHEAP = ((27444133206411171953, 99), (4640282259296926456, 118))
TAILS_DEEP = ((397560349370386783, 277), (130441933147714940, 2467))


def ceiling_constant(m):
    for lo, hi, c in CEILING_BANDS:
        if m >= lo and (hi is None or m <= hi):
            return c
    raise ValueError('m below the anatomized ceiling ranges: %d' % m)


class QSevenEngine:
    """The Q7 round map in certified interval arithmetic."""

    def __init__(self, P, m_max):
        self.P = P
        self.ln2 = atanh2(1, 3, P)
        self.ln3 = atanh2(1, 2, P)
        self.delta = self.ln3 * self.ln2.recip()
        # LG = log_2((162/97) X0) = ln(162 X0 / 97) / ln 2
        self.LG = ln_fraction(Fraction(162 * X0, 97), P) * self.ln2.recip()
        # delta powers and S(j) = (delta^j - 1)/(delta - 1) by Horner
        self.dpow = [Dyad.from_int(1, P)]
        self.S = [Dyad.from_int(0, P)]
        s = Dyad.from_int(0, P)
        for j in range(1, m_max + 1):
            self.dpow.append(self.dpow[-1] * self.delta)
            s = s * self.delta + 1 if j > 1 else Dyad.from_int(1, P)
            self.S.append(s)

    def m2_star(self, K, m):
        """max m2 in 1..m with S(m2) LG <= (m2/m) K, certified; the
        predicate holds on an initial segment by H-mono (check 3)."""
        best = 0
        for m2 in range(1, m + 1):
            verdict = (self.S[m2] * self.LG * m).lt(
                Dyad.from_int(m2 * K, self.P))
            if verdict is True:
                best = m2
            elif verdict is False:
                break
            else:
                raise AssertionError('m2_star uncertain at m2=%d' % m2)
        return best

    def t_flip(self, m):
        return self.S[m] * self.LG

    def ceiling(self, m):
        return self.dpow[m] * Dyad.from_fraction(
            ceiling_constant(m), self.P) * m

    @staticmethod
    def b1_fraction(m, m2):
        """The B1 branch of Q7 step 3 as an exact rational."""
        if m2 == m:
            return Fraction(0)
        if m2 == m - 1:
            return Fraction(3, X0)
        return Fraction(97 * (m - m2) + 73, 54 * X0)

    def epsilon(self, K, m, m2):
        """Q7 steps 2-3: the certified interval half-width at exact
        integer K."""
        P = self.P
        B1 = Dyad.from_fraction(self.b1_fraction(m, m2), P)
        # v = (m2/m) K (delta - 1)/(delta^m2 - 1)
        denom = self.dpow[m2] - 1
        require(denom.lo > 0, 'QSevenEngine.epsilon: denom.lo > 0 fails')
        v = ((self.delta - 1) * denom.recip()).mul_int(m2 * K).div_int(m)
        require(v.lo >= 0, 'v not certified nonnegative')
        if (v.lo >> P) > 2 * P:
            # 2^v below resolution: 3/(2^v - 1) < 2^(-2P+2), enclosed
            # outward by [0, 2^-(2P/3)] per term
            tiny = 1 << (P - (2 * P) // 3)
            t2 = Dyad(0, tiny, P)
            t3 = Dyad(0, tiny * max(m2 - 1, 0) + 1, P)
        else:
            p2v = pow2(v, self.ln2, P)
            base = p2v - 1
            require(base.lo > 0, 'QSevenEngine.epsilon: base.lo > 0 fails')
            t2 = base.recip().mul_int(3)
            if m2 >= 2:
                # (2^v - 1)^delta = 2^(v delta) (1 - 2^-v)^delta with
                # (1 - t)^delta in [(1 - t)^2, 1] for delta in (1, 2)
                p2vd = pow2(v * self.delta, self.ln2, P)
                shrink = Dyad.from_int(1, P) - p2v.recip()
                low = (p2vd.lo * (shrink * shrink).lo) >> P
                powered = Dyad(low, p2vd.hi, P)
                require(
                    powered.lo > 0,
                    'QSevenEngine.epsilon: powered.lo > 0 fails',
                )
                t3 = powered.recip().mul_int(3 * (m2 - 1))
            else:
                t3 = Dyad.from_int(0, P)
        eps = ((B1 + t2 + t3)
               * Dyad.from_int(3 * K, P).recip() * self.ln2.recip())
        require(eps.lo > 0, 'epsilon not certified positive')
        return eps

    @staticmethod
    def lemma22(alpha_terms, alpha_qs, beta_terms):
        """Q7 step 4: the least denominator admitted by the interval,
        from the first CF divergence index."""
        split = None
        for i in range(min(len(alpha_terms), len(beta_terms))):
            if alpha_terms[i] != beta_terms[i]:
                split = i
                break
        if split is None:
            return None
        if split == 0:
            q_prev, q_prev2 = 0, 1
        else:
            q_prev = alpha_qs[split - 1]
            q_prev2 = alpha_qs[split - 2] if split >= 2 else 0
        least = min(alpha_terms[split], beta_terms[split])
        return (least + 1) * q_prev + q_prev2

    def ladder(self, m, cf_terms, cf_qs, entry=ENTRY, max_rounds=40):
        """Iterate the round map at m; returns (trace, status) with
        trace rows (K_in, m2*, K_out)."""
        K = entry
        ceiling_m = self.ceiling(m)
        trace = []
        status = 'CAP'
        for _ in range(max_rounds):
            m2 = self.m2_star(K, m)
            if m2 == 0:
                status = 'STALL_ENTRY'
                break
            eps = self.epsilon(K, m, m2)
            beta_terms, _, _ = cf_of_dyad(
                self.delta + eps, max_terms=len(cf_terms))
            K_next = self.lemma22(cf_terms, cf_qs, beta_terms)
            require(K_next is not None, 'no certified CF divergence')
            trace.append((K, m2, K_next))
            over = Dyad.from_int(K_next, self.P).gt(ceiling_m)
            require(over is not None, 'ceiling compare uncertain')
            if over:
                status = 'EXCLUDED'
                break
            if K_next <= K:
                status = 'STALL'
                break
            K = K_next
        return trace, status


# ------------------------------------------------------------------ #
# Checks.                                                            #
# ------------------------------------------------------------------ #


def lambda_of(engine, p, q):
    """Lambda = p ln2 - q ln3 as a certified enclosure."""
    return engine.ln2.mul_int(p) - engine.ln3.mul_int(q)


def witness_checks(engine, p, q, m, tflip92=None):
    """(W1, W2, W3) certified verdicts for the assignment
    (n, K, x_min) = (p, q, X0) at this m."""
    lam = lambda_of(engine, p, q)
    w1 = (ENTRY <= q) and (
        tflip92 is None or Dyad.from_int(q, engine.P).lt(tflip92) is True)
    w2 = lam.lt(Fraction(m, X0))
    m2 = engine.m2_star(q, m)
    w3 = lam.lt(engine.b1_fraction(m, m2) / 3)
    return w1, w2, w3


def main():
    parser = evidence_parser(
        'L136 q7 ladder anatomy: calibration gate, stall postdiction, '
        'witness no-go, and Rhin-tail boundary in exact arithmetic.')
    parser.add_argument(
        '--full', action='store_true',
        help='the default full run (accepted for recorded commands)')
    args = parser.parse_args()
    chk = Checker()

    P = 4400
    m_max = 310
    engine = QSevenEngine(P, m_max)
    cf_terms, cf_ps, cf_qs = cf_of_dyad(engine.delta, q_stop=10 ** 24)

    # -- 1. constants -------------------------------------------------
    chk.check('CF of delta opens with the printed prefix',
              tuple(cf_terms[:len(CF_PREFIX)]) == CF_PREFIX,
              str(cf_terms[:len(CF_PREFIX)]))
    lo, hi = log2_enclosure(3, 200)
    chk.check('delta enclosure inside the shared log2 enclosure',
              lo <= Fraction(engine.delta.lo, 1 << P)
              and Fraction(engine.delta.hi, 1 << P) <= hi)
    chk.check('LG certified in (70.17, 70.19)',
              engine.LG.gt(Fraction(7017, 100)) is True
              and engine.LG.lt(Fraction(7019, 100)) is True,
              engine.LG.approx_str())

    # -- 2. least-denominator mechanism -------------------------------
    rng = random.Random(20260723)
    tried = 0
    mech_ok = True
    for _ in range(40):
        depth = rng.randint(8, 20)
        alpha = (Fraction(cf_ps[depth], cf_qs[depth])
                 + Fraction(rng.randint(1, 99),
                            10 ** rng.randint(12, 18)))
        eps = Fraction(rng.randint(1, 99), 10 ** rng.randint(8, 14))
        a_terms = cf_of_fraction(alpha)
        b_terms = cf_of_fraction(alpha + eps)
        _, a_qs = convergents(a_terms)
        split = next((i for i in range(min(len(a_terms), len(b_terms)))
                      if a_terms[i] != b_terms[i]), None)
        if split is None or split >= min(len(a_terms), len(b_terms)) - 1:
            continue  # divergence at an expansion end: conventions differ
        tried += 1
        K = QSevenEngine.lemma22(a_terms, a_qs, b_terms)
        brute = min_denominator_in_open(alpha, alpha + eps)
        cap = int(1 / eps) + 1
        if K != brute.denominator or brute.denominator > cap:
            mech_ok = False
    chk.check('Lemma-22 formula == Stern-Brocot minimum + Part C cap '
              '(%d fixed-seed intervals)' % tried,
              mech_ok and tried >= 25, 'tried=%d' % tried)

    # -- 3. H-mono ----------------------------------------------------
    hmono = all((engine.S[m2 + 1].mul_int(m2)).gt(
        engine.S[m2].mul_int(m2 + 1)) is True for m2 in range(1, 120))
    chk.check('H-mono: S(m2)/m2 strictly increasing on 1..120', hmono)

    # -- 4. calibration gate -------------------------------------------
    trace91, status91 = engine.ladder(91, cf_terms, cf_qs)
    chk.check('calibration m=91: all seven printed rounds exact',
              tuple(r[1] for r in trace91) == PRINTED_M2
              and tuple(r[2] for r in trace91) == PRINTED_K,
              str(trace91))
    chk.check('calibration m=91: final output certified above ceiling',
              status91 == 'EXCLUDED', status91)

    # -- 5. Part A epsilon floor ---------------------------------------
    floor_ok = True
    for K, m2, _ in trace91:
        if m2 == 91:
            continue  # at the flip B1 = 0: the floor is pre-flip only
        eps = engine.epsilon(K, 91, m2)
        floor = Dyad.from_fraction(
            Fraction(73, 162 * K * X0), P) * engine.ln2.recip()
        if eps.gt(floor) is not True:
            floor_ok = False
    chk.check('Part A: eps > 73/(162 ln2 K X0) on pre-flip rounds',
              floor_ok)

    # -- 6. Part B -----------------------------------------------------
    tflip92 = engine.t_flip(92)
    ceil92 = engine.ceiling(92)
    chk.check('T_flip(92) < ceiling(92) certified',
              tflip92.lt(ceil92) is True)
    chk.check('T_flip(92) pinned in (3.025e20, 3.026e20)',
              tflip92.gt(3025 * 10 ** 17) is True
              and tflip92.lt(3026 * 10 ** 17) is True,
              tflip92.approx_str())
    chk.check('ceiling(92) pinned in (3.430e20, 3.431e20)',
              ceil92.gt(3430 * 10 ** 17) is True
              and ceil92.lt(3431 * 10 ** 17) is True,
              ceil92.approx_str())
    tflip91 = engine.t_flip(91)
    chk.check('T_flip(91) pinned in (1.9085e20, 1.9095e20)',
              tflip91.gt(19085 * 10 ** 16) is True
              and tflip91.lt(19095 * 10 ** 16) is True,
              tflip91.approx_str())
    band_ok = True
    for m in range(78, 93):
        below = engine.t_flip(m).lt(engine.ceiling(m))
        expected = m >= 86
        if below is not expected:
            band_ok = False
    chk.check('flip below ceiling first at m = 86 (bands 1.3993/1.4784)',
              band_ok)

    # -- 7. Part F stall at m = 92 --------------------------------------
    trace92, status92 = engine.ladder(92, cf_terms, cf_qs)
    chk.check('stall m=92: rounds 1-5 reproduce the m=91 rounds',
              trace92[:5] == trace91[:5])
    chk.check('stall m=92: round 6 fixpoints at the stall value',
              status92 == 'STALL' and len(trace92) == 6
              and trace92[5][0] == WITNESS_STALL
              and trace92[5][2] == WITNESS_STALL,
              '%s %s' % (status92, trace92[5:]))
    stall = Dyad.from_int(WITNESS_STALL, P)
    chk.check('stall value below T_flip(92), ratio in (3.8, 4.0)',
              tflip92.gt(stall.mul_int(38).div_int(10)) is True
              and tflip92.lt(stall.mul_int(40).div_int(10)) is True)
    chk.check('stall value below ceiling(92), ratio in (4.3, 4.5)',
              ceil92.gt(stall.mul_int(43).div_int(10)) is True
              and ceil92.lt(stall.mul_int(45).div_int(10)) is True)
    if not args.quick:
        trace93, status93 = engine.ladder(93, cf_terms, cf_qs)
        chk.check('stall m=93: same stall value',
                  status93 == 'STALL'
                  and trace93[-1][2] == WITNESS_STALL, status93)

    # -- 8. Part E witnesses -------------------------------------------
    witness_ps = {}
    for q in (WITNESS_STALL, WITNESS_NEXT):
        if q in cf_qs:
            p = cf_ps[cf_qs.index(q)]
            if lambda_of(engine, p, q).sign() == 1:
                witness_ps[q] = p
    chk.check('both witnesses are upper-side convergent denominators',
              set(witness_ps) == {WITNESS_STALL, WITNESS_NEXT})
    for q, p in witness_ps.items():
        w1, w2, w3 = witness_checks(engine, p, q, 92, tflip92)
        chk.check('witness q=%d: W1-W3 certified at m=92' % q,
                  w1 is True and w2 is True and w3 is True,
                  '%s %s %s' % (w1, w2, w3))
    p_stall = witness_ps[WITNESS_STALL]
    lam = lambda_of(engine, p_stall, WITNESS_STALL)
    m2_91 = engine.m2_star(WITNESS_STALL, 91)
    chk.check('negative control: W3 certified FALSE at m=91',
              lam.gt(engine.b1_fraction(91, m2_91) / 3) is True)

    # -- 9. Part D monotone-transfer leg --------------------------------
    m_top = 150 if args.quick else 300
    transfer_ok = True
    for q in (WITNESS_STALL, WITNESS_NEXT):
        prev_m2, prev_b1 = None, None
        for m in range(92, m_top + 1):
            m2 = engine.m2_star(q, m)
            b1 = engine.b1_fraction(m, m2)
            if prev_m2 is not None and prev_b1 is not None \
                    and (m2 > prev_m2 or b1 < prev_b1):
                transfer_ok = False
            prev_m2, prev_b1 = m2, b1
    chk.check('transfer: m2* nonincreasing, B1 nondecreasing to m=%d'
              % m_top, transfer_ok)

    # -- 10. coverage tails ----------------------------------------------
    tails = TAILS_CHEAP + (() if args.quick else TAILS_DEEP)
    for q, m_j in tails:
        idx = cf_qs.index(q)
        p = cf_ps[idx]
        chk.check('tail q~%.2e is an upper-side convergent' % q,
                  lambda_of(engine, p, q).sign() == 1)
        _, w2, w3 = witness_checks(engine, p, q, m_j)
        _, v2_, v3_ = witness_checks(engine, p, q, m_j - 1)
        chk.check('tail q~%.2e covers exactly m >= %d' % (q, m_j),
                  w2 is True and w3 is True
                  and (v2_ is False or v3_ is False),
                  'at m_j: %s %s; at m_j-1: %s %s'
                  % (w2, w3, v2_, v3_))

    # -- 11. F' Rhin-tail boundary ----------------------------------------
    # ln c0 = -13.3 * 0.46057 exactly (printed form; 0.46057 = ln delta
    # rounded up, the dossier letter-trap note)
    ln_c0 = Dyad.from_fraction(Fraction(-6125581, 1000000), P)
    ln_C = ln_of_dyad(engine.ln2, P) - ln_c0
    A1 = engine.ln2.mul_int(162 * X0).div_int(73)
    ln_A1 = ln_of_dyad(A1, P)
    ln_psi = (ln_C.mul_int(143).div_int(10)
              + ln_A1.mul_int(17689).div_int(100))
    ln_delta = ln_of_dyad(engine.delta, P)
    ln_LG = ln_of_dyad(engine.LG, P)

    def ln_tflip_floor(m):
        # T_flip(m) = S(m) LG >= delta^(m-1) LG
        return ln_delta.mul_int(m - 1) + ln_LG

    chk.check('Rhin tail: Psi(A1) < delta^(m-1) LG at m = 18823',
              ln_psi.lt(ln_tflip_floor(18823)) is True)
    chk.check('Rhin tail: Psi(A1) > delta^(m-1) LG at m = 18822',
              ln_psi.gt(ln_tflip_floor(18822)) is True)
    if not args.quick:
        ln10 = ln_fraction(Fraction(10), P)
        samples = []
        for m in (1000, 10000, 100000, 1000000):
            ln_req = ((ln_tflip_floor(m) - ln_C.mul_int(143).div_int(10))
                      .mul_int(100).div_int(17689)
                      + ln_fraction(Fraction(73, 162), P)
                      - ln_of_dyad(engine.ln2, P))
            log10_req = ln_req * ln10.recip()
            samples.append(log10_req)
            print('  F\' sample: log10 X0_req(%d) ~ %s'
                  % (m, log10_req.approx_str()))
        chk.check('F\' required-floor samples strictly increase',
                  all(samples[i].lt(samples[i + 1]) is True
                      for i in range(len(samples) - 1)))

    # -- 12. stall sweep (not under --quick) -------------------------------
    if not args.quick:
        sweep_engine = QSevenEngine(6000, 210)
        sweep_terms, _, sweep_qs = cf_of_dyad(
            sweep_engine.delta, q_stop=10 ** 24)
        expected = {95: WITNESS_STALL, 98: WITNESS_STALL,
                    100: 27444133206411171953,
                    105: 27444133206411171953,
                    110: 27444133206411171953,
                    120: 4640282259296926456,
                    150: 4640282259296926456,
                    200: 4640282259296926456}
        sweep_ok = True
        for m, want in expected.items():
            trace, status = sweep_engine.ladder(m, sweep_terms, sweep_qs)
            if status != 'STALL' or trace[-1][2] != want:
                sweep_ok = False
                print('  sweep m=%d: %s %s (want %d)'
                      % (m, status, trace[-1:], want))
        chk.check('stall sweep: recorded stall values at m = 95..200',
                  sweep_ok)

    # -- 13. mutation falsifiability -----------------------------------------
    mutated = [int(k) for k in PRINTED_K]
    mutated[4] += 2
    chk.check('mutation: corrupted printed round is caught',
              tuple(r[2] for r in trace91) != tuple(mutated))
    _, w2_bad, _ = witness_checks(
        engine, p_stall + 1, WITNESS_STALL, 92, tflip92)
    chk.check('mutation: corrupted witness numerator breaks W2',
              w2_bad is False)
    chk.check('mutation: q-2 is not a convergent denominator',
              WITNESS_STALL - 2 not in cf_qs)

    sys.exit(chk.finish())


if __name__ == '__main__':
    main()

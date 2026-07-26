#!/usr/bin/env python3
"""Evidence for L62 (t-gauge capstone).

What this checks
----------------
1. Lemma A sweep: the in-class expanding-word construction W(r, d) on
   every odd residue class mod 2^4 (quick) / mod 2^6 (full) plus the
   adversarial classes -1 mod 2^8 and 105 mod 128 (the excursion
   class): admissibility of the closed word (spine/branch transition
   constraints of L37), period ratio >= 2, negative periodic point
   with odd denominator, and, on an explicit integer shadow member,
   class containment, exact symbol-following for two full periods,
   and exact value growth > ratio^2.
2. Cycle-word consistency: the (v, t)-words of the negative Syracuse
   cycles through -5 and -17 recover their periodic points exactly.
3. Case ii, "stop at t = 2" on the (-5,-7) word: phase cycle [(0, 2)]
   with empty transient, one window pattern of exact ratio 9/8 with
   equal endpoint t-symbols (the gauge cancels), realized on a shadow
   member above 10^6 with exact value ratio > 9/8 -- the outright
   (O2) violation of the dichotomy's case ii.
4. Case ii, "stop at t = 3" on the (-17) word: transient (0, 1),
   phase cycle (1, 3) -> (4, 4) -> (1, ...), window ratios 27/16 and
   81/128 with product 2187/2048 > 1, both windows with endpoint
   symbols t = 3; the violating fixed pattern (phase 1, 3 blocks)
   realized on a shadow member above 10^6 with exact ratio > 27/16.
5. Case i: the give-back rule never fires on either recharge-cycle
   word from phase 0 (L39's two-pronged kill inside L62's machinery).
6. Distance-family member kill: member_6 of x = -5 (class 59 mod 128
   of the distance-to-shadow parametric family) hosts its own
   expanding word and the give-back rule is dead there at phase 0 --
   the memoryless-rule kill runs inside the escape family's member
   class (scope (I.b)).
7. Odd moduli are never pinned by 2-adic shadows: depth-D shadow
   classes of the (-5,-7) word realize ALL residues mod 3 at every
   probed depth, and the CRT planting of the Lemma B' note places
   shadow members inside every class of the mod-3 and mod-5
   partitions and inside every compatible odd class of the mixed
   mod-12 partition (Lemma A on the 2-part, CRT on the odd part).
8. History-reading rule dead at a nonzero reachable phase only: "if
   the window's first t-symbol is 4, stop at the first t = 1; else
   never" fires from phase 0 of the (-17) word (transient (0, 3)) and
   dies at reachable phase 3 -- the scattered non-firing shape behind
   residual gap (2), and why the dichotomy iterates reachable phases
   instead of checking phase 0 alone.
9. Expanding iff charter ones-density above log2/log6, as the exact
   integer equivalence 3^p > 2^sigma iff 6^p > 2^(p+sigma), on all
   words in play (the case-i(b) density-window fact).
10. Tiling-bound repair witness (_proof.md, Lemma B'): the admissible
    expanding word t_0 = 1, blocks (10, 20), (1, 19), ..., (1, 1)
    (p = 20, sigma = 29, ratio R > 2) has one-period dip constant
    c_W = 3/2^10 < 1/R; tiling 21 blocks with stop-after-one-block
    windows realizes the value lower bound R * 3/2^10 < 1, refuting
    the naive intermediate bound R^{floor(T/p)} taken alone at
    T = 21, while the dip-corrected bound R^{floor(T/p)} * c_W is
    attained exactly, and T = 100 gives exactly R^5 > 1 -- the
    tiling bound in the form _proof.md states it.
11. Mutation falsifiability: (a) the flat-padding gadget (a (1, 1)
    self-loop from t = 1) is rejected by the admissibility checker,
    and a mutated checker missing the branch clause accepts it; (b) a
    corrupted expected symbol stream (one valuation perturbed) is
    detected by the shadow symbol-following comparison; (c) the
    trivial-cycle word is correctly refused as non-expanding.

Exact arithmetic only (integers and Fractions; no floats).
Deterministic. Built on the shared ``tools`` harness (Checker
transcript, standard --quick flag); the periodic-word machinery is
L62-specific and stays self-contained. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick and default = full; the full mode widens
the Lemma A sweep from mod 2^4 to mod 2^6 and probes deeper shadows).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ---------------------------------------------------------------- #
# Elementary map machinery (sign-agnostic: negative cycle elements  #
# and positive shadow members share the same block calculus).       #
# ---------------------------------------------------------------- #


def v2(m):
    """2-adic valuation of a nonzero integer."""
    m = abs(m)
    v = 0
    while m % 2 == 0:
        m //= 2
        v += 1
    return v


def t_of(m):
    """Trailing-ones count of the odd integer m (= v2(m + 1));
    m = -1 is excluded (infinite trailing ones)."""
    return v2(m + 1)


def syr(n):
    """One Syracuse block on the odd integer n: (next odd, valuation)."""
    m = 3 * n + 1
    v = v2(m)
    return m // 2 ** v, v


def syr_cycle(seed):
    """The odd points and block valuations of the Syr cycle through
    seed (seed must be periodic)."""
    odds, vs = [seed], []
    n = seed
    while True:
        n, v = syr(n)
        vs.append(v)
        if n == seed:
            return odds, vs
        odds.append(n)


def cycle_word(seed):
    """The periodic (v, t)-word of the negative Syr cycle through
    seed, phased at seed: (t0, blocks)."""
    odds, vs = syr_cycle(seed)
    p = len(odds)
    ts = [t_of(m) for m in odds]
    blocks = [(vs[i], ts[(i + 1) % p]) for i in range(p)]
    return ts[0], blocks


def vt_symbols(n, nblocks):
    """(ts, vs) along the integer orbit of n over nblocks blocks
    (ts has nblocks + 1 entries)."""
    ts, vs = [t_of(n)], []
    m = n
    for _ in range(nblocks):
        m, v = syr(m)
        vs.append(v)
        ts.append(t_of(m))
    return ts, vs


# ---------------------------------------------------------------- #
# Periodic (v, t)-words: admissibility, affine data, shadows.       #
# ---------------------------------------------------------------- #


def is_admissible(t0, blocks):
    """The L37 transition constraints around the closed word: spine
    (t >= 2 forces the block (1, t - 1)) and branch (t = 1 forces
    v >= 2 -- the biconditional t(n) = 1 iff v(n) >= 2)."""
    if not blocks or blocks[-1][1] != t0:
        return False
    prev_t = t0
    for v, t in blocks:
        if v < 1 or t < 1:
            return False
        if prev_t >= 2 and (v != 1 or t != prev_t - 1):
            return False
        if prev_t == 1 and v < 2:
            return False
        prev_t = t
    return True


def word_affine(blocks):
    """Exact affine data over one period: (3^p, rho, 2^sigma) with
    x -> (3^p x + rho) / 2^sigma, rho > 0 by composition."""
    mult, rho, den = 1, 0, 1
    for v, _t in blocks:
        mult, rho, den = 3 * mult, 3 * rho + den, den * 2 ** v
    return mult, rho, den


def word_ratio(blocks):
    """Fraction 3^p / 2^sigma (expanding iff > 1)."""
    mult, _rho, den = word_affine(blocks)
    return Fraction(mult, den)


def periodic_point(blocks):
    """The word's unique 2-adic periodic point as a rational with odd
    denominator: x_W = rho / (2^sigma - 3^p), negative iff expanding."""
    mult, rho, den = word_affine(blocks)
    return Fraction(rho, den - mult)


def phase_arrays(t0, blocks):
    """(tarr, varr): the t-symbol at each phase and the valuation of
    the block leaving it."""
    tarr = [t0] + [t for _v, t in blocks[:-1]]
    varr = [v for v, _t in blocks]
    return tarr, varr


def shadow_member(t0, blocks, periods, min_value=0):
    """A positive odd integer n = x_W (mod 2^D), n > min_value, with
    D = sigma * periods + t_max + 1 deep enough to force `periods`
    full periods of the word plus the closing t-read: (n, D)."""
    tarr, varr = phase_arrays(t0, blocks)
    D = sum(varr) * periods + max(tarr) + 1
    x = periodic_point(blocks)
    mod = 2 ** D
    rep = (x.numerator * pow(x.denominator, -1, mod)) % mod
    while rep <= min_value:
        rep += mod
    return rep, D


def stream_symbols(t0, blocks, phase, nblocks):
    """(ts, vs) of the word's periodic symbol stream from `phase`
    over nblocks blocks."""
    tarr, varr = phase_arrays(t0, blocks)
    p = len(blocks)
    ts = [tarr[phase % p]]
    vs = []
    for j in range(nblocks):
        vs.append(varr[(phase + j) % p])
        ts.append(tarr[(phase + j + 1) % p])
    return ts, vs


# ---------------------------------------------------------------- #
# Symbol-reading stopping rules and the phase dichotomy.            #
# ---------------------------------------------------------------- #


def stop_at_t(t_target):
    """Rule: stop at the first iterate with t-symbol t_target."""
    return lambda ts, vs: ts[-1] == t_target


def stop_giveback(ts, vs):
    """The give-back rule: stop at the first odd iterate with t = 1
    reached by a block of valuation >= 2 (a recharge landing flat)."""
    return ts[-1] == 1 and vs[-1] >= 2


def first_fire(rule, t0, blocks, phase, max_blocks):
    """First position >= 1 at which `rule` fires on the word's
    periodic stream from `phase`, or None within max_blocks."""
    tarr, varr = phase_arrays(t0, blocks)
    p = len(blocks)
    ts = [tarr[phase % p]]
    vs = []
    for j in range(1, max_blocks + 1):
        vs.append(varr[(phase + j - 1) % p])
        ts.append(tarr[(phase + j) % p])
        if rule(ts, vs):
            return j
    return None


def phase_analysis(rule, t0, blocks, max_blocks=None):
    """The case dichotomy for `rule` on the word, iterated from
    phase 0 (the class-entry phase of Lemma A shadows).

    Returns a dict: case 'i' (some reached phase does not fire within
    max_blocks; dead_phase records it) or 'ii' (boundary phases enter
    a cycle; transient/cycle as (phase, fire_len) lists, windows with
    exact Fraction ratios 3^len / 2^(sum v), and their product
    = word_ratio^{P'})."""
    p = len(blocks)
    if max_blocks is None:
        max_blocks = 64 * p
    seen = {}
    seq = []
    phase = 0
    while phase not in seen:
        seen[phase] = len(seq)
        f = first_fire(rule, t0, blocks, phase, max_blocks)
        if f is None:
            return {
                "case": "i", "dead_phase": phase,
                "max_blocks": max_blocks,
                "transient": seq, "cycle": None,
                "windows": None, "product": None,
            }
        seq.append((phase, f))
        phase = (phase + f) % p
    start = seen[phase]
    transient, cycle = seq[:start], seq[start:]
    windows = []
    prod = Fraction(1)
    for ph, ln in cycle:
        ts, vs = stream_symbols(t0, blocks, ph, ln)
        ratio = Fraction(3 ** ln, 2 ** sum(vs))
        windows.append({
            "start_phase": ph, "length": ln,
            "t_start": ts[0], "t_end": ts[-1], "ratio": ratio,
        })
        prod *= ratio
    return {
        "case": "ii", "dead_phase": None, "max_blocks": max_blocks,
        "transient": transient, "cycle": cycle,
        "windows": windows, "product": prod,
    }


# ---------------------------------------------------------------- #
# Lemma A: the in-class expanding-word construction.                #
# ---------------------------------------------------------------- #


def lemma_a_word(r, d, margin=Fraction(2)):
    """An admissible expanding periodic word whose one-period
    cylinder refines the odd residue class r mod 2^d, ratio >= margin.

    Recipe (_proof.md, Lemma A): follow the real itinerary of the
    least positive odd y = r (mod 2^d) until the consumed valuation
    sum reaches d; walk the spine down to t = 1; append recharge
    loops (2, 2), (1, 1) (per-loop ratio 9/8 -- from t = 1 the branch
    constraint forces v >= 2, so expansion is bought through spine
    runs, never flat blocks) until the closed ratio clears `margin`;
    close with the block (2, t0). Returns (t0, blocks, meta)."""
    y = r % 2 ** d
    if y % 2 == 0:
        raise ValueError("class representative must be odd")
    t0 = t_of(y)
    blocks = []
    n, consumed = y, 0
    while consumed < d:
        n, v = syr(n)
        blocks.append((v, t_of(n)))
        consumed += v
    t_cur = blocks[-1][1]
    while t_cur >= 2:
        blocks.append((1, t_cur - 1))
        t_cur -= 1

    def closed_ratio(loops):
        return word_ratio(blocks + [(2, 2), (1, 1)] * loops + [(2, t0)])

    m = 0
    while closed_ratio(m) < margin:
        m += 1
    blocks = blocks + [(2, 2), (1, 1)] * m + [(2, t0)]
    ratio = word_ratio(blocks)
    return t0, blocks, {
        "loops": m, "ratio": ratio,
        "periodic_point": periodic_point(blocks),
        "period": len(blocks),
        "sigma": sum(v for v, _ in blocks),
    }


# ---------------------------------------------------------------- #
# Checks.                                                          #
# ---------------------------------------------------------------- #


def check_lemma_a_sweep(checker, full):
    d_sweep = 6 if full else 4
    classes = [(r, d_sweep) for r in range(1, 2 ** d_sweep, 2)]
    classes += [(2 ** 8 - 1, 8), (105, 7)]  # adversarial classes
    for r, d in classes:
        t0, blocks, meta = lemma_a_word(r, d)
        ok = (is_admissible(t0, blocks)
              and meta["ratio"] >= 2
              and meta["periodic_point"] < 0
              and meta["periodic_point"].denominator % 2 == 1)
        n, _depth = shadow_member(t0, blocks, periods=2)
        p = len(blocks)
        ts, vs = vt_symbols(n, 2 * p)
        tarr, varr = phase_arrays(t0, blocks)
        ok = ok and n % 2 ** d == r % 2 ** d
        ok = ok and vs == varr * 2 and ts[:-1] == tarr * 2
        m = n
        for _ in range(2 * p):
            m, _v = syr(m)
        ok = ok and Fraction(m, n) > meta["ratio"] ** 2
        if not ok:
            checker.check(f"Lemma A sweep: class {r} mod 2^{d}", False)
            return
    checker.check(
        f"Lemma A sweep: {len(classes)} classes (all odd mod "
        f"2^{d_sweep} + adversarial), admissible, ratio >= 2, shadows "
        "in class following 2 exact periods", True)


def check_cycle_words(checker):
    ok = True
    for seed in (-5, -17):
        t0, blocks = cycle_word(seed)
        ok = ok and is_admissible(t0, blocks)
        ok = ok and periodic_point(blocks) == Fraction(seed)
    checker.check(
        "cycle-word consistency: (-5,-7) and (-17) words recover "
        "their periodic points exactly", ok)


def check_case_ii_minus5(checker):
    t0, blocks = cycle_word(-5)
    res = phase_analysis(stop_at_t(2), t0, blocks)
    ok = (res["case"] == "ii" and res["transient"] == []
          and res["cycle"] == [(0, 2)]
          and res["windows"][0]["ratio"] == Fraction(9, 8)
          and res["windows"][0]["t_start"] == res["windows"][0]["t_end"]
          and res["product"] == Fraction(9, 8))
    n, _depth = shadow_member(t0, blocks, periods=6, min_value=10 ** 6)
    m = n
    for _ in range(2):
        m, _v = syr(m)
    ok = ok and t_of(m) == t_of(n) and Fraction(m, n) > Fraction(9, 8)
    checker.check(
        "case ii, stop-at-t=2 on the (-5,-7) word: single pattern, "
        "ratio 9/8, gauge cancels, realized above 10^6", ok)


def check_case_ii_minus17(checker):
    t0, blocks = cycle_word(-17)
    res = phase_analysis(stop_at_t(3), t0, blocks)
    ok = (res["case"] == "ii" and res["transient"] == [(0, 1)]
          and res["cycle"] == [(1, 3), (4, 4)])
    if ok:
        r1, r2 = (w["ratio"] for w in res["windows"])
        ok = (r1, r2) == (Fraction(27, 16), Fraction(81, 128))
        ok = ok and res["product"] == Fraction(2187, 2048) > 1
        ok = ok and all(
            (w["t_start"], w["t_end"]) == (3, 3) for w in res["windows"])
    n, _depth = shadow_member(t0, blocks, periods=6, min_value=10 ** 6)
    n1, _v = syr(n)
    ok = ok and t_of(n1) == 3
    m = n1
    for _ in range(3):
        m, _v = syr(m)
    ok = ok and t_of(m) == 3 and Fraction(m, n1) > Fraction(27, 16)
    checker.check(
        "case ii, stop-at-t=3 on the (-17) word: transient (0,1), "
        "cycle (1,3)->(4,4), ratios 27/16 x 81/128 = 2187/2048, "
        "violating pattern realized above 10^6", ok)


def check_case_i_giveback(checker):
    ok = True
    for seed in (-5, -17):
        t0, blocks = cycle_word(seed)
        res = phase_analysis(stop_giveback, t0, blocks, max_blocks=256)
        ok = ok and res["case"] == "i" and res["dead_phase"] == 0
    checker.check(
        "case i: the give-back rule never fires on either "
        "recharge-cycle word from phase 0", ok)


def check_distance_family_member(checker):
    r, d = (-5 + 2 ** 6) % 2 ** 7, 7  # member_6: v2(n + 5) = 6
    t0, blocks, meta = lemma_a_word(r, d)
    ok = (is_admissible(t0, blocks) and meta["ratio"] >= 2
          and meta["periodic_point"] < 0)
    res = phase_analysis(stop_giveback, t0, blocks, max_blocks=512)
    ok = ok and res["case"] == "i" and res["dead_phase"] == 0
    n, _depth = shadow_member(t0, blocks, periods=2)
    ok = ok and n % 2 ** d == r
    checker.check(
        "distance-family member_6 of x = -5 (class 59 mod 128) hosts "
        "its own expanding word; give-back dead at phase 0", ok)


def check_odd_moduli_and_crt(checker, full):
    t0, blocks = cycle_word(-5)
    ok = True
    for periods in (2, 4, 6) if full else (2, 4):
        n, D = shadow_member(t0, blocks, periods=periods)
        mod = 2 ** D
        ok = ok and {(n + k * mod) % 3 for k in range(3)} == {0, 1, 2}
    # CRT planting (Lemma B' note): members inside every class of the
    # odd-moduli partitions, still following the word.
    p = len(blocks)
    for m_odd in (3, 5):
        n, D = shadow_member(t0, blocks, periods=2)
        mod = 2 ** D
        for c in range(m_odd):
            k = next(k for k in range(m_odd) if (n + k * mod) % m_odd == c)
            member = n + k * mod
            ts, vs = vt_symbols(member, p)
            tarr, varr = phase_arrays(t0, blocks)
            ok = ok and member % m_odd == c and vs == varr
    # mixed modulus 12: Lemma A on the 2-part, CRT on the odd part.
    for c in (1, 3, 5, 7, 9, 11):
        t0c, blocks_c, _meta = lemma_a_word(c % 4, 2)
        n, D = shadow_member(t0c, blocks_c, periods=2)
        mod = 2 ** D
        k = next(k for k in range(3) if (n + k * mod) % 3 == c % 3)
        member = n + k * mod
        ts, vs = vt_symbols(member, len(blocks_c))
        ok = ok and member % 12 == c
        ok = ok and vs == phase_arrays(t0c, blocks_c)[1]
    checker.check(
        "odd moduli never pinned (all residues mod 3 at every probed "
        "depth); CRT plants word-following members in every mod-3, "
        "mod-5, and odd mod-12 class", ok)


def check_history_rule_reachability(checker):
    def rule(ts, vs):
        return ts[0] == 4 and ts[-1] == 1

    t0, blocks = cycle_word(-17)
    res = phase_analysis(rule, t0, blocks, max_blocks=256)
    ok = (res["case"] == "i" and res["transient"] == [(0, 3)]
          and res["dead_phase"] == 3)
    checker.check(
        "history-reading rule (start symbol 4: stop at first t = 1) "
        "fires from phase 0 but is dead at reachable phase 3", ok)


def check_expanding_iff_density(checker):
    words = [cycle_word(-5)[1], cycle_word(-17)[1],
             lemma_a_word(105, 7)[1], lemma_a_word(1, 1)[1]]
    ok = True
    for blocks in words:
        p = len(blocks)
        sigma = sum(v for v, _t in blocks)
        ok = ok and ((3 ** p > 2 ** sigma) == (6 ** p > 2 ** (p + sigma)))
    checker.check(
        "expanding iff ones-density above log2/log6, as the integer "
        "equivalence 3^p > 2^sigma iff 6^p > 2^(p+sigma)", ok)


def check_tiling_bound_repair(checker):
    t0 = 1
    blocks = [(10, 20)] + [(1, t) for t in range(19, 0, -1)]
    p = len(blocks)
    sigma = sum(v for v, _t in blocks)
    R = word_ratio(blocks)
    ok = (p, sigma) == (20, 29) and is_admissible(t0, blocks) and R > 2
    # one-period dip constant c_W = min_j 3^j / 2^{B_j} from phase 0
    tarr, varr = phase_arrays(t0, blocks)
    c_w = min(Fraction(3 ** j, 2 ** sum(varr[:j])) for j in range(1, p + 1))
    ok = ok and c_w == Fraction(3, 2 ** 10) and c_w < 1 / R
    # 21 stop-after-one-block windows: realized lower bound < 1,
    # equal to the dip-corrected bound R^{floor(T/p)} * c_W exactly
    T = 21
    realized = Fraction(3 ** T, 2 ** (sigma + varr[0]))
    ok = ok and realized == R * Fraction(3, 2 ** 10) < 1
    ok = ok and realized == R ** (T // p) * c_w
    # whole periods are exact: T = 100 gives exactly R^5 > 1
    ok = ok and Fraction(3 ** 100, 2 ** (5 * sigma)) == R ** 5 > 1
    checker.check(
        "tiling-bound repair witness: c_W = 3/2^10 < 1/R, 21-block "
        "tiling realizes R*c_W < 1, dip-corrected bound exact, "
        "whole periods give exactly R^5 > 1", ok)


def check_mutations(checker):
    # (a) the flat-padding gadget violates the branch constraint and
    # must be rejected; a checker missing the branch clause accepts it
    flat = [(2, 1), (1, 1), (2, 1)]  # contains a (1, 1) block from t = 1
    ok = not is_admissible(1, flat)

    def admissible_no_branch(t0, blocks):
        if not blocks or blocks[-1][1] != t0:
            return False
        prev_t = t0
        for v, t in blocks:
            if v < 1 or t < 1:
                return False
            if prev_t >= 2 and (v != 1 or t != prev_t - 1):
                return False
            prev_t = t
        return True

    ok = ok and admissible_no_branch(1, flat)
    # (b) a corrupted expected stream is detected by symbol-following
    t0, blocks = cycle_word(-5)
    n, _depth = shadow_member(t0, blocks, periods=2)
    _ts, vs = vt_symbols(n, 2 * len(blocks))
    bad_varr = list(phase_arrays(t0, blocks)[1])
    bad_varr[0] += 1
    ok = ok and vs != bad_varr * 2
    # (c) the trivial-cycle word (1 -> 1, one block (2, 1)) is
    # non-expanding and must be refused
    ok = ok and is_admissible(1, [(2, 1)])
    ok = ok and word_ratio([(2, 1)]) < 1
    ok = ok and periodic_point([(2, 1)]) == 1
    checker.check(
        "mutations: flat gadget rejected (and accepted by a "
        "branch-blind checker), corrupted stream detected, "
        "trivial-cycle word non-expanding", ok)


def main():
    arguments = evidence_parser(
        'Verify L62 (t-gauge capstone): Lemma A in-class expanding '
        'words, the case-i/ii dichotomy with realized (O2) witnesses, '
        'the CRT planting behind Lemma B\', and the residual-gap '
        'reachability witness.').parse_args()
    full = not arguments.quick
    checker = Checker()
    check_lemma_a_sweep(checker, full)
    check_cycle_words(checker)
    check_case_ii_minus5(checker)
    check_case_ii_minus17(checker)
    check_case_i_giveback(checker)
    check_distance_family_member(checker)
    check_odd_moduli_and_crt(checker, full)
    check_history_rule_reachability(checker)
    check_expanding_iff_density(checker)
    check_tiling_bound_repair(checker)
    check_mutations(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())

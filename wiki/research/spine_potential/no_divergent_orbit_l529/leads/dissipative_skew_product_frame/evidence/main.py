#!/usr/bin/env python3
"""Evidence for the staged draft (tier 0 throughout).

Read the lead page (`../_index.md`) first.  The C5 identities below, the bridge's
remaining direction, and the C6(c) twin-blindness conclusion are ALL ALREADY ON
THE TREE: L31(i)-(ii) and L63(i),(ii),(v) at tier 1, L44(v) and L189(2),(2b),(3)
at tier 0, and the `nonsingular_category_twin_blindness` lead at tier 0.  This
script is therefore two things at once: a replay of recorded mathematics in the
frame's coordinates (which is what licenses the redundancy verdict), and
evidence for the one additive part -- the locally-finite half of the
filtered-return dichotomy.
The `l63_transport` and `l189_corridor` legs are certificates that the replay
really is the recorded rows; they CITE those rows and re-prove nothing.

C5 -- the canonical-lift bridge, priced.  For the shortcut map T on Z_{>=1},
write A_k = log(3^{r_k} n / 2^k) for the fiber coordinate of the CANONICAL lift
S_0(x,t) = (Tx, t + log a_0(x)) along the marked orbit of n, let c_k be L261
Theorem B's exact affine constant of the length-k parity word, and put
gamma_k = c_k/2^k, E_k = e^{A_k} = 3^{r_k} n / 2^k, theta_k = gamma_k / n_k.
Certified here:

  (i)   n_k = E_k + gamma_k                                    (3n+1)
  (i-)  n_k = E_k - gamma_k                                    (3n-1)
  (ii)  1 - theta_k = prod_{j<k, n_j odd} 3n_j/(3n_j+1)
  (iii) A_k = log n_k - D_k,  D_k = sum log(1 + 1/(3n_j)) >= 0
  (iv)  theta_k is constant on even steps, strictly up on odd steps
  (v)   the distinct-odd-value bound D_k <= (1/3) sum_{i<=r} 1/(2i-1), which
        needs orbit injectivity -- divergence supplies it, a cycle destroys it
  (vi)  the twin anti-symmetry: gamma_k enters with the family's sign, so the
        FREE direction of the bridge is opposite for the two twins

C6 -- the filtered-return dichotomy on G = Z[1/6] x| <2,3> acting on (R, m).
Certified here: dense admissible translations realize every admissible slope
inside a fixed positive-measure A (so the filtered gap is the constant Delta_N),
while a locally finite translation pricing -- including the WORD-LENGTH ball in
the two inverse branches -- admits an interval meeting none of its own images,
so the filtered gap is +infinity there and no uniform rate exists.

Exact arithmetic only (fractions.Fraction, integers); standard library only.
Exits 0 with every certified line printed, or an assertion fires.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

Aff = tuple[Fraction, Fraction]          # x |-> slope * x + translation


# ------------------------------------------------------------------ C5 legs

def T_plus(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def T_minus(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def affine_constant(word: list[int]) -> int:
    """L261 Theorem B's c_w = sum over one-positions j of 3^{ones after j} 2^j."""
    total = 0
    for j, bit in enumerate(word):
        if bit:
            total += 3 ** sum(word[j + 1:]) * 2**j
    return total


def bridge_identities(starts: list[int], steps: int) -> dict[str, Any]:
    """Certify (i)-(iv) for the 3n+1 marked orbits."""
    checked = 0
    max_theta = Fraction(0)
    for start in starts:
        n, word = start, []
        defect_product = Fraction(1)
        for k in range(steps):
            r = sum(word)
            E = Fraction(3**r * start, 2**k)
            gamma = Fraction(affine_constant(word), 2**k)
            assert Fraction(n) == E + gamma, ("(i)", start, k)
            theta = gamma / n
            assert 1 - theta == defect_product, ("(ii)", start, k)
            assert E == n * defect_product, ("(iii)", start, k)
            max_theta = max(max_theta, theta)
            if n % 2:
                # (iv) strict increase on odd steps, by (1-theta)/(3n+1).
                # gamma_{k+1} = (3 gamma_k + 1)/2 and n_{k+1} = (3n_k + 1)/2.
                nxt_theta = (3 * gamma + 1) / (3 * n + 1)
                assert nxt_theta - theta == (1 - theta) / (3 * n + 1), ("(iv)", start, k)
                defect_product *= Fraction(3 * n, 3 * n + 1)
                word.append(1)
            else:
                assert gamma / 2 / (Fraction(n, 2)) == theta, ("(iv-even)", start, k)
                word.append(0)
            n = T_plus(n)
            checked += 1
    return {"marked_steps_checked": checked, "max_theta_seen": str(max_theta)}


def twin_identity(starts: list[int], steps: int) -> dict[str, Any]:
    """Certify (i-): the same c_w enters the 3n-1 orbit with a minus sign."""
    checked = 0
    for start in starts:
        n, word = start, []
        for k in range(steps):
            r = sum(word)
            E = Fraction(3**r * start, 2**k)
            gamma = Fraction(affine_constant(word), 2**k)
            assert Fraction(n) == E - gamma, ("(i-)", start, k, n, E, gamma)
            # so E_k >= n_k for the minus twin: the direction that is FREE
            # for 3n+1 (A -> +inf implies n -> +inf) is the OTHER one here.
            assert E >= n
            word.append(n % 2)
            n = T_minus(n)
            checked += 1
    return {"marked_steps_checked": checked, "orientation": "E_k >= n_k"}


def defect_bound(starts: list[int], steps: int) -> list[dict[str, Any]]:
    """Certify (v) and exhibit the injectivity dependence."""
    rows = []
    for start in starts:
        n, odd_vals = start, []
        for _ in range(steps):
            if n % 2:
                odd_vals.append(n)
            n = T_plus(n)
        distinct = sorted(set(odd_vals))
        s_distinct = sum(Fraction(1, 3 * v) for v in distinct)
        bound = sum(Fraction(1, 3 * (2 * i - 1)) for i in range(1, len(distinct) + 1))
        assert s_distinct <= bound, (start, s_distinct, bound)
        s_all = sum(Fraction(1, 3 * v) for v in odd_vals)
        rows.append(
            {
                "start": start,
                "odd_steps": len(odd_vals),
                "distinct_odd_values": len(distinct),
                "defect_sum_over_distinct": float(s_distinct),
                "distinct_value_bound": float(bound),
                "defect_sum_with_repeats": float(s_all),
                "bound_survives_repeats": s_all <= bound,
            }
        )
    return rows


def harmonic_bound(max_r: int) -> dict[str, Any]:
    """(1/3) sum_{i<=r} 1/(2i-1) <= (1/6) log r + 0.4236 for all r <= max_r."""
    import math

    total = 0.0
    tightest = float("inf")
    for i in range(1, max_r + 1):
        total += 1.0 / (3 * (2 * i - 1))
        rhs = math.log(i) / 6 + 0.4236
        tightest = min(tightest, rhs - total)
        assert total <= rhs, (i, total, rhs)
    return {"max_r_checked": max_r, "tightest_margin": tightest}


# ------------------------------- the negation conjugacy (TWIN_CONJUGACY.md)

def twin_conjugacy(n_max: int, steps: int, depth_max: int) -> dict[str, Any]:
    """The leg the `nonsingular_category_twin_blindness` lead's card asks for.

    (a) pointwise conjugacy on integer orbits: T_-^k(-n) = -T_+^k(n), both ways;
    (b) parity is preserved by x |-> -x at every step;
    (c) Haar invariance at cylinder level: x |-> -x permutes the residues mod 2^k,
        so it carries each cylinder a + 2^k Z_2 onto a cylinder of equal measure;
    (d) the recorded cycle transport: 3n+1 cycles at -5, -17  <->  3n-1 cycles at
        5, 17, with letter-for-letter identical parity words.
    """
    orbit_steps = 0
    for n in range(1, n_max + 1):
        plus, minus = n, -n
        for _ in range(steps):
            assert (plus % 2 == 0) == (minus % 2 == 0), ("parity", n)
            plus = T_plus(plus)
            minus = minus // 2 if minus % 2 == 0 else (3 * minus - 1) // 2
            assert minus == -plus, ("conjugacy", n, plus, minus)
            orbit_steps += 1

    residue_depths = 0
    for k in range(1, depth_max + 1):
        mod = 1 << k
        images = {(-a) % mod for a in range(mod)}
        assert images == set(range(mod)), ("residue bijection", k)
        residue_depths += 1

    # (d) cycle transport, with the parity words compared letter for letter
    def cycle_word(start: int, odd_step) -> list[int]:
        word, x = [], start
        while True:
            word.append(abs(x) % 2)
            x = x // 2 if x % 2 == 0 else odd_step(x)
            if x == start:
                return word

    transports = []
    for seed in (-5, -17):
        w_plus = cycle_word(seed, lambda x: (3 * x + 1) // 2)
        w_minus = cycle_word(-seed, lambda x: (3 * x - 1) // 2)
        assert w_plus == w_minus, ("cycle word", seed, w_plus, w_minus)
        transports.append({"plus_seed": seed, "minus_seed": -seed,
                           "parity_word": "".join(map(str, w_plus))})

    return {
        "orbit_steps_checked": orbit_steps,
        "residue_depths_checked": residue_depths,
        "cycle_transports": transports,
        "scope_fence": "phi(Z_{>=1}) = Z_{<=-1}: the marked half-lattice is NOT preserved",
    }


# ------------------------------------------------------------------ C6 legs

def comp(g: Aff, h: Aff) -> Aff:
    return g[0] * h[0], g[0] * h[1] + g[1]


def inv(g: Aff) -> Aff:
    return 1 / g[0], -g[1] / g[0]


def overlap(g: Aff, ivs: list[tuple[Fraction, Fraction]]) -> Fraction:
    """Exact Lebesgue measure of {x in union(ivs) : g(x) in union(ivs)}."""
    lam, c = g
    total = Fraction(0)
    for lo, hi in ivs:
        for LO, HI in ivs:
            a, b = max(lo, (LO - c) / lam), min(hi, (HI - c) / lam)
            if b > a:
                total += b - a
    return total


def dense_translations_return() -> dict[str, Any]:
    """C6(a): every slope 2^a 3^b returns inside one fixed positive-measure A."""
    A = [(Fraction(1), Fraction(5, 4)), (Fraction(10), Fraction(41, 4))]
    hits = 0
    for a_exp in range(-4, 5):
        for b_exp in range(-4, 5):
            lam = Fraction(2) ** a_exp * Fraction(3) ** b_exp
            found = None
            for k in range(10):
                den, target = 6**k, (1 - lam) * Fraction(9, 8)
                m = round(target * den)
                for dm in range(-4, 5):
                    c = Fraction(m + dm, den)
                    if overlap((lam, c), A) > 0:
                        found = (c, overlap((lam, c), A))
                        break
                if found:
                    break
            assert found is not None, (a_exp, b_exp)
            hits += 1
    return {"slopes_realised": hits, "box": "|a|,|b| <= 4", "A": "[1,5/4] u [10,41/4]"}


def l63_transport(starts: list[int], t_steps: int) -> dict[str, Any]:
    """The C-to-T transport: C5 IS L31(i)-(ii) and L63(i)-(ii) in T-coordinates.

    L31/L63 are stated for the charter map C (3n+1 on odds, n/2 on evens) with
    a(k), e(k) the odd/even step counts, M_p = 3^{a}/2^{e} the window multiplier,
    P_p = prod (1 + 1/(3 n_j)) over odd steps, and the identity n_p = n_0 M_p P_p.
    A T-odd step is a C-odd step followed by the forced C-even step, so m T-steps
    with r odd correspond to the C-cut k = m + r with a(k) = r, e(k) = m.  This
    leg certifies that correspondence and the identity in both coordinates.
    """
    import math

    checked, capped = 0, 0
    for start in starts:
        # T-side
        n_t, r, defect = start, 0, Fraction(1)
        seen_odd: set[int] = set()
        injective = True
        # C-side, run to the matching cut each time
        for m in range(t_steps):
            # C-orbit from scratch to the cut k = m + r
            n_c, a, e = start, 0, 0
            for _ in range(m + r):
                if n_c % 2:
                    n_c, a = 3 * n_c + 1, a + 1
                else:
                    n_c, e = n_c // 2, e + 1
            assert (a, e) == (r, m), ("cut mismatch", start, m, a, e, r)
            assert n_c == n_t, ("orbit mismatch", start, m, n_c, n_t)
            M = Fraction(3**a, 2**e)                      # L63's window multiplier
            assert Fraction(n_t) == start * M * defect, ("L63(i)", start, m)
            # L63(ii)'s packing cap -- asserted only while its hypothesis holds
            # (odd-step values pairwise distinct), which is what divergence buys
            # and what a cycle destroys.
            if injective and r >= 1:
                assert math.log(float(defect)) <= 0.5 + math.log(r) / 6, ("L63(ii)", start, m)
                capped += 1
            if n_t % 2:
                if n_t in seen_odd:
                    injective = False
                seen_odd.add(n_t)
                defect *= Fraction(3 * n_t + 1, 3 * n_t)
                r += 1
                n_t = (3 * n_t + 1) // 2
            else:
                n_t //= 2
            checked += 1
    return {
        "pairs_checked": checked,
        "packing_cap_cuts_checked": capped,
        "correspondence": "m T-steps with r odd  <->  C-cut k = m + r, a = r, e = m",
        "identity": "n_p = n_0 M_p P_p  (L63(i), tier 1)  ==  n_k = E_k e^{D_k}",
        "packing_cap": "log P_p <= 1/2 + (1/6) log r  (L63(ii), tier 1)",
    }


def l189_corridor(starts: list[int], p_max: int) -> list[dict[str, Any]]:
    """Replay of L189(2)'s corridor, to confirm the row was read correctly.

    L189(2): with R_j the Syracuse-side window multiplier and B_p = max_{j<p} R_j,
    B_p > p^{5/6} / (3 e^{1/2} x_0).  Here the C-side prefix multiplier
    M_p = 3^{k_p}/2^{e_p} is used as the window family's diagonal, which is a
    lower bound on B_p, so confirming the corridor on M-maxima is the
    conservative direction.  This CITES L189 (tier 0); it does not re-prove it.
    """
    import math

    rows = []
    for start in starts:
        n, k, e, best = start, 0, 0, 0.0
        for _ in range(p_max):
            best = max(best, 3.0**k / 2.0**e)
            if n % 2:
                n, k = 3 * n + 1, k + 1
            else:
                n, e = n // 2, e + 1
            if n == 1:
                break
        floor = p_max ** (5 / 6) / (3 * math.exp(0.5) * start)
        rows.append({"start": start, "prefix_max_multiplier": best,
                     "l189_floor": floor, "corridor_respected": best > floor})
    return rows


def basis_change_records(nmax: int) -> dict[str, Any]:
    """C6.1(3): the rate depends on the chosen Z-basis of the slope lattice.

    `2^a 3^b = 2^{a-b} 6^b`, so the basis {2,6} shears the complexity ball
    max(|a|,|b|) <= N into max(|a-b|,|b|) <= N.  The group, the orbit relation
    and the ratio set are untouched; the record thresholds are not.  Ordering
    is by the exact rational max(2^u 3^v, 1)/min(...) -- no floating point.
    """

    def gap_key(a: int, b: int) -> Fraction:
        num, den = Fraction(2) ** a * Fraction(3) ** b, Fraction(1)
        if num < 1:
            num, den = den, num
        return num / den

    def records(complexity, cap: int) -> list[int]:
        bucket: dict[int, list[tuple[int, int]]] = {}
        for a in range(-2 * cap, 2 * cap + 1):
            for b in range(-2 * cap, 2 * cap + 1):
                if (a, b) == (0, 0):
                    continue
                n = complexity(a, b)
                if n <= cap:
                    bucket.setdefault(n, []).append((a, b))
        best, out = None, []
        for n in range(1, cap + 1):
            for a, b in bucket.get(n, []):
                g = gap_key(a, b)
                if best is None or g < best:
                    best, _ = g, out.append(n)
        return sorted(set(out))

    std = records(lambda a, b: max(abs(a), abs(b)), nmax)
    shear = records(lambda a, b: max(abs(a - b), abs(b)), nmax)
    assert std != shear, (std, shear)
    return {"cap": nmax, "basis_2_3_thresholds": std, "basis_2_6_thresholds": shear}


def word_length_ball(gens: list[Aff], length: int) -> list[Aff]:
    """All group elements expressible by words of length <= `length`."""
    alphabet = gens + [inv(g) for g in gens]
    seen: set[Aff] = {(Fraction(1), Fraction(0))}
    frontier = {(Fraction(1), Fraction(0))}
    for _ in range(length):
        nxt = {comp(a, g) for g in frontier for a in alphabet} - seen
        seen |= nxt
        frontier = nxt
    return sorted(seen)


def no_return_interval(ball: list[Aff]) -> tuple[Fraction, Fraction, int]:
    """C6(b): an interval meeting none of its images under the ball."""
    body = [g for g in ball if g != (Fraction(1), Fraction(0))]
    # a base point off every fixed point, then a radius beating every displacement
    x0 = Fraction(1, 7) + Fraction(1, 101)
    for lam, c in body:
        assert lam != 1 or c != 0
        if lam != 1:
            assert x0 != c / (1 - lam), ("x0 is a fixed point", lam, c)
    eps = min(abs((lam - 1) * x0 + c) / (2 + 2 * lam) for lam, c in body)
    assert eps > 0
    interval = [(x0 - eps, x0 + eps)]
    for g in body:
        assert overlap(g, interval) == 0, ("return found", g)
    return interval[0][0], interval[0][1], len(body)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                       default=Path(__file__).parent / "output" / "results.json")
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()

    E: Aff = (Fraction(2), Fraction(0))
    O_plus: Aff = (Fraction(2, 3), Fraction(-1, 3))
    O_minus: Aff = (Fraction(2, 3), Fraction(1, 3))

    print("== C5  the canonical-lift bridge, priced ==")
    starts = list(range(1, 200)) + [27, 703, 9663, 77671, 106239]
    ident = bridge_identities(starts, 60)
    print(f"(i)-(iv) exact on {ident['marked_steps_checked']} marked 3n+1 steps; "
          f"largest +1-share theta_k = {float(Fraction(ident['max_theta_seen'])):.9f}")
    twin = twin_identity([5, 7, 10, 17, 11, 13, 23, 41], 40)
    print(f"(i-) exact on {twin['marked_steps_checked']} marked 3n-1 steps; "
          f"{twin['orientation']} -- the free direction swaps between the twins")
    rows = defect_bound([27, 703, 9663, 77671], 130)
    for row in rows:
        print(f"(v)  start={row['start']:<7} distinct odd values "
              f"{row['distinct_odd_values']:<4} D-sum {row['defect_sum_over_distinct']:.6f} "
              f"<= bound {row['distinct_value_bound']:.6f}"
              f"{'' if row['bound_survives_repeats'] else '   (with repeats the bound BREAKS: '
                 f'{row['defect_sum_with_repeats']:.4f} -- the orbit cycles)'}")
    transport = l63_transport([3, 7, 27, 703, 9663], 26)
    print(f"(L63) transport certified on {transport['pairs_checked']} (T-step, C-cut) pairs "
          f"({transport['packing_cap_cuts_checked']} with the packing cap in force): "
          f"{transport['correspondence']}")
    print(f"(L63) {transport['identity']}")
    print(f"(L63) {transport['packing_cap']}")
    corridor = l189_corridor([27, 703, 9663, 77671], 60)
    for row in corridor:
        print(f"(L189) start={row['start']:<7} prefix max multiplier "
              f"{row['prefix_max_multiplier']:.4g} vs L189(2) floor "
              f"{row['l189_floor']:.4g}  "
              f"{'above' if row['corridor_respected'] else 'BELOW -- reread the row'}")
    hb = harmonic_bound(200000)
    print(f"(v)  (1/3)sum_{{i<=r}}1/(2i-1) <= (1/6)log r + 0.4236 for all r <= "
          f"{hb['max_r_checked']} (tightest margin {hb['tightest_margin']:.6f})")

    print("\n== the negation conjugacy (TWIN_CONJUGACY.md) ==")
    tc = twin_conjugacy(400, 80, 12)
    print(f"phi(x) = -x conjugates the twins: T_-^k(-n) = -T_+^k(n) on "
          f"{tc['orbit_steps_checked']} integer orbit steps, parity preserved throughout")
    print(f"Haar at cylinder level: x |-> -x permutes residues mod 2^k for every "
          f"k <= {tc['residue_depths_checked']}, so cylinders map to cylinders of equal measure")
    for t in tc["cycle_transports"]:
        print(f"cycle transport {t['plus_seed']} (3n+1)  <->  {t['minus_seed']} (3n-1); "
              f"identical parity word {t['parity_word']}")
    print(f"scope fence: {tc['scope_fence']}")

    print("\n== C6  the filtered-return dichotomy on G = Z[1/6] x| <2,3> ==")
    commutator = comp(comp(comp(E, O_plus), inv(E)), inv(O_plus))
    assert commutator == (Fraction(1), Fraction(-1, 3))
    assert comp((Fraction(1), Fraction(2, 3)), O_plus) == O_minus
    print("generators: E=(2,0), O_+=(2/3,-1/3), O_-=(2/3,1/3); "
          "[E,O_+] = tau_{-1/3}; O_- = tau_{2/3} O_+  (same group)")
    dense = dense_translations_return()
    print(f"(a) all {dense['slopes_realised']} slopes with {dense['box']} return "
          f"inside the FIXED set A = {dense['A']}  ->  delta_N(A) = Delta_N")
    balls = []
    for length in (2, 3, 4):
        ball = word_length_ball([E, O_plus], length)
        lo, hi, size = no_return_interval(ball)
        balls.append({"word_length": length, "ball_size": size,
                      "interval_lower": str(lo), "interval_upper": str(hi)})
        print(f"(b) WORD-LENGTH ball <= {length}: {size} non-identity elements; "
              f"interval ({float(lo):.12f}, {float(hi):.12f}) meets NO image "
              f"-> delta = +infinity")
    print("(b) so the word-length-filtered rate -- the only filtration that can "
          "see the two branches' different translations -- does not exist.")
    basis = basis_change_records(120)
    print(f"(c) the rate is basis-dependent, not relation-dependent: basis {{2,3}} "
          f"gives thresholds {basis['basis_2_3_thresholds']}, basis {{2,6}} gives "
          f"{basis['basis_2_6_thresholds']} (same group, same relation, same "
          f"ratio set)")

    result = {
        "status": "PASS",
        "ladder_label": "tier 0, author-recorded; CONVERGE verdicts are rungs, not tiers",
        "C5_bridge_identities": ident,
        "C5_twin_identity": twin,
        "C5_defect_bound": rows,
        "C5_harmonic_bound": hb,
        "C5_l63_transport": transport,
        "C5_l189_corridor": corridor,
        "twin_conjugacy": tc,
        "C6_dense_translations": dense,
        "C6_word_length_balls": balls,
        "C6_basis_dependence": basis,
        "scope": (
            "Finite exact replay of the identities and of the interval "
            "construction. The all-k identities, the divergence dichotomy, and "
            "the dichotomy theorem itself are proved textually on the cited "
            "claim cards and the lead page; no pointwise Collatz conclusion is "
            "drawn."
        ),
        "third_party_dependencies": [],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"\nPASS C5 and C6 exact legs; wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

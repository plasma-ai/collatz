#!/usr/bin/env python3
"""Exact depth-three certificate count on corner band r = 20 (lead, tier 0).

The lead extends L718's depth-two cylinder construction by one more run and
jump.  Candidates are ``x = 2^21 v - 1`` of corner band ``r = 20``; the phase
``v`` is covered by disjoint residue classes that fix the crossing profile
``(g, d, h, e, t, f)`` far enough to decide the depth-three alpha test.  Every
class is counted exactly at the integer endpoints, every stopped chain is a
subset of a class that is empty in the band, and the threshold ``H_3`` of
L620(B) is proved on every candidate by integer bounds.  This program
re-derives each step from the definitions, with exact integers and
``Fraction`` in every decision:

  1. BAND       -- ``v_min``, ``v_max`` and the population from the pinned
                   tie-audited edges ``b_20``, ``b_21`` (L369); the population
                   must equal L369's certified count 537,027,836,109.
  2. RESIDUES   -- the closed-form residue classes for ``g, d, h, e`` (L718's
                   Lemma 1) and for the new levels ``t, f`` (Lemma 1') contain
                   exactly the phases whose profile they describe, on a
                   deterministic grid of phases inside and outside the band.
  3. TREE       -- the fire-leaf partition with sound tail-stopping only,
                   every class computed two ways (closed form and
                   lift-by-testing) with equality at every node; disjointness
                   of all retained leaves; the integer ``f_0`` formula against
                   rational search on every leaf; exhaustion identities per
                   prefix, per delay class and globally; the exact totals
                   ``C_1``, ``C_2`` (L718's witnesses), ``C_3`` and the
                   residual against the recorded witnesses.
  4. RECOUNT    -- a bounded rectangular recount by closed forms only, with no
                   lifting and no chain-breaking, over the proved profile box,
                   accounting for every candidate as firing or residual.
  5. BRUTE      -- direct per-candidate evaluation on sub-intervals at both
                   band endpoints and in the interior must equal the tree
                   restricted to the same sub-interval at all three depths.
  6. WALKS      -- the first and last member of every occupied depth-three
                   leaf, located by direct odd-map iteration of ``x``, has the
                   leaf's profile and fires at depth three.
  7. THRESHOLD  -- exact integer bounds for ``g, d, h, e, t, f`` over the
                   band, hence ``D_3 + 2 E_3 <= (K - 20)/2`` on every
                   candidate and ``j_3 < K``; ``alpha_3 = 1`` is impossible by
                   parity; ``f_0`` is the least firing valuation.
  8. IDENTITY   -- on small cells with ``Delta > 0``, the depth-three partial
                   sum computed from the letter word equals the closed form
                   and the displacement identity of L620(B) at ``nu = 3``;
                   the sum never exceeds the full excess; whenever
                   ``alpha_3 > 1`` and ``H_3`` hold the kill follows; and
                   instances with ``alpha_3 > 1`` but a failing threshold are
                   counted, showing the threshold is load-bearing.
  9. ENDPOINTS  -- the retained family's exact count differs from its periodic
                   mass prediction by less than the number of cylinders; the
                   Haar comparison with L620's ``sigma_3`` display is printed
                   for information only and decides nothing.

``--quick`` shrinks the brute-force blocks to 2*10^5 phases each and walks a
tenth of the occupied leaves; the default run uses 10^6 per block and walks
every occupied leaf.  The planted controls ``--control break-on-exact``,
``--control wrong-residue``, ``--control omit-upper``, ``--control small-K``
and ``--control split-automatic`` are defects and must exit 1.  No random
sampling; no Python ``assert`` statements. Runtime is approximately a minute,
depending on the machine. The default run also checks every retained witness
record. ``--write-witness PATH`` rebuilds that file after successful checks.
The hard object and wall-clock limits are ``--max-cylinders`` (at most
1,000,000, including whole-prefix supports) and ``--max-seconds`` (default
300, clamped to a positive STEP_LIMIT_SECONDS when present). A limit or
SIGTERM exits 2 and writes an explicit partial construction to
``--partial-output``; no partial execution reports the complete result.
"""

from __future__ import annotations

import gzip
import json
import os
import signal
import sys
import time
from argparse import Namespace
from collections import Counter
from collections.abc import Callable
from fractions import Fraction
from pathlib import Path
from types import FrameType

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
R = 20
K_CELL = 205_632_218_873_398_596_256
A_CELL = 325_919_355_854_421_968_365
B_20 = 11_238_380_378_094_678_391_265  # floor(F(1 + q^20)), L369 tie-audited
B_21 = 11_237_254_149_094_126_013_277  # floor(F(1 + q^21)), L369 tie-audited
N_20_CERTIFIED = 537_027_836_109  # L369 band form, r = 20
C_1_RECORDED = 230_153_615_701  # L718's recorded depth-one count
C_2_RECORDED = 452_598_119_648  # L718's recorded depth-two count
C_3_RECORDED = 501_465_628_781  # this lead's recorded depth-three count
RESIDUAL_RECORDED = 35_562_207_328  # this lead's recorded depth-three complement
LEAVES_RECORDED = (
    137_670,
    46_715,
    12_274,
)  # f-tail leaves: retained, occupied, singleton
PREFIXES_RECORDED = 19_278  # occupied depth-two surviving prefixes (g, d, h, e)
DEPTH_TWO_LEAVES_RECORDED = 3_685  # L718's d-tail and e-tail leaves
CYLINDER_CAP = 1_000_000  # hard ceiling, including exact-prefix supports
WITNESS = Path(__file__).with_name('assets') / 'band20_depth3.json.gz'
SIGMA_3_DISPLAY = (
    '0.066220417180682',
    '0.066220417180685',
)  # L620 bracket (comparison only)

WRONG_RESIDUE = False  # planted control: corrupt the f-level closed form


class ConstructionLimit(RuntimeError):
    """Stop execution while preserving the completed cylinder records."""


def write_payload(path: Path, payload: dict) -> None:
    """Write exact mathematical data with reproducible gzip bytes."""
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = (
        json.dumps(payload, sort_keys=True, separators=(',', ':')) + '\n'
    ).encode()
    temporary = path.with_name(path.name + '.tmp')
    try:
        temporary.write_bytes(gzip.compress(encoded, mtime=0))
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def accounting_supports(leaves: list[dict]) -> list[dict]:
    """Return the disjoint processed supports, including both f outcomes."""
    return [
        {'c': leaf['whole_c'], 'M': leaf['whole_M'], 'n': leaf['whole_n']}
        if leaf['kind'] == 'f_tail'
        else {'c': leaf['c'], 'M': leaf['M'], 'n': leaf['n']}
        for leaf in leaves
    ]


def partition_payload(leaves: list[dict], lo: int, hi: int) -> dict:
    """Describe retained firings, exact nonfirings and the unclassified set.

    An f record's nonfiring support is its whole cylinder minus its firing
    subcylinder.  The unclassified set is [lo, hi] minus the union of all
    accounting_supports.  No unvisited branch is silently declared empty.
    These are construction data; their validation status is recorded separately.
    """
    c1 = sum(leaf['n'] for leaf in leaves if leaf['kind'] == 'd_tail')
    c2 = sum(leaf['n'] for leaf in leaves if leaf['kind'] != 'f_tail')
    c3 = sum(leaf['n'] for leaf in leaves)
    nonfiring = sum(
        leaf['whole_n'] - leaf['n'] for leaf in leaves if leaf['kind'] == 'f_tail'
    )
    support_count = sum(2 if leaf['kind'] == 'f_tail' else 1 for leaf in leaves)
    return {
        'format': 'finite_band_depth3_v1',
        'cell': {'K': K_CELL, 'A': A_CELL, 'r': R, 'b20': B_20, 'b21': B_21},
        'phase_interval': [lo, hi],
        'counts': {
            'population': hi - lo + 1,
            'known_C1': c1,
            'known_C2': c2,
            'known_C3': c3,
            'known_nonfiring': nonfiring,
            'unclassified': hi - lo + 1 - c3 - nonfiring,
        },
        'stored_cylinders': support_count,
        'leaves': leaves,
        'nonfiring_set': 'phase interval intersect union of whole cylinder minus firing cylinder for each f_tail',
        'unclassified_set': 'phase interval minus union of accounting supports',
    }


def supports_valid(leaves: list[dict], lo: int, hi: int) -> bool:
    """Check endpoint counts, f-tail inclusion and disjoint accounted supports."""
    for leaf in leaves:
        if leaf['n'] != class_count(leaf['c'], leaf['M'], lo, hi):
            return False
        if leaf['kind'] != 'f_tail':
            continue
        c, m, n = leaf['whole_c'], leaf['whole_M'], leaf['whole_n']
        if n != class_count(c, m, lo, hi) or not 0 <= leaf['n'] <= n:
            return False
        if leaf['M'] % m or (leaf['c'] - c) % m:
            return False
        if (c, m) != class_f_ge(
            leaf['g'], leaf['d'], leaf['h'], leaf['e'], leaf['t'], 1
        ):
            return False
    return disjoint(accounting_supports(leaves))


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def profile(v: int, r: int = R) -> tuple[int, int, int, int, int, int]:
    """Return the depth-three crossing profile (g, d, h, e, t, f) of x = 2^(r+1) v - 1."""
    g = v2(v)
    s = r + 1 + g
    u = v >> g
    t1 = 3**s * u - 1
    d = v2(t1)
    y = t1 >> d
    h = v2(y + 1)
    up = (y + 1) >> h
    t2 = 3**h * up - 1
    e = v2(t2)
    z = t2 >> e
    t = v2(z + 1)
    upp = (z + 1) >> t
    return g, d, h, e, t, v2(3**t * upp - 1)


def alpha1(g: int, d: int) -> Fraction:
    """Return the depth-one alpha of the profile."""
    return (2**d - 1) * Q ** (1 + g)


def alpha2(g: int, d: int, h: int, e: int) -> Fraction:
    """Return the depth-two alpha of the profile."""
    return alpha1(g, d) + 2**d * (2**e - 1) * Q ** (1 + g + h)


def alpha3(g: int, d: int, h: int, e: int, t: int, f: int) -> Fraction:
    """Return the depth-three alpha of the profile."""
    return alpha2(g, d, h, e) + 2 ** (d + e) * (2**f - 1) * Q ** (1 + g + h + t)


def dmax(g: int) -> int:
    """Return the largest first jump surviving the alpha-one test at delay g."""
    d = 1
    while (2 ** (d + 1) - 1) * 2 ** (g + 1) <= 3 ** (g + 1):
        d += 1
    return d


def e_threshold(g: int, d: int, h: int) -> int:
    """Return the least e >= 1 with alpha_2 > 1 (alpha_1 <= 1 assumed), exactly (L718)."""
    a = (2**d - 1) * 2 ** (1 + g) * 3**h
    b = 2**d * 2 ** (1 + g + h)
    t = 3 ** (1 + g + h)
    return ((t - a) // b + 1).bit_length()


def f_threshold(g: int, d: int, h: int, e: int, t: int) -> int:
    """Return the least f >= 1 with alpha_3 > 1 (alpha_2 <= 1 assumed), exactly.

    Clearing the denominator T = 3^(1+g+h+t): alpha_3 > 1 iff
    (2^f - 1) B > T - A_2 with A_2 = T alpha_2 (an integer) and
    B = 2^(d+e) 2^(1+g+h+t); with m = (T - A_2) // B this is 2^f >= m + 2, so
    f_0 = bit_length(m + 1).  Leg 3 checks this against the definition on
    every leaf.
    """
    big_t = 3 ** (1 + g + h + t)
    a2 = alpha2(g, d, h, e) * big_t
    b = 2 ** (d + e) * 2 ** (1 + g + h + t)
    return ((big_t - a2.numerator) // b + 1).bit_length()


def f_threshold_by_definition(g: int, d: int, h: int, e: int, t: int) -> int:
    """Return the least f >= 1 with alpha_3 > 1 by direct rational search."""
    f = 1
    while alpha3(g, d, h, e, t, f) <= 1:
        f += 1
    return f


def class_count(c: int, m: int, lo: int, hi: int) -> int:
    """Return #{v in [lo, hi] : v == c mod m}."""
    return (hi - c) // m - (lo - 1 - c) // m


# ------------------------------------------------------------ Lemma 1 residues
def class_g(g: int) -> tuple[int, int]:
    """Return (residue, modulus) of {v : v_2(v) = g}."""
    return 2**g, 2 ** (g + 1)


def class_d_ge(g: int, k: int, r: int = R) -> tuple[int, int]:
    """Return the class {v_2(v) = g, d >= k}: u == 3^(-s) mod 2^k."""
    s = r + 1 + g
    return 2**g * pow(3, -s, 2**k), 2 ** (g + k)


def class_h_ge(g: int, k: int, m: int, r: int = R) -> tuple[int, int]:
    """Return the class {g, d = k, h >= m}: 3^s u == 1 - 2^k mod 2^(k+m)."""
    s = r + 1 + g
    mod = 2 ** (k + m)
    return 2**g * ((pow(3, -s, mod) * (1 - 2**k)) % mod), 2 ** (g + k + m)


def class_e_ge(g: int, k: int, m: int, n: int, r: int = R) -> tuple[int, int]:
    """Return the class {g, d = k, h = m, e >= n}: u' == 3^(-m) mod 2^n."""
    s = r + 1 + g
    mod = 2 ** (k + m + n)
    target = (2**m * pow(3, -m, 2**n)) % 2 ** (m + n)  # y + 1 mod 2^(m+n)
    return 2**g * ((pow(3, -s, mod) * (1 + 2**k * (target - 1))) % mod), 2 ** (
        g + k + m + n
    )


# ----------------------------------------------------------- Lemma 1' residues
def class_t_ge(g: int, k: int, m: int, n: int, p: int, r: int = R) -> tuple[int, int]:
    """Return the class {g, d = k, h = m, e = n, t >= p}.

    t >= p iff 3^m u' - 1 == -2^n mod 2^(n+p): the right side has valuation
    exactly n, so e = n exactly and z == -1 mod 2^p.  Pull back through
    u' = (y+1)/2^m and y = (3^s u - 1)/2^k to a class of u modulo
    2^(k+m+n+p), hence of v modulo 2^(g+k+m+n+p).
    """
    s = r + 1 + g
    mod = 2 ** (k + m + n + p)
    up_target = (pow(3, -m, 2 ** (n + p)) * (1 - 2**n)) % 2 ** (n + p)  # u' mod 2^(n+p)
    y1_target = (2**m * up_target) % 2 ** (m + n + p)  # y + 1 mod 2^(m+n+p)
    return 2**g * ((pow(3, -s, mod) * (1 + 2**k * (y1_target - 1))) % mod), 2 ** (
        g + k + m + n + p
    )


def class_f_ge(
    g: int, k: int, m: int, n: int, p: int, w: int, r: int = R
) -> tuple[int, int]:
    """Return the class {g, d = k, h = m, e = n, t = p, f >= w}.

    f >= w iff u'' == 3^(-p) mod 2^w iff z + 1 == 2^p 3^(-p) mod 2^(p+w)
    (valuation exactly p, so t = p exactly).  Pull back through
    z = (3^m u' - 1)/2^n, u' = (y+1)/2^m and y = (3^s u - 1)/2^k; each inner
    value is odd, so the earlier valuations are fixed exactly.
    """
    s = r + 1 + g
    mod = 2 ** (k + m + n + p + w)
    inverse_mod = 2 ** (w - 1) if WRONG_RESIDUE else 2**w  # planted defect
    z1_target = (2**p * pow(3, -p, inverse_mod)) % 2 ** (p + w)  # z + 1 mod 2^(p+w)
    up_target = (pow(3, -m, 2 ** (n + p + w)) * (1 + 2**n * (z1_target - 1))) % 2 ** (
        n + p + w
    )  # u' mod 2^(n+p+w)
    y1_target = (2**m * up_target) % 2 ** (m + n + p + w)  # y + 1 mod 2^(m+n+p+w)
    return 2**g * ((pow(3, -s, mod) * (1 + 2**k * (y1_target - 1))) % mod), 2 ** (
        g + k + m + n + p + w
    )


def in_class(v: int, cm: tuple[int, int]) -> bool:
    """Return whether v lies in the class (residue, modulus)."""
    return (v - cm[0]) % cm[1] == 0


def band_bounds(lo: int, hi: int) -> dict[str, int]:
    """Bound every actual depth-three profile in the positive phase interval.

    Put X = 3^(21+g) (v/2^g).  For each realized g, X <= t1 < 2^(b+1), where
    b = bit_length(t1) - 1.  Since d >= 1, y + 1 <= 2^b, so d, h <= b.  Also
    y + 1 <= X and 2^b (3^h u') <= 3^b X <= t3, so 3^h u' < 2^e_bound and
    e <= e_bound (L718).  Then z + 1 <= (3^h u' + 1)/2 <= 2^(e_bound - 1), so
    t <= t_bound = e_bound - 1; and 3^t u'' = (3/2)^t (z + 1) <= 3^t_bound,
    so 3^t u'' < 2^f_bound with f_bound = bit_length(3^t_bound) and
    f < f_bound.  These deliberately loose bounds cover all candidates,
    including every member of the valuation tails represented by leaves.
    """
    g_max = max(
        g for g in range(hi.bit_length()) if class_count(*class_g(g), lo, hi) > 0
    )
    t1 = max(3 ** (R + 1 + g) * (hi >> g) for g in range(g_max + 1))
    d_bound = t1.bit_length() - 1
    t3 = 3**d_bound * t1
    e_bound = t3.bit_length() - d_bound
    t_bound = e_bound - 1
    f_bound = (3**t_bound).bit_length()
    return {
        'g_max': g_max,
        'd_bound': d_bound,
        'e_bound': e_bound,
        't_bound': t_bound,
        'f_bound': f_bound,
        't1': t1,
        't3': t3,
        'D3': d_bound + e_bound + f_bound,
        'E3': 1 + g_max + d_bound + t_bound,
        'worst': d_bound + e_bound + f_bound + 2 * (1 + g_max + d_bound + t_bound),
        'horizon': R + 1 + g_max + d_bound + t_bound,
    }


def lift(c: int, m: int, pred: Callable[[int], bool]) -> tuple[int, int]:
    """Refine the class (c mod m) to the lift (mod 2m) on which pred holds.

    Sound when pred is constant on each lift; the caller supplies a predicate
    that depends only on v mod 2m inside the class.
    """
    return (c if pred(c) else c + m), 2 * m


# -------------------------------------------------------------- the partition
def fire_leaves(
    lo: int,
    hi: int,
    *,
    break_on_exact: bool = False,
    split_automatic: bool = False,
    cap: int = CYLINDER_CAP,
    state: dict | None = None,
) -> dict:
    """Return the depth-three fire partition of the phases in [lo, hi].

    Each leaf is a residue class on which the alpha test fires at some depth
    at most three; the separate band bound supplies H_3 for its members in
    the band: a whole tail ``{g, d >= k}`` with ``alpha_1(g, k) > 1`` (L718),
    a tail ``{g, d, h, e >= e_0}`` (L718), or a tail ``{g, d, h, e, t, f >= f_0}``
    (this lead).  A chain stops only when a TAIL class (``d >= k``,
    ``h >= m``, ``t >= p``) is empty in the band, since its deeper members are
    subsets; an empty EXACT class is skipped, never used to stop.  Every class
    is computed by the closed form and by lift-by-testing; any disagreement
    is recorded.  Exhaustion identities are recorded per exact ``(g,d,h,e)``
    prefix and per delay class.

    ``break_on_exact`` plants the defect of stopping the ``h`` chain at an
    empty exact ``(g, d, h)`` class (it drops occupied deeper classes).
    ``split_automatic`` plants spurious splits at the automatic first levels.
    Before each append, count the firing cylinder and, for an f-tail, its
    exact-prefix support against ``cap``.  Exceeding the cap raises
    ConstructionLimit; ``state['leaves']`` retains only completed records.
    Partial totals are reconstructed from those records, never from loop
    accumulators that may be between updates when interrupted.
    """
    if not 1 <= cap <= CYLINDER_CAP:
        raise ValueError(f'cap must be between 1 and {CYLINDER_CAP}')
    leaves, mismatches, nodes = [], 0, 0
    if state is not None:
        state.update(leaves=leaves, phase_interval=[lo, hi])
    stored_cylinders = 0

    def retain(leaf: dict) -> None:
        nonlocal stored_cylinders
        cost = 2 if leaf['kind'] == 'f_tail' else 1
        if stored_cylinders + cost > cap:
            raise ConstructionLimit('cylinder_cap')
        leaves.append(leaf)
        stored_cylinders += cost

    c1 = c2 = c3 = residual = prefixes = 0
    exhaustion_ok = True
    g = 0
    while 2**g <= hi:
        cg = class_g(g)
        n_g = class_count(*cg, lo, hi)
        if n_g == 0:
            g += 1
            continue
        covered_g = 0
        ck, k = cg, 0
        while True:
            k += 1
            closed = class_d_ge(g, k)
            if k >= 2 or split_automatic:
                ck = lift(*ck, lambda w, k=k: profile(w)[1] >= k)
            else:
                ck = cg
            nodes += 1
            if not split_automatic and ck != closed:
                mismatches += 1
            n_ge = class_count(*ck, lo, hi)
            if n_ge == 0:
                break  # tail class empty: every deeper d is a subset
            if alpha1(g, k) > 1:
                c1 += n_ge
                c2 += n_ge
                c3 += n_ge
                covered_g += n_ge
                retain(
                    {
                        'kind': 'd_tail',
                        'g': g,
                        'd': k,
                        'c': ck[0],
                        'M': ck[1],
                        'n': n_ge,
                    }
                )
                break
            cd = lift(*ck, lambda w, k=k: profile(w)[1] == k)  # exact d = k
            n_d = class_count(*cd, lo, hi)
            covered_g += n_d
            if n_d == 0:
                continue  # exact class empty: skip, do not stop the chain
            covered_d = 0
            cm, m = cd, 0
            while True:
                m += 1
                closed = class_h_ge(g, k, m)
                if m >= 2 or split_automatic:
                    cm = lift(*cm, lambda w, m=m: profile(w)[2] >= m)
                else:
                    cm = cd
                nodes += 1
                if not split_automatic and cm != closed:
                    mismatches += 1
                if class_count(*cm, lo, hi) == 0:
                    break  # tail class empty
                ch = lift(*cm, lambda w, m=m: profile(w)[2] == m)  # exact h = m
                n_h = class_count(*ch, lo, hi)
                covered_d += n_h
                if n_h == 0:
                    if break_on_exact:
                        break  # planted defect: an exact class may not stop a chain
                    continue
                e0 = e_threshold(g, k, m)
                ce = ch
                for n in range(1, e0 + 1):
                    if n >= 2 or split_automatic:
                        ce = lift(*ce, lambda w, n=n: profile(w)[3] >= n)
                    nodes += 1
                    closed = class_e_ge(g, k, m, n)
                    if not split_automatic and ce != closed:
                        mismatches += 1
                    if n == e0:
                        break
                    # exact e = n inside the depth-two complement: the third level
                    cn = lift(*ce, lambda w, n=n: profile(w)[3] == n)
                    n_e = class_count(*cn, lo, hi)
                    if n_e == 0:
                        continue
                    prefixes += 1
                    covered_e = 0
                    ct, p = cn, 0
                    while True:
                        p += 1
                        closed = class_t_ge(g, k, m, n, p)
                        if p >= 2 or split_automatic:
                            ct = lift(*ct, lambda w, p=p: profile(w)[4] >= p)
                        else:
                            ct = cn
                        nodes += 1
                        if not split_automatic and ct != closed:
                            mismatches += 1
                        if class_count(*ct, lo, hi) == 0:
                            break  # tail class empty
                        cp = lift(*ct, lambda w, p=p: profile(w)[4] == p)  # exact t = p
                        n_t = class_count(*cp, lo, hi)
                        covered_e += n_t
                        if n_t == 0:
                            continue
                        f0 = f_threshold(g, k, m, n, p)
                        cf = cp
                        for w_ in range(1, f0 + 1):
                            if w_ >= 2 or split_automatic:
                                cf = lift(*cf, lambda w, w_=w_: profile(w)[5] >= w_)
                            nodes += 1
                        closed = class_f_ge(g, k, m, n, p, f0)
                        if not split_automatic and cf != closed:
                            mismatches += 1
                        n_f = class_count(*cf, lo, hi)
                        c3 += n_f
                        residual += n_t - n_f
                        retain(
                            {
                                'kind': 'f_tail',
                                'g': g,
                                'd': k,
                                'h': m,
                                'e': n,
                                't': p,
                                'f0': f0,
                                'c': cf[0],
                                'M': cf[1],
                                'n': n_f,
                                'whole_c': cp[0],
                                'whole_M': cp[1],
                                'whole_n': n_t,
                            }
                        )
                    exhaustion_ok &= (
                        covered_e == n_e
                    )  # every member of the prefix has some t
                n_fire = class_count(*ce, lo, hi)
                c2 += n_fire
                c3 += n_fire
                retain(
                    {
                        'kind': 'e_tail',
                        'g': g,
                        'd': k,
                        'h': m,
                        'e0': e0,
                        'c': ce[0],
                        'M': ce[1],
                        'n': n_fire,
                    }
                )
            exhaustion_ok &= (
                covered_d == n_d
            )  # every member of the exact d class has some h
        exhaustion_ok &= covered_g == n_g  # the d tail and the exact d classes cover g
        g += 1
    return {
        'leaves': leaves,
        'C1': c1,
        'C2': c2,
        'C3': c3,
        'residual': residual,
        'prefixes': prefixes,
        'nodes': nodes,
        'mismatches': mismatches,
        'exhaustion_ok': exhaustion_ok,
        'stored_cylinders': stored_cylinders,
        'capped': False,
    }


def bounded_recount(lo: int, hi: int, bounds: dict[str, int]) -> dict:
    """Recount by closed-form classes on a bounded rectangular grid.

    This uses no binary lifting and no chain-breaking.  For every g up to the
    proven band bound, split off its d-tail; then visit every
    1 <= d <= dmax(g), 1 <= h <= d_bound, 1 <= e <= e_0 - 1 and
    1 <= t <= t_bound.  An empty exact cell contributes nothing and is never
    used to stop a loop.  The f-threshold splits each exact (g,d,h,e,t) class
    into firing and residual members.  The profile bounds justify exhaustion
    of all candidates.
    """
    c1 = c2 = c3 = residual = 0
    partition_ok = True
    for g in range(bounds['g_max'] + 1):
        one = class_count(*class_d_ge(g, dmax(g) + 1), lo, hi)
        c1 += one
        c2 += one
        c3 += one
        covered = one
        for d in range(1, dmax(g) + 1):
            for h in range(1, bounds['d_bound'] + 1):
                whole = class_count(*class_e_ge(g, d, h, 1), lo, hi)
                covered += whole
                if whole == 0:
                    continue
                e0 = e_threshold(g, d, h)
                fired = class_count(*class_e_ge(g, d, h, e0), lo, hi)
                c2 += fired
                c3 += fired
                covered_h = fired
                for e in range(1, e0):
                    n_e = class_count(*class_t_ge(g, d, h, e, 1), lo, hi)
                    covered_h += n_e
                    if n_e == 0:
                        continue
                    covered_e = 0
                    for t in range(1, bounds['t_bound'] + 1):
                        n_t = class_count(*class_f_ge(g, d, h, e, t, 1), lo, hi)
                        if n_t == 0:
                            continue
                        covered_e += n_t
                        passed = class_count(
                            *class_f_ge(g, d, h, e, t, f_threshold(g, d, h, e, t)),
                            lo,
                            hi,
                        )
                        c3 += passed
                        residual += n_t - passed
                        partition_ok &= 0 <= passed <= n_t
                    partition_ok &= covered_e == n_e
                partition_ok &= covered_h == whole
        partition_ok &= covered == class_count(*class_g(g), lo, hi)
    return {
        'C1': c1,
        'C2': c2,
        'C3': c3,
        'residual': residual,
        'partition_ok': partition_ok,
    }


def word_profile(v: int, horizon: int) -> tuple[int, int, int, int, int, int] | None:
    """Locate the first three non-one letters by direct odd-map iteration."""
    x = 2 ** (R + 1) * v - 1
    crossings = []
    for j in range(1, horizon + 1):
        t = 3 * x + 1
        a = v2(t)
        x = t >> a
        if a > 1:
            crossings.append((j, a - 1))
            if len(crossings) == 3:
                (s, d), (j2, e), (j3, f) = crossings
                return s - (R + 1), d, j2 - s, e, j3 - j2, f
    return None


def brute(lo: int, hi: int) -> tuple[int, int, int]:
    """Return (C_1, C_2, C_3) on [lo, hi] by evaluating every phase directly."""
    c1 = c2 = c3 = 0
    for v in range(lo, hi + 1):
        g, d, h, e, t, f = profile(v)
        if alpha1(g, d) > 1:
            c1 += 1
            c2 += 1
            c3 += 1
        elif alpha2(g, d, h, e) > 1:
            c2 += 1
            c3 += 1
        elif alpha3(g, d, h, e, t, f) > 1:
            c3 += 1
    return c1, c2, c3


def disjoint(leaves: list[dict]) -> bool:
    """Return whether the leaf classes are pairwise disjoint.

    Two classes (c_1, M_1), (c_2, M_2) with M_1 <= M_2 meet iff
    c_2 == c_1 mod M_1.  Index residues by modulus and test each leaf against
    every modulus not exceeding its own; a repeated (c, M) is an overlap.
    """
    by_mod: dict[int, Counter] = {}
    for leaf in leaves:
        by_mod.setdefault(leaf['M'], Counter())[leaf['c'] % leaf['M']] += 1
    moduli = sorted(by_mod)
    for leaf in leaves:
        for m1 in moduli:
            if m1 > leaf['M']:
                break
            hits = by_mod[m1][leaf['c'] % m1]
            if hits > (1 if m1 == leaf['M'] else 0):
                return False
    return True


def cap_check(lo: int) -> bool:
    """Check actual interrupted constructions against a complete finite block."""
    hi = lo + 8_191
    actual_c3 = brute(lo, hi)[2]
    for cap in (1, 4, 50):
        state = {}
        try:
            fire_leaves(lo, hi, cap=cap, state=state)
        except ConstructionLimit as exc:
            if str(exc) != 'cylinder_cap':
                return False
        else:
            return False  # each chosen cap must interrupt this block
        leaves = state['leaves']
        payload = partition_payload(leaves, lo, hi)
        counts = payload['counts']
        if not supports_valid(leaves, lo, hi) or payload['stored_cylinders'] > cap:
            return False
        if (
            not counts['known_C3']
            <= actual_c3
            <= counts['known_C3'] + counts['unclassified']
        ):
            return False
        if counts['unclassified'] <= 0:
            return False
    return True


# ----------------------------------------------------------- small-cell leg
def letters(x: int, count: int) -> list[int]:
    """Return the first ``count`` odd-map letters of the orbit of odd x."""
    word = []
    for _ in range(count):
        t = 3 * x + 1
        a = v2(t)
        word.append(a)
        x = t >> a
    return word


def small_cell_leg() -> dict:
    """Check the depth-three identity and certificate on small cells.

    The displacement identity, the word/closed-form agreement, the bound
    P_3 <= S(w) - N and the conditional certificate are algebra in
    (K, r, profile) and need no band membership, so they are checked on
    x = 2^(r+1) v - 1 for every 1 <= v <= 40, 1 <= r <= K - 3, 14 <= K <= 44
    whose third crossing lies before K.  The one step that uses the band,
    x <= b_r  =>  x Delta - N <= N q^r, is checked on every first-order
    candidate of small real cells (Delta > 0) whose bands hold at most 2000
    candidates.
    """
    ident = closed = bounded = certified = band_ok = True
    seen = threshold_fail = band_seen = 0
    for k in range(14, 45):
        ncell = 3**k - 2**k
        for r in range(1, k - 2):
            for v in range(1, 41):
                g, d, h, e, t, f = profile(v, r)
                s = r + 1 + g
                if s + h + t >= k:
                    continue
                x = 2 ** (r + 1) * v - 1
                word = letters(x, k)
                cj, excess_full, p3_word = 0, 0, 0
                d3 = d + e + f
                for j in range(k):
                    dj = cj - j
                    excess_full += 3 ** (k - 1 - j) * 2**j * (2**dj - 1)
                    p3_word += 3 ** (k - 1 - j) * 2**j * (2 ** min(dj, d3) - 1)
                    cj += word[j]
                g_first = 2**s * 3 ** (k - s) - 2**k  # G(j_1)
                g_second = 2 ** (s + h) * 3 ** (k - s - h) - 2**k  # G(j_2)
                g_third = 2 ** (s + h + t) * 3 ** (k - s - h - t) - 2**k  # G(j_3)
                p3_closed = (
                    (2**d - 1) * g_first
                    + 2**d * (2**e - 1) * g_second
                    + 2 ** (d + e) * (2**f - 1) * g_third
                )
                al = alpha3(g, d, h, e, t, f)
                rhs = 2**k * (Fraction(3, 2) ** (k - r) * (al - 1) - (2**d3 - 1 - Q**r))
                closed &= p3_word == p3_closed
                ident &= p3_word - ncell * Q**r == rhs
                bounded &= p3_word <= excess_full
                thresh = Fraction(3, 2) ** (k - r) >= (2**d3 - 1) * 3 ** (1 + g + h + t)
                if al > 1 and thresh:
                    certified &= p3_word > ncell * Q**r
                if al > 1 and not thresh and p3_word <= ncell * Q**r:
                    threshold_fail += 1
                seen += 1
    for k in range(14, 91):
        a = (3**k).bit_length()
        delta, ncell = 2**a - 3**k, 3**k - 2**k
        if delta <= 0:
            continue
        f_cell = Fraction(ncell, delta)
        for r in range(1, k - 2):
            hi = (f_cell * (1 + Q**r)).numerator // (f_cell * (1 + Q**r)).denominator
            lo = (f_cell * (1 + Q ** (r + 1))).numerator // (
                f_cell * (1 + Q ** (r + 1))
            ).denominator
            if (hi - lo) // 2 ** (r + 1) > 2000:
                continue
            first = (
                lo + 1 + ((-(lo + 2)) % 2 ** (r + 1))
            )  # least x > lo with x == -1 mod 2^(r+1)
            for x in range(first, hi + 1, 2 ** (r + 1)):
                band_ok &= x * delta - ncell <= ncell * Q**r
                band_seen += 1
    return {
        'seen': seen,
        'closed': closed,
        'ident': ident,
        'bounded': bounded,
        'certified': certified,
        'threshold_fail': threshold_fail,
        'band_ok': band_ok,
        'band_seen': band_seen,
    }


def truncated(x: Fraction, digits: int) -> str:
    """Return the decimal expansion of x truncated (not rounded) to digits."""
    sign = '-' if x < 0 else ''
    x = abs(x)
    scaled = (x * 10**digits).numerator // (x * 10**digits).denominator
    text = str(scaled).rjust(digits + 1, '0')
    return sign + text[:-digits] + '.' + text[-digits:]


def run_checks(args: Namespace, state: dict) -> int:
    """Run the mathematical checks; state retains the whole-band records."""
    global WRONG_RESIDUE
    started = time.monotonic()
    checker = Checker()
    k_cell = 500 if args.control == 'small-K' else K_CELL
    WRONG_RESIDUE = args.control == 'wrong-residue'
    split = args.control == 'split-automatic'

    # 1. BAND
    print('1. band geometry from the pinned edges')
    v_min = -(-(B_21 + 2) // 2 ** (R + 1))
    v_max = (B_20 + 1) // 2 ** (R + 1)
    n_20 = v_max - v_min + 1
    checker.check(
        "first-order population equals L369's certified count",
        n_20 == N_20_CERTIFIED,
        f'{n_20}',
    )
    checker.check(
        'band endpoints map to the phase interval',
        2 ** (R + 1) * v_min - 1 > B_21
        and 2 ** (R + 1) * v_max - 1 <= B_20
        and 2 ** (R + 1) * (v_min - 1) - 1 <= B_21
        and 2 ** (R + 1) * (v_max + 1) - 1 > B_20,
    )
    print(f'    v_min = {v_min}, v_max = {v_max}, N_20 = {n_20}')
    bounds = band_bounds(v_min, v_max)

    # 2. RESIDUES
    print(
        "2. Lemma 1 and Lemma 1': closed-form residue classes against the definitions"
    )
    grid = (
        list(range(1, 5_001))
        + list(range(v_min, v_min + 5_000))
        + list(range(v_max - 4_999, v_max + 1))
    )
    ok_two = ok_three = True
    for v in grid:
        g, d, h, e, t, f = profile(v)
        ok_two &= in_class(v, class_g(g)) and not in_class(v, class_g(g + 1))
        ok_two &= all(
            in_class(v, class_d_ge(g, k)) for k in range(1, d + 1)
        ) and not in_class(v, class_d_ge(g, d + 1))
        ok_two &= all(
            in_class(v, class_h_ge(g, d, m)) for m in range(1, h + 1)
        ) and not in_class(v, class_h_ge(g, d, h + 1))
        ok_two &= all(
            in_class(v, class_e_ge(g, d, h, n)) for n in range(1, e + 1)
        ) and not in_class(v, class_e_ge(g, d, h, e + 1))
        ok_three &= all(
            in_class(v, class_t_ge(g, d, h, e, p)) for p in range(1, t + 1)
        ) and not in_class(v, class_t_ge(g, d, h, e, t + 1))
        ok_three &= all(
            in_class(v, class_f_ge(g, d, h, e, t, w)) for w in range(1, f + 1)
        ) and not in_class(v, class_f_ge(g, d, h, e, t, f + 1))
    checker.check(
        f'depth-two residue classes match the profile on {len(grid)} phases', ok_two
    )
    checker.check(
        f'third-level residue classes (t, f) match the profile on {len(grid)} phases',
        ok_three,
    )
    exact_ok = True
    for v in grid[:2_000]:
        g, d, h, e, t, f = profile(v)
        for w_ in range(
            1, 4
        ):  # the f-class fixes d, h, e, t exactly, not only from below
            cf = class_f_ge(g, d, h, e, t, w_)
            exact_ok &= all(
                profile(cf[0] + i * cf[1])[:5] == (g, d, h, e, t) for i in range(3)
            )
    checker.check(
        'the f-level class fixes (g, d, h, e, t) exactly on its members', exact_ok
    )

    # 3. TREE
    print('3. the fire-leaf partition, exhaustion identities and the exact totals')
    state['stage'] = 'whole_band_construction'
    tree_hi = v_max - 1 if args.control == 'omit-upper' else v_max
    tree = fire_leaves(
        v_min,
        tree_hi,
        break_on_exact=args.control == 'break-on-exact',
        split_automatic=split,
        cap=args.max_cylinders,
        state=state,
    )
    state['stage'] = 'validating_whole_band_construction'
    leaves = tree['leaves']
    f_leaves = [L for L in leaves if L['kind'] == 'f_tail']
    two_leaves = [L for L in leaves if L['kind'] != 'f_tail']
    checker.check(
        f'retained cylinders stay within the hard cap of {args.max_cylinders}',
        tree['stored_cylinders'] <= args.max_cylinders,
        f'{len(leaves)} firing records, {tree["stored_cylinders"]} cylinders including exact-prefix supports',
    )
    if split:
        print(
            '    [skip] class-comparison mismatch accounting disabled in this control'
        )
    else:
        checker.check(
            'closed-form and lift-by-testing classes agree at every node',
            tree['mismatches'] == 0,
            f'{tree["mismatches"]} mismatches',
        )
    checker.check(
        'exhaustion identities hold per prefix, per exact d class and per delay class',
        tree['exhaustion_ok'],
    )
    checker.check(
        'all retained leaf classes are pairwise disjoint (no phase counted twice)',
        disjoint(leaves),
    )
    checker.check(
        'processed supports are disjoint, with exact counts and contained firing tails',
        supports_valid(leaves, v_min, tree_hi),
    )
    payload = partition_payload(leaves, v_min, tree_hi)
    checker.check(
        'retained firing and nonfiring supports leave zero unclassified occupancy',
        payload['counts']['unclassified'] == 0
        and payload['counts']['known_C3'] == tree['C3']
        and payload['counts']['known_nonfiring'] == tree['residual'],
    )
    if args.control is None:
        checker.check(
            'small caps preserve disjoint partial supports and exact unclassified occupancy',
            cap_check(v_min),
        )
    checker.check(
        'integer f_0 formula agrees with the rational definition on every leaf',
        all(
            f_threshold_by_definition(L['g'], L['d'], L['h'], L['e'], L['t']) == L['f0']
            for L in f_leaves
        ),
    )
    checker.check(
        'early firing tails pass their defining alpha test',
        all(alpha1(L['g'], L['d']) > 1 for L in two_leaves if L['kind'] == 'd_tail')
        and all(
            alpha1(L['g'], L['d']) < 1
            and alpha2(L['g'], L['d'], L['h'], L['e0']) > 1
            and (L['e0'] == 1 or alpha2(L['g'], L['d'], L['h'], L['e0'] - 1) < 1)
            for L in two_leaves
            if L['kind'] == 'e_tail'
        ),
    )
    checker.check(
        "depth-one count C_1 equals L718's recorded witness",
        tree['C1'] == C_1_RECORDED,
        f'{tree["C1"]}',
    )
    checker.check(
        "depth-two count C_2 equals L718's recorded witness",
        tree['C2'] == C_2_RECORDED,
        f'{tree["C2"]}',
    )
    checker.check(
        'depth-three count C_3 equals the recorded witness',
        tree['C3'] == C_3_RECORDED,
        f'{tree["C3"]}',
    )
    checker.check(
        'residual equals the recorded witness and completes the band',
        tree['residual'] == RESIDUAL_RECORDED and tree['C3'] + tree['residual'] == n_20,
        f'residual {tree["residual"]}, C_3 + residual {tree["C3"] + tree["residual"]}',
    )
    checker.check(
        "the new depth-three firings and the residual exhaust L718's complement",
        tree['C3'] - tree['C2'] + tree['residual'] == n_20 - C_2_RECORDED,
        f'{tree["C3"] - tree["C2"]} + {tree["residual"]}',
    )
    nonzero = [L for L in f_leaves if L['n'] > 0]
    checker.check(
        "depth-two leaf count matches L718's 3,685 and depth-three leaf counts match the record",
        len(two_leaves) == DEPTH_TWO_LEAVES_RECORDED
        and (len(f_leaves), len(nonzero), sum(L['n'] == 1 for L in f_leaves))
        == LEAVES_RECORDED,
        f'{len(two_leaves)} / {(len(f_leaves), len(nonzero), sum(L["n"] == 1 for L in f_leaves))}',
    )
    checker.check(
        'occupied depth-two surviving prefixes (g, d, h, e) match the record',
        tree['prefixes'] == PREFIXES_RECORDED,
        f'{tree["prefixes"]}',
    )
    print(
        f'    C_1 = {tree["C1"]}, C_2 = {tree["C2"]}, C_3 = {tree["C3"]}, '
        f'residual = {tree["residual"]}'
    )
    print(
        f'    depth-three leaves: {len(f_leaves)} ({len(nonzero)} nonempty in the band), '
        f'nodes visited: {tree["nodes"]}, max modulus 2^{max(L["M"] for L in leaves).bit_length() - 1}'
    )

    # 4. RECOUNT
    print('4. bounded rectangular recount by closed forms only')
    state['stage'] = 'bounded_recount'
    flat = bounded_recount(v_min, v_max, bounds)
    checker.check(
        'bounded recount agrees with the adaptive construction on every total',
        flat['partition_ok']
        and all(flat[key] == tree[key] for key in ('C1', 'C2', 'C3', 'residual')),
        f'{[flat[key] for key in ("C1", "C2", "C3", "residual")]}',
    )
    checker.check(
        'recount accounts for every band candidate as firing or residual',
        flat['C3'] + flat['residual'] == n_20,
    )

    # 5. BRUTE
    print('5. brute force against the tree on sub-intervals')
    state['stage'] = 'finite_block_checks'
    block = 200_000 if args.quick else 1_000_000
    blocks = [
        (v_min, v_min + block - 1),
        (v_max - block + 1, v_max),
        (v_min + n_20 // 2, v_min + n_20 // 2 + block - 1),
    ]
    if not args.quick:
        blocks += [
            (v_min + n_20 // 5, v_min + n_20 // 5 + block - 1),
            (v_min + 4 * (n_20 // 5), v_min + 4 * (n_20 // 5) + block - 1),
        ]
    for lo, hi in blocks:
        b = brute(lo, hi)
        t = fire_leaves(
            lo,
            hi,
            break_on_exact=args.control == 'break-on-exact',
            split_automatic=split,
            cap=args.max_cylinders,
        )
        checker.check(
            f'brute force equals tree on [{lo}, {hi}] at depths one, two and three',
            b == (t['C1'], t['C2'], t['C3']),
            f'brute {b} tree {(t["C1"], t["C2"], t["C3"])}',
        )

    # 6. WALKS
    print('6. direct odd-map walks at the endpoints of occupied depth-three leaves')
    state['stage'] = 'endpoint_walks'
    walked = nonzero if not args.quick else nonzero[::10]
    witness_ok = True
    witnesses = set()
    for leaf in walked:
        first = v_min + (leaf['c'] - v_min) % leaf['M']
        last = v_max - (v_max - leaf['c']) % leaf['M']
        witness_ok &= (last - first) // leaf['M'] + 1 == leaf['n']
        for v in (first, last):
            witnesses.add(v)
            p = word_profile(v, bounds['horizon'])
            witness_ok &= p == profile(v)
            if p is None:
                continue
            g, d, h, e, t, f = p
            witness_ok &= (g, d, h, e, t) == (
                leaf['g'],
                leaf['d'],
                leaf['h'],
                leaf['e'],
                leaf['t'],
            )
            witness_ok &= f >= leaf['f0'] and alpha3(g, d, h, e, t, f) > 1
            witness_ok &= alpha2(g, d, h, e) <= 1
    checker.check(
        f'first and last members of {len(walked)} occupied leaves match direct odd-map walks ({len(witnesses)} phases)',
        witness_ok,
    )

    # 7. THRESHOLD
    print("7. Lemma 5': the threshold H_3 holds on every candidate of the band")
    g_max, d_bound, e_bound, t_bound, f_bound = (
        bounds[key] for key in ('g_max', 'd_bound', 'e_bound', 't_bound', 'f_bound')
    )
    checker.check(
        'exact band-wide bit bounds (g_max, d/h, e, t, f)',
        (g_max, d_bound, e_bound, t_bound, f_bound) == (39, 108, 172, 171, 272)
        and bounds['t1'] == 413186619708532335653827840410147
        and bounds['t1'] < 2**109
        and bounds['t3'] < 2**280
        and 3**t_bound < 2**f_bound,
        f'g_max={g_max} d_bound={d_bound} e_bound={e_bound} t_bound={t_bound} f_bound={f_bound}',
    )
    half = (k_cell - R) // 2
    checker.check(
        'D_3 + 2 E_3 <= (K - 20)/2 on every candidate, including all unbounded tails',
        bounds['worst'] <= half,
        f'worst {bounds["worst"]} vs {half}',
    )
    checker.check(
        'all three crossings occur strictly before K',
        bounds['horizon'] == 339 and bounds['horizon'] < k_cell,
    )
    checker.check('(3/2)^2 > 2, so (3/2)^(K-20) > 2^((K-20)/2)', 9 > 8)
    checker.check(
        'retained depth-two-complement prefixes have t and f_0 inside the proved box',
        max(L['t'] for L in f_leaves) <= t_bound
        and max(L['f0'] for L in f_leaves) <= f_bound,
        f'max t {max(L["t"] for L in f_leaves)}, max f_0 {max(L["f0"] for L in f_leaves)}',
    )
    parity = all(
        (
            alpha3(L['g'], L['d'], L['h'], L['e'], L['t'], L['f0'])
            * 3 ** (1 + L['g'] + L['h'] + L['t'])
        ).numerator
        % 2
        == 0
        for L in f_leaves
    )
    checker.check('alpha_3 = 1 is impossible (even numerator, odd denominator)', parity)
    checker.check(
        'alpha_3 > 1 at f_0 and alpha_2 <= 1 on every depth-three leaf',
        all(
            alpha3(L['g'], L['d'], L['h'], L['e'], L['t'], L['f0']) > 1
            and alpha2(L['g'], L['d'], L['h'], L['e']) <= 1
            for L in f_leaves
        ),
    )
    checker.check(
        'f_0 is the least firing f on every depth-three leaf',
        all(
            alpha3(L['g'], L['d'], L['h'], L['e'], L['t'], L['f0'] - 1) <= 1
            for L in f_leaves
            if L['f0'] > 1
        ),
    )
    print(
        f'    g_max = {g_max}, d,h <= {d_bound}, e <= {e_bound}, t <= {t_bound}, f < {f_bound}, '
        f'worst D_3 + 2E_3 <= {bounds["worst"]}, horizon {bounds["horizon"]}'
    )

    # 8. IDENTITY
    print(
        '8. depth-three identity and certificate on small cells (own word-based code)'
    )
    cell = small_cell_leg()
    checker.check(
        f'word-based P_3 equals the closed form on {cell["seen"]} instances',
        cell['closed'],
    )
    checker.check(
        'displacement identity P_3 - N q^r = 2^K((3/2)^(K-r)(alpha_3 - 1) - (beta_3 - q^r))',
        cell['ident'],
    )
    checker.check('P_3 never exceeds the full excess S(w) - N', cell['bounded'])
    checker.check(
        'alpha_3 > 1 with H_3 implies P_3 > N q^r on every instance', cell['certified']
    )
    checker.check(
        'small cells exhibit alpha_3 > 1 with a failing threshold and no kill',
        cell['threshold_fail'] > 0,
        f'{cell["threshold_fail"]}',
    )
    checker.check(
        f'band membership gives x Delta - N <= N q^r on {cell["band_seen"]} real-cell candidates',
        cell['band_ok'] and cell['band_seen'] > 0,
    )
    print(
        f'    algebra instances: {cell["seen"]}; alpha-only reading fails on {cell["threshold_fail"]} of them'
    )
    checker.check(
        'small-cell coverage and threshold-failure witnesses match the fixed ranges',
        cell['seen'] == 27_355
        and cell['threshold_fail'] == 211
        and cell['band_seen'] == 37,
    )

    # 9. ENDPOINTS
    print(
        '9. endpoint corrections of the retained family (Haar comparison is information only)'
    )
    mass = sum(Fraction(1, L['M']) for L in f_leaves)
    new_fire = tree['C3'] - tree['C2']
    checker.check(
        'exact depth-three firing count differs from the periodic prediction by less than the leaf count',
        abs(new_fire - n_20 * mass) < len(f_leaves),
        f'{truncated(new_fire - n_20 * mass, 3)} vs {len(f_leaves)}',
    )
    checker.check(
        'every per-cylinder endpoint correction is below one in absolute value',
        all(abs(L['n'] - Fraction(n_20, L['M'])) < 1 for L in leaves),
    )
    s3_lo, s3_hi = (Fraction(x) for x in SIGMA_3_DISPLAY)
    print(
        f'    residual / N_20 = {truncated(Fraction(tree["residual"], n_20), 15)}...; '
        f"L620's displayed sigma_3 bracket [{SIGMA_3_DISPLAY[0]}, {SIGMA_3_DISPLAY[1]}] (provisional, Haar)"
    )
    print(
        f'    {tree["residual"] - n_20 * s3_hi} <= residual - N_20 sigma_3 '
        f'<= {tree["residual"] - n_20 * s3_lo}; '
        'exact conditional comparison, unused by the count'
    )
    print(
        f'    Haar mass of retained depth-three alpha-test cylinders = {truncated(mass, 15)}...; '
        f'sum |n_L - N_20/M_L| = {truncated(sum(abs(L["n"] - Fraction(n_20, L["M"])) for L in f_leaves), 3)}...'
    )

    if args.write_witness is None:
        state['stage'] = 'retained_witness_check'
        try:
            stored = json.loads(gzip.decompress(args.witness.read_bytes()))
            witness_ok = stored == payload
        except (OSError, ValueError, EOFError) as exc:
            witness_ok = False
            print(f'    witness read failed: {exc}')
        checker.check(
            'retained witness equals the freshly rebuilt exact partition', witness_ok
        )
    print(f'finite_band_depth3 checks completed in {time.monotonic() - started:.2f}s')
    result = checker.finish()
    if result == 0 and args.write_witness is not None:
        write_payload(args.write_witness, payload)
        print(f'Exact partition witness written to {args.write_witness}')
    state['stage'] = 'finished'
    return result


def main() -> None:
    """Enforce object/time limits and preserve an explicit state on interruption."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--control',
        choices=[
            'break-on-exact',
            'wrong-residue',
            'omit-upper',
            'small-K',
            'split-automatic',
        ],
        help='plant a defect; the run must then exit 1',
    )
    parser.add_argument('--max-cylinders', type=int, default=CYLINDER_CAP)
    parser.add_argument('--max-seconds', type=float, default=300)
    parser.add_argument('--witness', type=Path, default=WITNESS)
    parser.add_argument(
        '--write-witness', type=Path, help='write a witness after all other checks pass'
    )
    parser.add_argument(
        '--partial-output',
        type=Path,
        default=Path(__file__).with_name('output') / 'partial.json.gz',
    )
    args = parser.parse_args()
    if not 1 <= args.max_cylinders <= CYLINDER_CAP:
        parser.error(f'--max-cylinders must be between 1 and {CYLINDER_CAP}')
    if not 0 < args.max_seconds < float('inf'):
        parser.error('--max-seconds must be positive and finite')
    launch_limit = os.environ.get('STEP_LIMIT_SECONDS')
    seconds = args.max_seconds
    if launch_limit is not None and float(launch_limit) > 0:
        seconds = min(seconds, float(launch_limit) * 0.9)
    lo = -(-(B_21 + 2) // 2 ** (R + 1))
    hi = (B_20 + 1) // 2 ** (R + 1)
    state = {'leaves': [], 'phase_interval': [lo, hi], 'stage': 'initial_checks'}

    def interrupt(signum: int, frame: FrameType | None) -> None:
        del frame
        raise ConstructionLimit(
            'wall_time' if signum == signal.SIGALRM else 'termination'
        )

    old_alarm = signal.signal(signal.SIGALRM, interrupt)
    old_term = signal.signal(signal.SIGTERM, interrupt)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        result = run_checks(args, state)
    except ConstructionLimit as exc:
        signal.setitimer(signal.ITIMER_REAL, 0)
        payload = partition_payload(state['leaves'], *state['phase_interval'])
        payload.update(
            status='PARTIAL',
            reason=str(exc),
            validation='incomplete',
            stage=state['stage'],
            control=args.control,
        )
        write_payload(args.partial_output, payload)
        print(f'PARTIAL: {exc}; {json.dumps(payload["counts"], sort_keys=True)}')
        print(
            f'Exact retained supports and unclassified-set definition: {args.partial_output}'
        )
        result = 2
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_alarm)
        signal.signal(signal.SIGTERM, old_term)
    sys.exit(result)


if __name__ == '__main__':
    main()

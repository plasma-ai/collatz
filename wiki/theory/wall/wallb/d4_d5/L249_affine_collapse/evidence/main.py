#!/usr/bin/env python3
"""Evidence for L249 (shapes s4 + s4b: the general affine collapse).

Map: Syracuse aggregation Syr_{q,c}(n) = (q n + c)/2^a with
a = v_2(q n + c), over the shortcut map T_{q,c}(n) = n/2 (n even),
(q n + c)/2 (n odd); committed instance (q, c) = (3, +1), twin
(3, -1); family axis q in {3, 5, 9}. Exact integer arithmetic in
every verdict path; no floats.

What this checks:

1. THE COLLAPSE (per (q, c), all six): along Syracuse orbits of
   members up to ~2^180, the exact identity
   n_i 2^(A_i) = q^i n_0 + C_i with
   C_i = c sum_(j<i) q^(i-1-j) 2^(A_j), and the label transport
   n_i mod m = (q^i (n_0 mod m) + C_i) inv_m(2^(A_i)) for every odd
   modulus m in {3, 5, 7, 9, 15} -- the family- and modulus-uniform
   collapse.
2. Memoryless corollary: at q in {3, 9}, both c, exhaustively for
   odd n < 2^16 (2^13 quick): Syr_c(n) == c (-1)^a mod 3, never 0;
   at q = 5 the label recurses, n' == (c - n)(-1)^a mod 3, with c
   recovered from consecutive labels as c == n + (-1)^a n' mod 3.
3. Pointwise reconstruction: for odd n_0 < 2^14 (2^12 quick),
   m in {3, 5}, all six (q, c), depth 6: the direct joint sequence
   ((n_i mod m), (a_i mod 2)) equals its reconstruction from
   (n_0 mod m, exact word, c) -- hence E_c(Phi) = E(Psi_c) for
   every predicate.
4. Predicate-level set equality: three hash-seeded predicates on
   joint sequences; the direct and reconstructed truth sets are
   equal exactly, both c.
5. CLIMB anchor labels mod 3: the affine form
   x_i = 3^i 2^(t-i)(2w+1) - 1 exact against the orbit, labels
   CONSTANT == 2 == -1 mod 3 for 1 <= i <= K; the twin anchor
   y_0 = 2^t(2w+1) + 1 under (3, -1) with labels constant +1 (the
   negation); and the conjugation pairing (the twin orbit is the
   termwise negation of the (3, +1)-orbit of -y_0). t up to 186.
6. CLIMB anchor labels mod 5: x_(i+1) == 4 x_i + 3 mod 5, hence
   2-periodic -- at most two values, maximally non-equidistributed
   (the s4b eating leg); twin labels negated.
7. All four killer families (CLIMB / DESC / JUMP_X1 / JUMP_X,
   K = 8): label sequences mod m in {3, 5} along T-windows of
   t + 2K steps equal the prefix window transport
   (q^(o_i) x_0 + c_(w_i)) inv(2^i), with >= 3 odd iterates
   HARD-ASSERTED per member -- coverage enforced, never assumed.
8. General-q anchors (q in {5, 9}): the committed all-ones class
   x == -(q-2)^(-1) mod 2^s at members ~2^188 carries word-affine
   labels, with the q = 9 memoryless-constant leg (labels
   == -c mod 3 past step 0) explicit.
9. CRT NON-EATING: each killer layer's w-parametrization is an AP
   with 2-power modulus, coprime to m -- over w-windows of length
   64 m the members meet every class mod m in EXACTLY 64 shares;
   m in {3, 5}, t in {14, 186}, all four families.
10. SIGMA-LEG census equality (per q): the joint
    (n_0 mod 3, exact word to depth 5) censuses over odd
    n_0 in [1, 3 * 2^N) (N = 14 full, 12 quick) are IDENTICAL as
    dicts for c = +1 vs c = -1.
11. Census cell structure: every regular cell (word fits the
    window, A + 1 <= N) counts EXACTLY 2^(N-A-1) -- c-free and
    q-free -- and ONE sha256 serializes all six (q, c) censuses;
    the cell mechanism (Syracuse word to depth M = the T-parity
    word 1 0^(a_0 - 1) ... 1 0^(a_(M-1) - 1) 1 of length A + 1,
    one odd class mod 2^(A+1)) is verified on samples for all six.
12. Twin conjugation: Syr_{3,-1} orbits of odd x < 2^13 (2^11
    quick) equal the termwise negation of Syr_{3,+1} orbits of -x,
    with equal valuation words -- the twin acts on every residue
    alphabet as the fixed relabeling r -> -r mod m.
13. Window constant negation: C_k^(q,-1) = -C_k^(q,+1) on the same
    word, q in {3, 5, 9} (C is linear in c; verified on orbit
    words of large members).
14. Census artifact emitted to output/joint_census.md (byte-stable
    sha256 rows; full runs only, so a --quick run never truncates
    the committed table; courtesy snapshot, zero evidentiary
    weight).

The row emits no certificates; the external canonical-checker
cross-check gate of the first audits is superseded here by
self-contained legs (checks 1-13 recompute everything they consume).

Vendored re-derivation note: the parity-word/window calculus
(t_step, t_word_of, window_affine) and the Syracuse aggregation are
re-derived from their definitions, self-contained; they follow the
shared word calculus of the wall evidence corpus and are verified
in-file (checks 1, 7, 11) before anything consumes them.

Runtime: --quick ~0.4 s; full (default) ~1 s.
"""

from __future__ import annotations

import hashlib
import os
import sys
from typing import Any

from tools import Checker, evidence_parser

MODULI = (3, 5, 7, 9, 15)


# ----------------------------------------------------------------------
# Vendored word/window calculus (re-derived; verified in-file).
# ----------------------------------------------------------------------


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n: Any, q: Any, c: Any) -> Any:
    """One Syracuse step on odd n (either sign): value, valuation."""
    t = q * n + c
    a = nu2(t)
    return t // 2**a, a


def syr_orbit(n: Any, k: Any, q: Any, c: Any) -> Any:
    """(values n_0..n_k, valuations a_0..a_(k-1))."""
    vals, word = [n], []
    for _ in range(k):
        n, a = syr(n, q, c)
        vals.append(n)
        word.append(a)
    return vals, tuple(word)


def affine_consts(word: Any, q: Any, c: Any) -> Any:
    """(A_i, C_i) for i = 0..k from the valuation word (exact)."""
    a_list, c_list = [0], [0]
    for a in word:
        c_list.append(q * c_list[-1] + c * 2 ** a_list[-1])
        a_list.append(a_list[-1] + a)
    return a_list, c_list


def label(n0: Any, i: Any, a_i: Any, c_i: Any, q: Any, m: Any) -> Any:
    """Transported label (q^i n_0 + C_i) inv_m(2^(A_i)) mod m."""
    inv = pow(pow(2, a_i, m), -1, m)
    return (pow(q, i, m) * (n0 % m) + c_i) * inv % m


def t_step(x: Any, q: Any, c: Any) -> Any:
    """Compute t step."""
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


def t_word_of(x: Any, k: Any, q: Any, c: Any) -> Any:
    """Compute t word of."""
    w = []
    for _ in range(k):
        w.append(x % 2)
        x = t_step(x, q, c)
    return tuple(w)


def t_orbit(x: Any, k: Any, q: Any, c: Any) -> Any:
    """Compute t orbit."""
    xs = [x]
    for _ in range(k):
        x = t_step(x, q, c)
        xs.append(x)
    return xs


def window_affine(w: Any, q: Any, c: Any) -> Any:
    """(o, c_w) with x_k 2^k = q^o x_0 + c_w on the word's class."""
    o, cw = 0, 0
    for i, letter in enumerate(w):
        if letter == 1:
            cw = q * cw + c * 2**i
            o += 1
    return o, cw


# ----------------------------------------------------------------------
# Killer-family parametrizations (the exclusion ledger's layers).
# ----------------------------------------------------------------------


def climb(t: Any, w: Any) -> Any:
    """Compute climb."""
    return 2**t * (2 * w + 1) - 1


def desc(t: Any, w: Any) -> Any:
    """Compute desc."""
    return 2**t * (2 * w + 1)


def jump_x1(t: Any, w: Any, K: Any) -> Any:
    """Compute jump x1."""
    return 2**K * climb(t, w)


def jump_x_z(t: Any, v: Any) -> Any:
    """Compute jump x z."""
    r_t = 1 if t % 2 == 1 else 5
    z = (2 ** (t + 1) * (6 * v + r_t) - 1) // 3
    if not (3 * z + 1 == 2 ** (t + 1) * (6 * v + r_t)):
        raise AssertionError('check failed: 3 * z + 1 == 2 ** (t + 1) * (6 * v + r_t)')
    return z


def jump_x(t: Any, v: Any, K: Any) -> Any:
    """Compute jump x."""
    return 2 ** (K - 1) * jump_x_z(t, v)


# ----------------------------------------------------------------------
# Checks.
# ----------------------------------------------------------------------


def collapse_ok(q: Any, c: Any, seeds: Any, depth: Any) -> Any:
    """Exact affine identity + label transport, all odd moduli."""
    for n0 in seeds:
        vals, word = syr_orbit(n0, depth, q, c)
        a_list, c_list = affine_consts(word, q, c)
        for i in range(depth + 1):
            if vals[i] * 2 ** a_list[i] != q**i * n0 + c_list[i]:
                return False
            for m in MODULI:
                if vals[i] % m != label(n0, i, a_list[i], c_list[i] % m, q, m):
                    return False
    return True


def memoryless_ok(bound: Any) -> Any:
    """Q == 0 mod 3: label = c(-1)^a, never 0; q = 5: recurrence."""
    for q in (3, 9):
        for c in (1, -1):
            for n in range(1, bound, 2):
                n1, a = syr(n, q, c)
                if n1 % 3 != (c * (-1) ** a) % 3 or n1 % 3 == 0:
                    return False
    for c in (1, -1):
        for n in range(1, bound, 2):
            n1, a = syr(n, 5, c)
            if n1 % 3 != ((c - n) * (-1) ** a) % 3:
                return False
            if (n + (-1) ** a * n1) % 3 != c % 3:
                return False
    return True


def joint_direct(n0: Any, depth: Any, q: Any, c: Any, m: Any) -> Any:
    """Compute joint direct."""
    vals, word = syr_orbit(n0, depth, q, c)
    return tuple(v % m for v in vals), tuple(a % 2 for a in word)


def joint_reconstructed(n0: Any, depth: Any, q: Any, c: Any, m: Any) -> Any:
    """From (n_0 mod m, exact word, c) only."""
    _, word = syr_orbit(n0, depth, q, c)
    a_list, c_list = affine_consts(word, q, c)
    labels = tuple(
        label(n0 % m, i, a_list[i], c_list[i] % m, q, m) for i in range(depth + 1)
    )
    return labels, tuple(a % 2 for a in word)


def pointwise_ok(bound: Any, depth: Any) -> Any:
    """Compute pointwise ok."""
    for q in (3, 5, 9):
        for c in (1, -1):
            for m in (3, 5):
                for n0 in range(1, bound, 2):
                    if joint_direct(n0, depth, q, c, m) != (
                        joint_reconstructed(n0, depth, q, c, m)
                    ):
                        return False
    return True


def predicate_ok(bound: Any, depth: Any) -> Any:
    """Seeded predicates: direct and reconstructed truth sets equal."""

    def phi(seed: Any, seq: Any) -> Any:
        digest = hashlib.sha256((seed + repr(seq)).encode()).hexdigest()
        return int(digest, 16) % 2 == 0

    for seed in ('s4-alpha', 's4-beta', 's4-gamma'):
        for c in (1, -1):
            direct = {
                n0
                for n0 in range(1, bound, 2)
                if phi(seed, joint_direct(n0, depth, 3, c, 3))
            }
            recon = {
                n0
                for n0 in range(1, bound, 2)
                if phi(seed, joint_reconstructed(n0, depth, 3, c, 3))
            }
            if direct != recon:
                return False
    return True


def climb_anchor_mod3_ok(depths: Any, offsets: Any, K: Any) -> Any:
    """Compute climb anchor mod3 ok."""
    for t in depths:
        for w in offsets:
            x0 = climb(t, w)
            vals, word = syr_orbit(x0, K, 3, 1)
            for i in range(1, K + 1):
                if vals[i] != 3**i * 2 ** (t - i) * (2 * w + 1) - 1:
                    return False
                if word[i - 1] != 1 or vals[i] % 3 != 2:
                    return False
            y0 = climb(t, w) + 2  # 2^t(2w+1) + 1
            tvals, tword = syr_orbit(y0, K, 3, -1)
            for i in range(1, K + 1):
                if tvals[i] != 3**i * 2 ** (t - i) * (2 * w + 1) + 1:
                    return False
                if tword[i - 1] != 1 or tvals[i] % 3 != 1:
                    return False
            pos, pword = syr_orbit(-y0, K, 3, 1)
            if [-v for v in pos] != tvals or pword != tword:
                return False
    return True


def climb_mod5_ok(depths: Any, offsets: Any, K: Any) -> Any:
    """Compute climb mod5 ok."""
    for t in depths:
        for w in offsets:
            vals, _ = syr_orbit(climb(t, w), K, 3, 1)
            for i in range(K):
                if vals[i + 1] % 5 != (4 * vals[i] + 3) % 5:
                    return False
            for i in range(K - 1):
                if vals[i + 2] % 5 != vals[i] % 5:
                    return False
            if len({v % 5 for v in vals[1:]}) > 2:
                return False
            tvals, _ = syr_orbit(climb(t, w) + 2, K, 3, -1)
            for i in range(K):
                if tvals[i + 1] % 5 != (4 * tvals[i] - 3) % 5:
                    return False
            if len({v % 5 for v in tvals[1:]}) > 2:
                return False
    return True


def family_response_ok(K: Any, depths: Any, offsets: Any) -> Any:
    """Labels along T-windows equal the prefix window transport; >= 3 odd iterates hard-asserted per member (no silent skips)."""
    for t in depths:
        for w in offsets:
            members = (
                climb(t, w),
                desc(t, w),
                jump_x1(t, w, K),
                jump_x(t, w, K),
            )
            steps = t + 2 * K
            for x0 in members:
                word = t_word_of(x0, steps, 3, 1)
                if sum(word) < 3:
                    return False
                xs = t_orbit(x0, steps, 3, 1)
                for m in (3, 5):
                    for i in range(steps + 1):
                        o_i, cw_i = window_affine(word[:i], 3, 1)
                        inv = pow(pow(2, i, m), -1, m)
                        if xs[i] % m != (pow(3, o_i, m) * x0 + cw_i) * inv % m:
                            return False
    return True


def general_q_anchors_ok(K: Any, s: Any) -> Any:
    """Compute general q anchors ok."""
    for q in (5, 9):
        for c in (1, -1):
            base = (-c * pow(q - 2, -1, 2**s)) % 2**s
            for big in (0, 2**176 + 2**40):
                x0 = base + 2**s * (big + 1)
                word = t_word_of(x0, K, q, c)
                if word != tuple([1] * K):
                    return False
                xs = t_orbit(x0, K, q, c)
                for m in (3, 5):
                    for i in range(K + 1):
                        o_i, cw_i = window_affine(word[:i], q, c)
                        inv = pow(pow(2, i, m), -1, m)
                        if xs[i] % m != (pow(q, o_i, m) * x0 + cw_i) * inv % m:
                            return False
                if q == 9:
                    if any(x % 3 != (-c) % 3 for x in xs[1:]):
                        return False
    return True


def crt_shares_ok(K: Any, depths: Any) -> Any:
    """Every layer meets every class mod m in exact 1/m shares."""
    for m in (3, 5):
        for t in depths:
            for member in (
                lambda w, t=t: climb(t, w),
                lambda w, t=t: desc(t, w),
                lambda w, t=t: jump_x1(t, w, K),
                lambda w, t=t: jump_x(t, w, K),
            ):
                counts = {}
                for w in range(64 * m):
                    r = member(w) % m
                    counts[r] = counts.get(r, 0) + 1
                if counts != dict.fromkeys(range(m), 64):
                    return False
    return True


def census(q: Any, c: Any, N: Any, M: Any) -> Any:
    """Joint (n_0 mod 3, Syracuse word to depth M) census over odd n_0 in [1, 3 * 2^N); words with A + 1 > N in an overflow bucket."""
    cells = {}
    for n0 in range(1, 3 * 2**N, 2):
        _, word = syr_orbit(n0, M, q, c)
        a_total = sum(word)
        key = (n0 % 3, word) if a_total + 1 <= N else (n0 % 3, 'overflow')
        cells[key] = cells.get(key, 0) + 1
    return cells


def census_sha(cells: Any) -> Any:
    """Compute census sha."""
    rows = sorted((str(lab), str(word), count) for (lab, word), count in cells.items())
    return hashlib.sha256(repr(rows).encode()).hexdigest()


def cell_formula_ok(cells: Any, N: Any) -> Any:
    """Compute cell formula ok."""
    for (_lab, word), count in cells.items():
        if word == 'overflow':
            continue
        if count != 2 ** (N - sum(word) - 1):
            return False
    return True


def syracuse_t_word_ok(samples: Any, M: Any) -> Any:
    """Syracuse word to depth M = T-parity word of length A + 1 (1 0^(a_0-1) 1 0^(a_1-1) ...

    1), all six (q, c).
    """
    for q in (3, 5, 9):
        for c in (1, -1):
            for n in samples:
                _, word = syr_orbit(n, M, q, c)
                a_total = sum(word)
                expected = []
                for a in word:
                    expected += [1] + [0] * (a - 1)
                expected.append(1)
                if t_word_of(n, a_total + 1, q, c) != tuple(expected):
                    return False
    return True


def twin_conjugation_ok(bound: Any, depth: Any) -> Any:
    """Compute twin conjugation ok."""
    for x in range(1, bound, 2):
        tvals, tword = syr_orbit(x, depth, 3, -1)
        pvals, pword = syr_orbit(-x, depth, 3, 1)
        if [-v for v in pvals] != tvals or pword != tword:
            return False
    return True


def window_negation_ok(seeds: Any, depth: Any) -> Any:
    """Compute window negation ok."""
    for q in (3, 5, 9):
        for n0 in seeds:
            _, word = syr_orbit(n0, depth, q, 1)
            _, c_plus = affine_consts(word, q, 1)
            _, c_minus = affine_consts(word, q, -1)
            if any(a != -b for a, b in zip(c_plus, c_minus)):
                return False
    return True


def emit_census(rows: Any, path: Any) -> Any:
    """Compute emit census."""
    lines = [
        '# Joint (n_0 mod 3, word) census -- L249 sigma leg',
        '',
        'Courtesy snapshot written by main.py (zero evidentiary',
        'weight; the checks are the evidence).',
        '',
        '| q | c | cells | odd members | sha256 |',
        '|---|---|-------|-------------|--------|',
    ]
    for q, c, n_cells, total, sha in rows:
        lines.append(f'| {q} | {c:+d} | {n_cells} | {total} | {sha} |')
    with open(path, 'w') as handle:
        handle.write('\n'.join(lines) + '\n')
    return True


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L249 (general affine collapse): the exact window '
        'identity and label transport at all odd moduli for all six '
        '(q, c), the memoryless corollary, pointwise joint '
        'reconstruction and predicate set equality, anchor and '
        'four-family label responses with hard-asserted coverage, '
        'CRT non-eating shares, the six-way census identity with '
        'exact cell counts, the twin relabeling, and the window '
        'constant negation.'
    ).parse_args()
    checker = Checker()

    small = [3, 5, 27, 2**12 + 1]
    big = [2**180 + 11, 2**60 + 7]
    seeds = small + big if not arguments.quick else [27, *big]
    for q in (3, 5, 9):
        for c in (1, -1):
            checker.check(
                f'collapse: exact identity + label transport, '
                f'm in {{3,5,7,9,15}}, members ~2^180 (q={q}, c={c:+d})',
                collapse_ok(q, c, seeds, 10),
            )

    checker.check(
        'memoryless corollary q in {3,9} (label = c(-1)^a, never 0) '
        '+ q = 5 recurrence with c-recovery, exhaustive',
        memoryless_ok(2**13 if arguments.quick else 2**16),
    )

    pw_bound = 2**12 if arguments.quick else 2**14
    checker.check(
        'pointwise joint reconstruction from (n_0 mod m, word, c), '
        'm in {3, 5}, all six (q, c)',
        pointwise_ok(pw_bound, 6),
    )
    checker.check(
        'predicate-level truth-set equality (3 seeded predicates, both c)',
        predicate_ok(2**11, 6),
    )

    depths = (12, 60) if arguments.quick else (12, 60, 186)
    offsets = (0, 1, 2**40 + 3)
    checker.check(
        'CLIMB anchor mod 3: affine form exact, labels constant -c, '
        'twin negated, conjugation pairing',
        climb_anchor_mod3_ok(depths, offsets, 8),
    )
    checker.check(
        'CLIMB anchor mod 5: x -> 4x + 3, 2-periodic (at most two '
        'values), twin negated',
        climb_mod5_ok(depths, offsets, 8),
    )
    checker.check(
        'four-family label response = window transport (K = 8, '
        'm in {3, 5}), >= 3 odd iterates hard-asserted',
        family_response_ok(8, (12,) if arguments.quick else (12, 186), (0, 2**40 + 3)),
    )
    checker.check(
        'general-q anchors (q in {5, 9}, members ~2^188): word-affine '
        'labels + q = 9 memoryless-constant leg',
        general_q_anchors_ok(8, 12),
    )
    checker.check(
        'CRT non-eating: exact 1/m layer shares, all four families, '
        'm in {3, 5}, t in {14, 186}',
        crt_shares_ok(8, (14, 186)),
    )

    N = 12 if arguments.quick else 14
    censuses = {}
    for q in (3, 5, 9):
        for c in (1, -1):
            censuses[(q, c)] = census(q, c, N, 5)
        checker.check(
            f'sigma leg: census identical c = +1 vs c = -1 (q={q}, N={N}, depth 5)',
            censuses[(q, 1)] == censuses[(q, -1)],
        )
    shas = {key: census_sha(cells) for key, cells in censuses.items()}
    checker.check(
        'census cells exactly 2^(N-A-1) (c-free, q-free); ONE sha256 '
        'across all six (q, c); word<->class mechanism on samples',
        all(cell_formula_ok(c, N) for c in censuses.values())
        and len(set(shas.values())) == 1
        and syracuse_t_word_ok([1, 7, 27, 255, 2**40 + 7, 2**60 + 11], 5),
    )

    checker.check(
        'twin conjugation: Syr_{3,-1} orbit = -Syr_{3,+1}(-x) '
        'termwise, equal valuation words',
        twin_conjugation_ok(2**11 if arguments.quick else 2**13, 6),
    )
    checker.check(
        'window constant negation C_k^(q,-1) = -C_k^(q,+1), q in {3, 5, 9}',
        window_negation_ok([*big, 27, 2**12 + 1], 12),
    )

    # snapshot in full mode only: a --quick run censuses N = 12 and
    # would truncate the committed full-depth table
    if not arguments.quick:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')
        os.makedirs(out_dir, exist_ok=True)
        rows = [
            (q, c, len(cells), sum(cells.values()), shas[(q, c)])
            for (q, c), cells in sorted(censuses.items())
        ]
        checker.check(
            'census artifact emitted to output/ (byte-stable rows)',
            emit_census(rows, os.path.join(out_dir, 'joint_census.md')),
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Evidence for the all-low endpoint transport entry (tier 0 throughout).

Four legs, each bounded on the command line, exact integers only, stdlib only.
Every leg carries at least one firing mutation. The tape side is built by
HONEST dynamics: the realizing residue R_N of a parity word grows bit by bit,
the residue lift R_{N+1} in {R_N, R_N + 2^N} selected by re-running T from the
candidate and demanding the word's parity at every step — no closed formula is
assumed anywhere on the primary path; the closed formulas are what get CHECKED.

Leg 1 (THEOREM 1, all-low endpoint): exhaustively over all binary words of
  length <= --word-len: 0 <= a_N < A_N at every prefix; after the first one,
  a_N equals the canonical form [C_N Q_N^{-1}]_{A_N}; R_N equals the closed
  residue [-C_N A_N^{-1}]_{Q_N}; 3 does not divide C_N (L582(i)'s fact,
  checked, not cited as proof); tightness a_N = A_N - 1 at every prefix of the
  all-ones word.  MUTATION: the sign-flipped residue [+C_N A_N^{-1}]_{Q_N}
  must fail the defining divisibility somewhere.

Leg 2 (LEMMA 2 + THEOREM 3, the anchor<->tape dictionary and a_N <= P_N):
  over all anchor words (d_0..d_K, g_0..g_{K-1}) with K <= --max-stages,
  1 <= d <= --max-d, 1 <= g <= --max-g, at every stage N >= 1: the page
  recursion's rbar_N satisfies 2^{d_0} rbar_N - 1 = R_{n_N + d_N} (tape
  residue), x_{n_N + d_N} + 1 = 3^{d_N} a_N (the displayed endpoint
  identity; the refuted mantissa clause has no leg here), and
  a_N <= P_N.  MUTATION: the dictionary with tape time shifted by one must
  fail somewhere.

Leg 3 (THEOREM 4, the boundary law): every stage-case with a_N = P_N has
  2*3^{d_{N-1}-1} | g_{N-1} (hence g_{N-1} even, hence 3 | C_N: outside the
  transfer page's own scope fence "g_{N-1} odd") — and the census must be
  nonempty or the law is untested.  CONVERSE census: the divisibility does
  NOT imply the boundary; witnesses are counted and the smallest printed
  (necessary, never sufficient).  MUTATION: the law with "odd" in place of
  "even" must fail on every boundary case.

Leg 4 (THEOREM D, the digit formula): exhaustively over all binary words of
  length <= --word-len: bit_N(nu(w)) = (R_{N+1} - R_N)/2^N = (a_N + w_N) mod 2,
  and the accumulated bits reassemble R_N; on zero letters the formula reduces
  to the fixed-modulus long-division digit (the parity of [C_N 2^{-(N+1)}
  ... ]: checked as bit_N = parity of the division state [C_N Q_{N+1}^{-1}]_
  {A_N} shifted — concretely bit_N = a_N mod 2 when w_N = 0).  MUTATION: the
  rule without the +w_N correction must fail somewhere.

Exit 0 iff every check passes and every mutation fires.
"""

from __future__ import annotations

import argparse
import json
import sys
from itertools import product
from pathlib import Path


def t_step(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_parity_ok(seed: int, word: list[int]) -> bool:
    """Return whether ``seed`` realizes the parity prefix ``word``."""
    x = seed
    for wbit in word:
        if x % 2 != wbit:
            return False
        x = t_step(x)
    return True


def t_iter(seed: int, n: int) -> int:
    """Return ``T^n(seed)``."""
    x = seed
    for _ in range(n):
        x = t_step(x)
    return x


def tape_R_dynamic(word: list[int]) -> list[int]:
    """R_0..R_len grown by honest per-step lift selection (no formulas)."""
    rs = [0]
    r = 0
    for n in range(len(word)):
        lo, hi = r, r + (1 << n)
        lo_ok = orbit_parity_ok(lo, word[: n + 1])
        hi_ok = orbit_parity_ok(hi, word[: n + 1])
        if lo_ok == hi_ok:
            raise AssertionError('exactly one residue lift realizes the prefix')
        r = lo if lo_ok else hi
        rs.append(r)
    return rs


def tape_cylinder(word: list[int]) -> list[tuple[int, int, int]]:
    """(A_N, C_N, Q_N) for N = 0..len by L601's recurrence."""
    acq = [(1, 0, 1)]
    a, c = 1, 0
    for n, wbit in enumerate(word):
        c = 3**wbit * c + wbit * (1 << n)
        a = a * 3**wbit
        acq.append((a, c, 1 << (n + 1)))
    return acq


def anchor_state(ds: list[int], gs: list[int], upto: int) -> tuple[int, int, int]:
    """Transfer-page recursion through stage ``upto``."""
    D = H = C = 0
    for n in range(upto):
        C = 3 ** ds[n] * C + (1 << H) * ((1 << gs[n]) - 1)
        D += ds[n]
        H += gs[n] + ds[n + 1]
    return D, H, C


def main() -> int:
    """Run all four all-low endpoint transport verification legs."""
    ap = argparse.ArgumentParser()
    ap.add_argument(
        '--word-len',
        type=int,
        default=12,
        help='exhaustive tape-word length bound (legs 1 and 4)',
    )
    ap.add_argument('--max-stages', type=int, default=3)
    ap.add_argument('--max-d', type=int, default=3)
    ap.add_argument('--max-g', type=int, default=6)
    ap.add_argument(
        '--output',
        type=Path,
        default=Path(__file__).resolve().with_name('output') / 'results.json',
    )
    args = ap.parse_args()

    checks = failures = 0
    rows: list[dict[str, object]] = []

    def report(name: str, ok: bool, detail: str = '') -> None:
        nonlocal checks, failures
        checks += 1
        failures += 0 if ok else 1
        rows.append({'name': name, 'ok': bool(ok), 'detail': detail})
        print(f'{"PASS" if ok else "FAIL"} {name} :: {detail}')

    # ---- legs 1 and 4: exhaustive tape words -------------------------------
    words = low_bad = canon_bad = closed_bad = c3_bad = 0
    digit_bad = reassemble_bad = zero_reduce_bad = 0
    mut_sign_fired = mut_dropw_fired = 0
    for L in range(1, args.word_len + 1):
        for bits in product((0, 1), repeat=L):
            words += 1
            word = list(bits)
            rs = tape_R_dynamic(word)
            acq = tape_cylinder(word)
            seen_one = False
            for n in range(L + 1):
                A, C, Q = acq[n]
                a_n = t_iter(rs[n], n)
                # Theorem 1: 0 <= a_N < A_N
                if not (0 <= a_n < A):
                    low_bad += 1
                # canonical form after the first one
                if seen_one and a_n != (C * pow(Q, -1, A)) % A:
                    canon_bad += 1
                # closed residue formula
                if rs[n] != (-C * pow(A, -1, Q)) % Q:
                    closed_bad += 1
                # 3 never divides C_N (once nonzero)
                if C and C % 3 == 0:
                    c3_bad += 1
                # sign mutation: +C residue must violate divisibility somewhere
                if n and (A * ((C * pow(A, -1, Q)) % Q) + C) % Q:
                    mut_sign_fired += 1
                if n < L:
                    seen_one = seen_one or word[n] == 1
                    # Theorem D
                    bit = (rs[n + 1] - rs[n]) >> n
                    if bit != (a_n + word[n]) % 2:
                        digit_bad += 1
                    if word[n] == 0 and bit != a_n % 2:
                        zero_reduce_bad += 1
                    if bit != a_n % 2:
                        mut_dropw_fired += 1
            if rs[L] != sum(((rs[n + 1] - rs[n]) >> n) << n for n in range(L)):
                reassemble_bad += 1
    # tightness at the all-ones word
    ones = [1] * args.word_len
    rs1 = tape_R_dynamic(ones)
    tight_ok = all(t_iter(rs1[n], n) == 3**n - 1 for n in range(1, args.word_len + 1))

    report('T1.all_low_endpoint', low_bad == 0, f'words={words} bad={low_bad}')
    report('T1.canonical_form', canon_bad == 0, f'bad={canon_bad}')
    report('T1.closed_residue', closed_bad == 0, f'bad={closed_bad}')
    report('T1.three_never_divides_C', c3_bad == 0, f'bad={c3_bad}')
    report('T1.tight_at_all_ones', tight_ok, f'length={args.word_len}')
    report(
        'T1.mutation_sign_flip_fires',
        mut_sign_fired > 0,
        f'fired={mut_sign_fired}',
    )
    report('D.bit_rule', digit_bad == 0, f'bad={digit_bad}')
    report('D.bits_reassemble_R', reassemble_bad == 0, f'bad={reassemble_bad}')
    report('D.zero_letter_reduction', zero_reduce_bad == 0, f'bad={zero_reduce_bad}')
    report(
        'D.mutation_drop_w_fires',
        mut_dropw_fired > 0,
        f'fired={mut_dropw_fired}',
    )

    # ---- legs 2 and 3: anchor census ---------------------------------------
    cases = dict_bad = t3_bad = t4_bad = 0
    boundary = []
    div_total = div_not_boundary = 0
    smallest_converse = None
    mut_index_fired = 0
    for K in range(1, args.max_stages + 1):
        for ds in product(range(1, args.max_d + 1), repeat=K + 1):
            for gs in product(range(1, args.max_g + 1), repeat=K):
                word = []
                for i, d in enumerate(ds):
                    word += [1] * d
                    if i < len(gs):
                        word += [0] * gs[i]
                rs = tape_R_dynamic(word)
                for N in range(1, K + 1):
                    cases += 1
                    D, H, C = anchor_state(list(ds), list(gs), N)
                    P, Q = 3**D, 1 << H
                    rbar = (-C * pow(P, -1, Q)) % Q
                    num = P * rbar + C
                    if num % Q != 0:
                        raise AssertionError(f'non-exact division: {num} % {Q}')
                    aa = num // Q
                    tN = sum(ds[:N]) + sum(gs[:N]) + ds[N]
                    if (1 << ds[0]) * rbar - 1 != rs[tN] or t_iter(rs[tN], tN) + 1 != (
                        3 ** ds[N] * aa
                    ):
                        dict_bad += 1
                    if (1 << ds[0]) * rbar - 1 != rs[tN - 1]:
                        mut_index_fired += 1
                    if aa > P:
                        t3_bad += 1
                    d_prev, g_prev = ds[N - 1], gs[N - 1]
                    order = 2 * 3 ** (d_prev - 1)
                    if aa == P:
                        boundary.append((ds, gs, N))
                        if g_prev % order != 0 or g_prev % 2 != 0:
                            t4_bad += 1
                    if g_prev % order == 0:
                        div_total += 1
                        if aa != P:
                            div_not_boundary += 1
                            key = (sum(ds) + sum(gs), ds, gs, N)
                            if smallest_converse is None or key < smallest_converse:
                                smallest_converse = key

    report('L2.dictionary', dict_bad == 0, f'stage_cases={cases} bad={dict_bad}')
    report(
        'L2.mutation_index_shift_fires',
        mut_index_fired > 0,
        f'fired={mut_index_fired}',
    )
    report('T3.aa_at_most_P', t3_bad == 0, f'bad={t3_bad}')
    report(
        'T4.boundary_divisibility',
        t4_bad == 0 and len(boundary) > 0,
        f'boundary_cases={len(boundary)} bad={t4_bad}',
    )
    report(
        'T4.no_boundary_in_scope',
        all(gs[N - 1] % 2 == 0 for _, gs, N in boundary),
        'every boundary case has g_(N-1) even, i.e. outside the g-odd fence',
    )
    mut_odd = sum(1 for _, gs, N in boundary if gs[N - 1] % 2 == 0)
    report(
        'T4.mutation_odd_version_fires',
        mut_odd == len(boundary) and mut_odd > 0,
        f'violations={mut_odd}',
    )
    report(
        'T4.converse_is_false',
        div_not_boundary > 0,
        f'divisible={div_total} not_boundary={div_not_boundary} '
        f'smallest={smallest_converse!r}',
    )

    result = {
        'checks': rows,
        'close': {
            'checks': checks,
            'failures': failures,
            'words': words,
            'stage_cases': cases,
            'boundary_cases': len(boundary),
            'converse_not_boundary': div_not_boundary,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w') as fh:
        json.dump(result, fh, indent=1, default=str)
    print(
        f'\nchecks={checks} failures={failures} words={words} '
        f'stage_cases={cases} boundary={len(boundary)}'
    )
    print(f'output={args.output}')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())

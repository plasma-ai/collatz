#!/usr/bin/env python3
"""Certified 133-bit flint.arb and exact integer verification for L13618.

Verifies:
  1. All five finite facts of the four-track span-215 construction via
     certified 133-bit flint.arb Sturmian cut separation and exact int
     arithmetic (221 length-220 lists, 331 length-330 lists, rb_53 and
     rb_94 starts, 359-step CRT join with 1,440 distinct odd values).
  2. Primitive factorization rb_53 = B_12^3 B_17, rb_94 = B_12^2 B_17 B_12^3 B_17
     and minimal starts x_12 = 2167070, x_17 = 626262302.
  3. Exhaustive self-loop cluster classification on B_12 (11,124 words,
     max size 6) and (in full mode) B_17 (565,353 words, max size 4),
     proving (x_0 = 6 mod 8, {0, 78, 94, 126}) is the unique simultaneous
     self-returning cluster of size >= 4.
  4. Exact 119-step (120-site) and 120-step (121-site) word and bridge
     counts across all clean lists, matching the 41-digit min_bridges and
     enclosing gamma_1 and gamma_2.
"""

from __future__ import annotations

import sys
import time
from collections import defaultdict

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
ONE = arb(1)
HALF = arb(1) / arb(2)


def exact_floor_int(val: arb) -> int:
    """Return the exact integer floor of val, raising if ambiguous in arb."""
    fl = val.floor()
    if not fl.is_exact():
        raise ValueError(f'Ambiguous arb floor for {val}')
    k_int = round(float(fl.mid()))
    if fl != arb(k_int):
        raise ValueError(f'Exact integer mismatch for {fl}')
    return k_int


def exact_clean_lists(m: int) -> set[tuple[int, ...]]:
    """Enumerate all m + 1 clean lists of length m with certified arb cuts."""
    cuts: list[arb] = [arb(0)]
    for i in range(1, m + 1):
        val = -arb(i) * ALPHA
        fl_int = exact_floor_int(val)
        frac = val - arb(fl_int)
        if not (arb(0) < frac < ONE):
            raise ValueError(f'Cut out of (0, 1) at i={i}')
        cuts.append(frac)
    cuts.sort(key=lambda c: float(c.mid()))
    cuts.append(ONE)
    for j in range(len(cuts) - 1):
        if not (cuts[j + 1] > cuts[j]):
            raise ValueError(f'Non-separated cuts at index {j}')

    lists: set[tuple[int, ...]] = set()
    for j in range(len(cuts) - 1):
        phi = (cuts[j] + cuts[j + 1]) * HALF
        floors = [exact_floor_int(phi + arb(i) * ALPHA) for i in range(m + 1)]
        lst = tuple(floors[i + 1] - floors[i] for i in range(m))
        if not all(a in (1, 2) for a in lst):
            raise ValueError('Advance outside {1, 2}')
        lists.add(lst)
    if len(lists) != m + 1:
        raise ValueError(f'Expected {m + 1} clean lists, got {len(lists)}')
    return lists


def find_sub(seq: tuple[int, ...], sub: tuple[int, ...]) -> list[int]:
    """Return all start indices where tuple sub occurs in seq."""
    k = len(sub)
    return [i for i in range(len(seq) - k + 1) if seq[i : i + k] == sub]


def verify_track_cluster(
    x0: int,
    offsets: tuple[int, ...],
    blk: tuple[int, ...],
) -> tuple[bool, int, tuple[int, ...], int, int]:
    """Verify all track conditions on blk in exact integers."""
    vs = [x0 + o for o in offsets]
    max_span = 0
    min_mod4 = 10
    for a in blk:
        for i in range(len(vs) - 1):
            if not (vs[i] < vs[i + 1]):
                return False, 0, (), 0, 0
        max_span = max(max_span, vs[-1] - vs[0])
        min_mod4 = min(min_mod4, len({v & 3 for v in vs}))
        nxt: list[int] = []
        for v in vs:
            if v <= 0:
                return False, 0, (), 0, 0
            t = v & -v
            if t > 4:
                return False, 0, (), 0, 0
            num = 3 * v + t
            if num % (1 << a) != 0:
                return False, 0, (), 0, 0
            v2 = num >> a
            t2 = v2 & -v2
            if t2 > 4 or ((1 << a) * t2 <= t):
                return False, 0, (), 0, 0
            nxt.append(v2)
        vs = nxt
    for i in range(len(vs) - 1):
        if not (vs[i] < vs[i + 1]):
            return False, 0, (), 0, 0
    max_span = max(max_span, vs[-1] - vs[0])
    min_mod4 = min(min_mod4, len({v & 3 for v in vs}))
    return True, vs[0], tuple(v - vs[0] for v in vs), max_span, min_mod4


def enumerate_self_returning_clusters(
    blk: tuple[int, ...],
) -> tuple[bool, int, int, dict[int, dict[frozenset[int], int]]]:
    """Exhaustively enumerate all self-returning (y0 = x0 mod 8) clusters on blk."""
    m = len(blk)
    s = sum(blk)
    mod = abs(3**m - (1 << s))
    sign = 1 if (3**m > (1 << s)) else -1
    inv3 = pow(3, -m, 1 << s)
    partial_a = [0]
    for a in blk:
        partial_a.append(partial_a[-1] + a)

    states: list[tuple[int, int, int]] = [(b0, b0, 0) for b0 in (0, 1, 2)]
    for j, a in enumerate(blk):
        nxt: list[tuple[int, int, int]] = []
        w_coeff = (3 ** (m - 1 - j)) << partial_a[j]
        for b0, b, c_val in states:
            t = 1 << (2 - b)
            c2 = c_val + w_coeff * t
            for bn in (0, 1, 2):
                if bn < b + a:
                    if j == m - 1 and bn != b0:
                        continue
                    nxt.append((b0, bn, c2))
        states = nxt

    total_self_loops = len(states)
    by_r: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
    for b0, _bm, c_val in states:
        v0 = (-c_val * inv3) % (1 << s)
        t0 = 1 << (2 - b0)
        if (v0 & (2 * t0 - 1)) != t0:
            continue
        by_r[c_val % mod].append((c_val, v0, b0))

    clusters: dict[int, dict[frozenset[int], int]] = defaultdict(dict)
    max_sz = 0
    invariants_ok = True
    for items in by_r.values():
        if len(items) < 2:
            continue
        pts = sorted(((-sign * c_val) // mod, c_val, v0, b0) for c_val, v0, b0 in items)
        if len({c_val for _, c_val, _, _ in pts}) != len(pts):
            invariants_ok = False
        for idx0, (p0_i, c0_i, v0_0, _b0_0) in enumerate(pts):
            for k in range(8):
                x0 = v0_0 + (k << s)
                xm8 = x0 & 7
                ym0 = ((3**m) * x0 + c0_i) >> s
                if (ym0 & 7) != xm8:
                    continue
                good_d: list[int] = []
                for p1_i, c1_i, _, b0_1 in pts[idx0:]:
                    d = p1_i - p0_i
                    x1 = x0 + d
                    t1 = 1 << (2 - b0_1)
                    if (x1 & (2 * t1 - 1)) != t1:
                        continue
                    vm1 = ((3**m) * x1 + c1_i) >> s
                    if (vm1 & (2 * t1 - 1)) == t1:
                        if vm1 - ym0 != d:
                            invariants_ok = False
                        good_d.append(d)
                if len(good_d) != len(set(good_d)):
                    invariants_ok = False
                max_sz = max(max_sz, len(good_d))
                if len(good_d) >= 4:
                    fs = frozenset(good_d)
                    if fs not in clusters[xm8] or x0 < clusters[xm8][fs]:
                        clusters[xm8][fs] = x0
    return invariants_ok, total_self_loops, max_sz, clusters


def count_words_bridges(recs: set[tuple[int, ...]]) -> tuple[int, int, int, int, int]:
    """Return (min_w, max_w, max_given_b0, min_bridges, max_bridges) over recs."""
    min_w = 10**100
    max_w = 0
    max_given_b0 = 0
    min_b = 10**100
    max_b = 0
    for r in recs:
        dw = [1, 1, 1]
        db = [0, 1, 0]
        for a in r:
            nw = [0, 0, 0]
            nb = [0, 0, 0]
            for b in (0, 1, 2):
                for bn in (0, 1, 2):
                    if bn < b + a:
                        nw[bn] += dw[b]
                        nb[bn] += db[b]
            dw, db = nw, nb
        min_w = min(min_w, sum(dw))
        max_w = max(max_w, sum(dw))
        min_b = min(min_b, db[1])
        max_b = max(max_b, db[1])
        for b0 in (0, 1, 2):
            d = [0, 0, 0]
            d[b0] = 1
            for a in r:
                nd = [0, 0, 0]
                for b in (0, 1, 2):
                    for bn in (0, 1, 2):
                        if bn < b + a:
                            nd[bn] += d[b]
                d = nd
            max_given_b0 = max(max_given_b0, sum(d))
    return min_w, max_w, max_given_b0, min_b, max_b


def main(argv: list[str] | None = None) -> int:
    """Run the L13618 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13618: four-track (B_12, B_17) factorization, uniqueness, and counts.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13618 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    fl_0 = [exact_floor_int(arb(i) * ALPHA) for i in range(601)]
    tape0 = [fl_0[i + 1] - fl_0[i] for i in range(600)]
    marker = tuple(tape0[:55])

    c220 = exact_clean_lists(220)
    chk.check(
        'Fact 1: all 221 clean lists of length 220 contain length-55 phase-0 marker',
        len(c220) == 221 and all(len(find_sub(lst, marker)) >= 1 for lst in c220),
    )

    c330 = exact_clean_lists(330)
    rbs: set[tuple[int, ...]] = set()
    for lst in c330:
        pos = find_sub(lst, marker)
        for j in range(len(pos) - 1):
            rbs.add(lst[pos[j] + 55 : pos[j + 1] + 55])
    rbs_sorted = sorted(rbs, key=len)
    rb53 = rbs_sorted[0]
    rb94 = rbs_sorted[1]
    chk.check(
        'Fact 2: all 331 length-330 lists yield exactly return blocks (53, 84) and (94, 149)',
        len(c330) == 331
        and len(rbs_sorted) == 2
        and (len(rb53), sum(rb53)) == (53, 84)
        and (len(rb94), sum(rb94)) == (94, 149),
    )

    b12 = rb53[:12]
    b17 = rb53[36:]
    chk.check(
        'Primitive factorization rb_53 = B_12^3 B_17 and rb_94 = B_12^2 B_17 B_12^3 B_17',
        (len(b12), sum(b12)) == (12, 19)
        and (len(b17), sum(b17)) == (17, 27)
        and 3**12 - (1 << 19) == 7153
        and (1 << 27) - 3**17 == 5077565
        and rb53 == b12 * 3 + b17
        and rb94 == b12 * 2 + b17 + b12 * 3 + b17,
    )

    offs = (0, 78, 94, 126)
    x53 = 142518420527169830614274334
    x94 = 1876894381148901367651929822455455704122724638
    ok53, y53, o53, sp53, m4_53 = verify_track_cluster(x53, offs, rb53)
    ok94, y94, o94, sp94, m4_94 = verify_track_cluster(x94, offs, rb94)
    chk.check(
        'Facts 3-4: reported 27-digit and 46-digit starts on rb_53 and rb_94',
        x53 % 8 == 6
        and x94 % 8 == 6
        and ok53
        and ok94
        and (o53, y53 % 8, sp53, m4_53) == (offs, 6, 215, 2)
        and (o94, y94 % 8, sp94, m4_94) == (offs, 6, 215, 2),
    )

    x12 = 2167070
    x17 = 626262302
    ok12, y12, o12, sp12, m4_12 = verify_track_cluster(x12, offs, b12)
    ok17, y17, o17, sp17, m4_17 = verify_track_cluster(x17, offs, b17)
    chk.check(
        'Minimal starts x_12 = 2167070 and x_17 = 626262302 on B_12 and B_17',
        x12 % 8 == 6
        and x17 % 8 == 6
        and ok12
        and ok17
        and (o12, y12 % 8, sp12, m4_12) == (offs, 6, 215, 2)
        and (o17, y17 % 8, sp17, m4_17) == (offs, 6, 215, 2),
    )

    ends0 = [
        i + 55 for i in range(len(tape0) - 55) if tuple(tape0[i : i + 55]) == marker
    ]
    blks6 = [tuple(tape0[ends0[j] : ends0[j + 1]]) for j in range(6)]
    starts_map = {53: x53, 94: x94}
    ends_map = {53: y53, 94: y94}
    cur_x = starts_map[len(blks6[-1])]
    cur_s = sum(blks6[-1])
    crt_ok = [len(b) for b in blks6] == [53, 53, 53, 53, 53, 94]
    for blk in reversed(blks6[:-1]):
        m1 = len(blk)
        s1 = sum(blk)
        x1 = starts_map[m1]
        y1 = ends_map[m1]
        if (cur_x - y1) % 8 != 0:
            crt_ok = False
        rhs = ((cur_x - y1) // 8) % (1 << cur_s)
        w = (rhs * pow(3, -m1, 1 << cur_s)) % (1 << cur_s)
        cur_x = x1 + (8 << s1) * w
        cur_s += s1
    full_359 = [a for b in blks6 for a in b]
    vs = [cur_x + o for o in offs]
    odd_vals: set[int] = set()
    max_sp = 0
    for a in full_359:
        for v in vs:
            odd_vals.add(v // (v & -v))
        max_sp = max(max_sp, vs[-1] - vs[0])
        vs = [(3 * v + (v & -v)) >> a for v in vs]
    for v in vs:
        odd_vals.add(v // (v & -v))
    max_sp = max(max_sp, vs[-1] - vs[0])
    chk.check(
        'Fact 5: 359-step CRT chain produces 1,440 distinct odd values within span 215',
        crt_ok and len(full_359) == 359 and len(odd_vals) == 1440 and max_sp == 215,
    )

    inv12, n12, max12, cl12 = enumerate_self_returning_clusters(b12)
    chk.check(
        'B_12 exhaustive self-loop enumeration (11,124 words, max cluster size 6)',
        inv12
        and n12 == 11124
        and max12 == 6
        and any(
            frozenset(offs).issubset(s12) and start12 == x12
            for s12, start12 in cl12[6].items()
        ),
    )
    if not quick:
        inv17, n17, max17, cl17 = enumerate_self_returning_clusters(b17)
        simul_ge4: list[tuple[int, int, tuple[int, ...], int, int]] = []
        for xm8 in range(8):
            for s12, start12 in cl12[xm8].items():
                for s17, start17 in cl17[xm8].items():
                    inter = s12 & s17
                    if len(inter) >= 4:
                        simul_ge4.append(
                            (len(inter), xm8, tuple(sorted(inter)), start12, start17)
                        )
        simul_ge4 = sorted(set(simul_ge4))
        chk.check(
            'Exhaustive (B_12, B_17) classification (11,124 x 565,353): unique size >= 4 cluster',
            inv17
            and n17 == 565353
            and max17 == 4
            and simul_ge4 == [(4, 6, offs, x12, x17)],
        )

    c119 = exact_clean_lists(119)
    c120 = exact_clean_lists(120)
    _min_w119, max_w119, _, _, _ = count_words_bridges(c119)
    min_w120, max_w120, max_b0_120, min_b120, max_b120 = count_words_bridges(c120)

    delta_w = arb(136) / (arb(120) * ALPHA)
    delta_b = arb(133) / (arb(120) * ALPHA)
    gamma_1 = arb(1) / arb(4) - delta_w / arb(8)
    gamma_2 = (arb(47) / arb(72)) * delta_b - arb(1) / arb(4)

    chk.check(
        'Exact 120-step min/max bridges and 119-step vs 120-step word-count resolution',
        len(c119) == 120
        and len(c120) == 121
        and min_b120 == 12527248470280220602622019860835545288547
        and max_b120 == 23639196005814174198989492844045843174288
        and min_b120 > (1 << 133)
        and max_w119 < (1 << 136)
        and max_b0_120 == max_w119
        and min_w120 > (1 << 136)
        and bool(arb('133.202193') < arb(min_b120).log() / LN2 < arb('133.202194'))
        and bool(arb('134.118304') < arb(max_b120).log() / LN2 < arb('134.118305'))
        and bool(arb('135.491149') < arb(max_w119).log() / LN2 < arb('135.491150'))
        and bool(arb('136.224950') < arb(min_w120).log() / LN2 < arb('136.224951'))
        and bool(arb('136.788045') < arb(max_w120).log() / LN2 < arb('136.788046'))
        and bool(arb('0.1606182849') < gamma_1 < arb('0.1606182850'))
        and bool(arb('0.2064747557') < gamma_2 < arb('0.2064747558'))
        and bool(gamma_2 > gamma_1),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())

"""Exact integer checks for L13597 (tame-depth phase transition at B = 1 vs B = 2)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def t_step(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) >> 1 if (x & 1) else (x >> 1)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise ValueError(f'v2 requires positive integer, got {n}')
    return (n & -n).bit_length() - 1


def ceil_h(odd_cnt: int, t: int) -> int:
    """Return exact integer ceil(odd_cnt * log_2(3) - t) via integer bit_length."""
    if odd_cnt == 0:
        return -t
    return (3**odd_cnt).bit_length() - t


def h_le_int(odd_cnt: int, t: int, width: int) -> bool:
    """Return exact truth value of odd_cnt * log_2(3) - t <= width for integer width."""
    exp = t + width
    if exp < 0:
        return False
    return (3**odd_cnt) <= (1 << exp)


def h_gt_int(odd_cnt: int, t: int, width: int) -> bool:
    """Return exact truth value of odd_cnt * log_2(3) - t > width for integer width."""
    exp = t + width
    if exp < 0:
        return True
    return (3**odd_cnt) > (1 << exp)


def complete_orbit(n: int) -> tuple[list[int], list[int]]:
    """Return (preperiod, cycle) for a positive start reaching the 1-2 cycle."""
    xs = [n]
    seen_one = n == 1
    x = n
    while True:
        x = t_step(x)
        xs.append(x)
        if x == 1:
            if seen_one:
                break
            seen_one = True
    k0 = xs.index(1)
    if xs[k0] != 1 or xs[k0 + 1] != 2 or xs[k0 + 2] != 1:
        raise RuntimeError(f'unexpected cycle structure for n={n}')
    return xs[:k0], [1, 2]


def check_b1_trapping(checker: Checker) -> None:
    """Verify clause (a) trapping on real orbits and the B = 2 escape mutation control."""
    trap_ok = True
    cases = ((3, 2, 1, 1), (11, 2, 1, 1), (12, 1, 3, 3), (23, 4, 3, 3), (21, 0, 1, 2))
    for n, width, t0, t1 in cases:
        pre, cyc = complete_orbit(n)
        n_len = len(pre) + 20
        xs = [
            pre[k] if k < len(pre) else cyc[(k - len(pre)) % len(cyc)]
            for k in range(n_len)
        ]
        depths = [v2(x + 1) for x in xs]
        odd_arr = [0] * (n_len + 1)
        for t in range(n_len):
            odd_arr[t + 1] = odd_arr[t] + (xs[t] & 1)
        if t1 < t0 or not h_le_int(odd_arr[t1], t1, width):
            trap_ok = False
        for t in range(t0, n_len):
            if h_le_int(odd_arr[t], t, width) and depths[t] > 1:
                trap_ok = False
        s = t1
        s_set: set[int] = set()
        while s < n_len - 2:
            if not h_le_int(odd_arr[s], s, width) or depths[s] > 1:
                trap_ok = False
            s_set.add(s)
            if xs[s] & 1:
                if (xs[s + 1] & 1) != 0 or depths[s + 1] != 0:
                    trap_ok = False
                s += 2
            else:
                s += 1
        for t in range(t1, n_len - 2):
            if depths[t] > 1:
                trap_ok = False
            if (xs[t] & 1) and (t not in s_set or not h_le_int(odd_arr[t], t, width)):
                trap_ok = False
        if 1 not in xs[t1:]:
            trap_ok = False
    checker.check(
        'B = 1 trapping and reach-1 on orbits n in {3, 11, 12, 23, 21}', trap_ok
    )

    w_mut = [0] + [1, 1, 0] * 10
    o_mut = [0]
    for bit in w_mut:
        o_mut.append(o_mut[-1] + bit)
    mut_ok = h_le_int(o_mut[1], 1, 0) and h_gt_int(o_mut[len(w_mut)], len(w_mut), 0)
    checker.check('B = 2 escape mutation control 0 (110)^10 leaves T_(0,0)', mut_ok)


def check_b2_countermodel(checker: Checker, num_epochs: int) -> None:
    """Verify exact-integer construction and properties of B = 2 countermodel w*."""
    word: list[int] = []
    odd_cur = 0
    t_cur = 0
    epochs: list[tuple[int, int, int, int, int, int]] = []
    build_ok = True

    for m in range(1, num_epochs + 1):
        t_m = t_cur
        k_m = max(1, ceil_h(odd_cur, t_m) + 1)
        s_m = 6 * (m + 2)
        l_m = k_m + 2 * s_m + 3

        word.extend([0] * k_m)
        z_m = t_m + k_m
        o_zm = odd_cur
        if not h_le_int(o_zm, z_m, -1):
            build_ok = False
        if z_m >= 2 and (3**o_zm) < (1 << (z_m - 2)):
            build_ok = False

        word.extend([1, 1, 0] * s_m)
        u_m = z_m + 3 * s_m
        o_um = o_zm + 2 * s_m
        if not h_gt_int(o_um, u_m, m):
            build_ok = False

        word.extend([1] * l_m + [0])
        p_m = u_m + l_m + 1
        o_pm = o_um + l_m
        if not h_gt_int(o_pm, p_m, m):
            build_ok = False

        r_m = ceil_h(o_pm, p_m) + 2
        word.extend([1, 0] + [1, 1, 0] * r_m)
        t_next = p_m + 2 + 3 * r_m
        o_next = o_pm + 1 + 2 * r_m
        epochs.append((m, t_m, z_m, u_m, p_m, t_next))
        t_cur = t_next
        odd_cur = o_next

    total_len = len(word)
    word_pad = word + [0] * 10
    depths = [0] * total_len
    run = 0
    for t in range(total_len - 1, -1, -1):
        run = run + 1 if word_pad[t] == 1 else 0
        depths[t] = run
    scores = [3 * depths[t] - 2 * t for t in range(total_len)]
    odd_arr = [0] * (total_len + 1)
    for t in range(total_len):
        odd_arr[t + 1] = odd_arr[t] + word[t]

    props_ok = True
    prev_score = 10**18
    checked_epochs = num_epochs - 1
    for idx in range(checked_epochs):
        m, t_m, z_m, u_m, p_m, t_next = epochs[idx]
        if not h_le_int(odd_arr[z_m], z_m, 0):
            props_ok = False
        for t in range(u_m, t_next):
            if not h_gt_int(odd_arr[t], t, m):
                props_ok = False
        for t in range(t_m, u_m):
            if depths[t] > 2 or scores[t] >= scores[u_m]:
                props_ok = False
        if scores[u_m] >= prev_score or scores[p_m] >= scores[u_m]:
            props_ok = False
        prev_score = scores[p_m]
        if word[p_m - 1] != 0 or depths[p_m] != 1:
            props_ok = False
        max_future_after_exit = max(
            scores[t] + 2 * (p_m + 1) for t in range(p_m + 1, total_len)
        )
        if max_future_after_exit != 4:
            props_ok = False
        for t in range(p_m + 1, total_len):
            if scores[t] >= scores[p_m]:
                props_ok = False
    if scores[epochs[checked_epochs][3]] >= scores[epochs[checked_epochs - 1][4]]:
        props_ok = False

    checker.check(
        f'exact-integer w* construction ({num_epochs} epochs, {total_len} bits)',
        build_ok,
    )
    checker.check(
        f'CT, H2_1, Q_(p_m) = 4, and non-pd tame epochs on epochs 1..{checked_epochs}',
        props_ok,
    )


def main() -> int:
    """Run exact integer verification for L13597."""
    parser = evidence_parser('Exact checks for L13597 (tame-depth phase transition)')
    args = parser.parse_args()
    checker = Checker()

    check_b1_trapping(checker)
    check_b2_countermodel(checker, num_epochs=6 if args.quick else 8)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

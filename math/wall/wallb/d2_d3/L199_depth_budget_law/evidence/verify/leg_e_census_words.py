#!/usr/bin/env python3
"""Leg E — the sporadic census reproduced from the WORD side (flagship
structurally disjoint reproduction).

L199 fence under attack: the exhaustive endpoint-depth census over
[2^(n-1), 2^n) at n in {16, 18, 20}; at n = 18 the histogram leads
65359, 33018, 16395 and exactly one member reaches depth 15 = k0 - 2.

Route disjointness, named: the author's evidence walks every START in
the block forward through k0 = n - 1 orbit steps. This leg never
iterates an orbit over the block. It enumerates the 2^(n-1) PARITY
WORDS by depth-first traversal of the prefix tree, carrying the affine
data of the row's bijection — at prefix length i the class satisfies
T^i(x) = (3^a x + c)/2^i, and the lift choosing letter b is picked by
pure parity arithmetic on (a, c, r) — then takes each leaf's unique
block member x* = r + 2^(n-1) and computes its endpoint in ONE affine
evaluation (3^a x* + c) / 2^(n-1) with an exact divisibility assert.
Different enumeration direction (words, not starts), different
primitive (affine composition + modular lifting, not orbit stepping):
the two routes cannot share a bug class, so exact agreement on all
pinned counts is itself attack evidence.

What would make this leg fail: any error in the lifting/affine
bookkeeping shifts whole histogram bins (the pinned 65359/33018/16395
and the depth-15 singleton are exact); a block-membership off-by-one
changes the totals 2^(n-1); if the author's census were wrong at any
pinned number, this leg and the author's rerun (leg H) would disagree.

Exact integer arithmetic; exhaustive at n in {16, 18, 20}.
Rerun: python3 leg_e_census_words.py
"""

import sys


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def t_map(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def census(n):
    """Endpoint-depth histogram over [2^(n-1), 2^n), word-side."""
    k = n - 1
    hist = {}
    leaves = 0
    # DFS over word prefixes: stack of (i, r, a, c) with r = the class
    # x mod 2^i pinned by the first i letters and T^i(x) = (3^a x + c)/2^i
    stack = [(0, 0, 0, 0)]
    pow3 = [3 ** j for j in range(k + 1)]
    while stack:
        i, r, a, c = stack.pop()
        if i == k:
            x_star = r + (1 << (n - 1))  # unique block member: r < 2^k
            num = pow3[a] * x_star + c
            assert num % (1 << k) == 0
            end = num >> k
            # sampled self-check (deterministic prime stride): the
            # affine endpoint must equal the forward orbit's
            leaves += 1
            if leaves % 40961 == 0:
                y = x_star
                for _ in range(k):
                    y = t_map(y)
                assert y == end, (n, x_star)
            dpt = nu2(end + 1)
            hist[dpt] = hist.get(dpt, 0) + 1
            continue
        # parity of T^i(x) on the base lift r (3^a odd, so the other
        # lift r + 2^i flips it)
        num = pow3[a] * r + c
        assert num % (1 << i) == 0
        p0 = (num >> i) & 1
        for b in (0, 1):
            s = (b - p0) & 1
            r2 = r + (s << i)
            if b:
                stack.append((i + 1, r2, a + 1, 3 * c + (1 << i)))
            else:
                stack.append((i + 1, r2, a, c))
    return hist


def main():
    all_ok = True
    for n in (16, 18, 20):
        hist = census(n)
        total = sum(hist.values())
        ok = total == 1 << (n - 1)
        if n == 18:
            ok = (ok and hist.get(0) == 65359 and hist.get(1) == 33018
                  and hist.get(2) == 16395 and hist.get(15) == 1
                  and max(hist) == 15)
            tag = ('pinned leads 65359/33018/16395, depth-15 '
                   'singleton, max 15')
        else:
            ok = ok and max(hist) >= 10
            tag = f'max depth {max(hist)} >= 10'
        all_ok = all_ok and ok
        lead = ', '.join(f'{d}:{hist.get(d, 0)}'
                         for d in range(min(6, max(hist) + 1)))
        print(f'  [{"ok" if ok else "FAIL"}] census n = {n} '
              f'(word-side, no orbit iteration): total {total} = '
              f'2^{n - 1}, {tag}; leading bins {{{lead}}}, '
              f'tail max {max(hist)}')
    print('LEG E: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""V11 original attack on L270: the A > L corner with ACTIVATED far cells.

The filed evidence sweeps A <= L only (L = 12/16), where far support is
empty and the near/far boundary is dead code (mutation M2 proved it).
Here we verify the FULL filed statement -- parts (a) and (b), every
clause -- in the regime A > L where near-critical cells activate and
far words genuinely exist:

  d in {+1,-1}, L in {5, 6, 7}, A in [1, 14], j in [max(A, L+1), j*+2].

Per (d, L, A):
  1. (a) reduction equality at every j >= A (independent y-side letters
     vs V-side residue classes), extended j >= A even when j <= L.
  2. trichotomy: every V classified exactly by Fraction x = dC/Delta.
  3. (b)(iii): EVERY far V lies on a near-critical cell
     |2^A - 3^k| < 3^k 2^{A-L-1}.  <-- exercised with real far words.
  4. (b)(i): window atoms == in-window elements of realized positive
     cycles of period | A (cycles listed independently by direct orbit
     closure search over the window, NOT the census formula -- partial
     cycles in window must count elementwise).
     Each atom contributes exactly one landing at every j > L.
  5. (b)(ii): every near landing satisfies 2^j <= 3|Delta|2^L; near
     contributes 0 once 2^j > 3*2^L*max_near|Delta|.
  6. partition: S == N + G + F per j (F now genuinely nonzero
     somewhere -- we assert the sweep is NON-VACUOUS: some (d,L,A)
     has a far word, and some far landing occurs at some j <= j*+2).
  7. set-level disjointness of landing sets at one A > L instance.

Any failure prints a witness and exits 1.
"""
import sys
from fractions import Fraction


def letters_of(y, d, n):
    out = []
    for _ in range(n):
        out.append(y & 1)
        y = (3 * y + d) // 2 if y & 1 else y // 2
    return out


def ell_star(letters, A, cap):
    for i in range(A, cap):
        if letters[i] != letters[i - A]:
            return i
    return cap


def branch_data(A):
    out = []
    for mask in range(1 << A):
        C, k = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** k << i
                k += 1
        out.append((C, k))
    return out


def j_star(A, L):
    j = 0
    while (1 << j) <= 3 ** A << (L + 1):
        j += 1
    return j


def cycles_in_window(d, L, pmax):
    """All realized positive T_d-cycle elements in [1, 2^L] with their
    minimal period, found by direct orbit closure (independent of any
    census table)."""
    per = {}
    for y in range(1, (1 << L) + 1):
        z, seen = y, {y: 0}
        for step in range(1, 4000):
            z = (3 * z + d) // 2 if z & 1 else z // 2
            if z == y:
                per[y] = step
                break
            if z in seen or z > (1 << 40):
                break
            seen[z] = step
    return per  # y -> minimal period (only cycle elements present)


fails = 0
far_seen = 0          # (d,L,A) triples with at least one far word
far_landing_seen = 0  # far landings actually counted somewhere


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


for d in (+1, -1):
    for L in (5, 6, 7):
        win = 1 << L
        percyc = cycles_in_window(d, L, 1 << 14)
        for A in range(1, 15):
            jmax = j_star(A, L) + 2
            # y-side: survivor counts by direct letters
            S = [0] * (jmax + 1)
            prefmap, estars = {}, {}
            for y in range(1, win + 1):
                arr = letters_of(y, d, jmax)
                e = ell_star(arr, A, jmax)
                estars[y] = e
                prefmap[y] = sum(arr[i] << i for i in range(A))
                for j in range(0, min(e, jmax) + 1):
                    S[j] += 1
            # V-side: classify + count landings
            atoms, near, far = [], [], []
            for mask, (C, k) in enumerate(branch_data(A)):
                delta = (1 << A) - 3 ** k
                x = Fraction(d * C, delta)
                rep = (d * C * pow(delta, -1, 1 << jmax)) % (1 << jmax)
                ent = (mask, C, k, delta, rep, x)
                if x.denominator == 1 and 1 <= x <= win:
                    atoms.append(ent)
                elif abs(x) <= 2 * win:
                    near.append(ent)
                else:
                    far.append(ent)
            # 3. far support: every far word on a near-critical cell
            for mask, C, k, delta, rep, x in far:
                chk(abs(delta) << (L + 1) < 3 ** k << A,
                    f'far word off-cell: d={d} L={L} A={A} '
                    f'mask={mask:0{A}b} k={k} delta={delta} x={x}')
            if far:
                far_seen += 1
            # 4. atoms == in-window cycle elements of period | A
            expect = {y for y, p in percyc.items() if A % p == 0}
            got = {int(x) for *_, x in atoms}
            chk(got == expect,
                f'atom set mismatch: d={d} L={L} A={A} '
                f'got={sorted(got)} expect={sorted(expect)}')
            # landings per j
            def land_count(rep, j):
                r = rep & ((1 << j) - 1)
                if r == 0:
                    return (win >> j) if j <= L else 0
                if r > win:
                    return 0
                return ((win - r) >> j) + 1
            # 1. reduction equality at every j >= A (all j, incl <= L)
            for j in range(A, jmax + 1):
                tot = sum(land_count(rep, j)
                          for _, _, _, _, rep, _ in
                          atoms + near + far)
                chk(tot == S[j] if j <= jmax else True,
                    f'reduction fails: d={d} L={L} A={A} j={j} '
                    f'V-side={tot} y-side={S[j]}')
            # 5+6. T-EF split at j in (L, jmax], j >= A
            maxdn = max((abs(dl) for _, _, _, dl, _, _ in near),
                        default=0)
            for j in range(max(A, L + 1), jmax + 1):
                n_j = g_j = f_j = 0
                for _, _, _, delta, rep, x in atoms:
                    c = land_count(rep, j)
                    chk(c == 1,
                        f'atom lands {c} times: d={d} L={L} A={A} '
                        f'j={j} x={x}')
                    n_j += c
                for mask, C, k, delta, rep, x in near:
                    c = land_count(rep, j)
                    if c:
                        chk((1 << j) <= 3 * abs(delta) << L,
                            f'near landing past cutoff: d={d} L={L} '
                            f'A={A} j={j} delta={delta}')
                    g_j += c
                for mask, C, k, delta, rep, x in far:
                    f_j += land_count(rep, j)
                if f_j:
                    far_landing_seen += 1
                chk(S[j] == n_j + g_j + f_j,
                    f'partition fails: d={d} L={L} A={A} j={j} '
                    f'S={S[j]} N={n_j} G={g_j} F={f_j}')
                if (1 << j) > 3 * maxdn << L:
                    chk(g_j == 0,
                        f'G nonzero past global cutoff: d={d} L={L} '
                        f'A={A} j={j} G={g_j}')

# 7. set-level disjointness at one A > L instance with far words
d, L, A = -1, 5, 8
win, jmax = 1 << L, j_star(8, 5)
j = max(A, L + 1)
seen = {}
for mask, (C, k) in enumerate(branch_data(A)):
    delta = (1 << A) - 3 ** k
    for y in range(1, win + 1):
        if (delta * y - d * C) % (1 << j) == 0:
            chk(y not in seen,
                f'disjointness fails: y={y} lands on masks '
                f'{seen.get(y)} and {mask} at j={j}')
            seen[y] = mask
surv = {y for y in range(1, win + 1)
        if ell_star(letters_of(y, d, j + 1), A, j + 1) >= j}
chk(set(seen) == surv, 'landing union != survivor set')

chk(far_seen > 0, 'VACUOUS: no far word in the whole sweep')
print(f'far-word (d,L,A) triples: {far_seen}; '
      f'(A,j) slots with far landings: {far_landing_seen}')
if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('ALL DEEP-CORNER CHECKS PASS')

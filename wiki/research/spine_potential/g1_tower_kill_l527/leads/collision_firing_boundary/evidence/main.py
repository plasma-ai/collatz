"""THEOREM M certification: sub-half-row members of the rigid greedy family.

Certificate for THEOREM M on the lead page: for a nondecreasing 0/1-increment
depth schedule with D_i = Theta(i^a), a < 1, the greedy block word
w = prod_i 1^{D_i} 0 (100)^{m_i} lies in DIV* and H1 (tending horn), has
subword complexity O(K^2 log K), and height exponent theta = a/(a+1) < 1/2 --
so the filed height/complexity collision fires at all large K and no positive
integer realizes the word.

Exact integer arithmetic only (certified log2(3) bracket with exact bignum
fallback); stdlib only; imports nothing from any other driver.

Rungs: the schedule-level checks below are COMPUTATIONAL EVIDENCE at exactly
the enumerated scopes; the asymptotic statements are argued on the lead page.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

FAIL: list[str] = []
NCHECK = 0


def check(name: str, cond: bool, extra: str = '') -> None:
    """Record one named check and print its PASS/FAIL status."""
    global NCHECK
    NCHECK += 1
    print(('PASS ' if cond else 'FAIL ') + name + (f' -- {extra}' if extra else ''))
    if not cond:
        FAIL.append(name)


# Certified bracket for log2(3): each candidate is classified by an exact power
# comparison, so the fast path can never be assigned the wrong side.
CANDS = [
    (2, 1),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
    (176251, 111202),
    (301994, 190537),
]
LO_N, LO_D = max(
    [(p, q) for p, q in CANDS if 3**q > 2**p],
    key=lambda t: Fraction(*t),
)
HI_N, HI_D = min(
    [(p, q) for p, q in CANDS if 3**q < 2**p],
    key=lambda t: Fraction(*t),
)
check(
    'log2(3) bracket certified by exact power comparisons',
    Fraction(LO_N, LO_D) < Fraction(HI_N, HI_D),
    f'{LO_N}/{LO_D} < log2 3 < {HI_N}/{HI_D}',
)


def ge3(odd_cnt: int, n: int) -> bool:
    """Return whether 3^odd_cnt >= 2^n using certified bracket with exact fallback."""
    if odd_cnt * LO_N >= n * LO_D:
        return True
    if odd_cnt * HI_N < n * HI_D:
        return False
    return 3**odd_cnt >= 2**n


def build(depths: list[int]) -> tuple[bytes, list[dict[str, int]]]:
    """Construct the greedy block word and block metadata for a depth schedule."""
    word, N, odd_cnt, blocks = bytearray(), 0, 0, []
    for D in depths:
        m = 0
        while ge3(odd_cnt + D + m + 1, N + D + 1 + 3 * (m + 1)):
            m += 1
        start = len(word)
        word.extend(b'\x01' * D + b'\x00' + b'\x01\x00\x00' * m)
        blocks.append(
            {
                'D': D,
                'm': m,
                'start': start,
                'peak_n': start + D,
                'peak_O': odd_cnt + D,
                'N_after': len(word),
                'O_after': odd_cnt + D + m,
            }
        )
        N, odd_cnt = len(word), odd_cnt + D + m
    return bytes(word), blocks


def anchors_of(word: bytes) -> list[tuple[int, int]]:
    """Return (start_index, run_length) pairs for all maximal 1-runs in word."""
    out, k, n = [], 0, len(word)
    while k < n:
        if word[k]:
            d = 0
            while k + d < n and word[k + d]:
                d += 1
            out.append((k, d))
            k += d
        else:
            k += 1
    return out


def depth_array(word: bytes) -> list[int]:
    """Return remaining 1-run depth at every position in word."""
    dep = [0] * len(word)
    for r, d in anchors_of(word):
        for j in range(d):
            dep[r + j] = d - j
    return dep


def pd_set(word: bytes) -> set[int]:
    """Return the suffix-maximum index set of 3*dep[k] - 2*k."""
    dep = depth_array(word)
    out, run = set(), -(10**18)
    for k in range(len(word) - 1, -1, -1):
        B = 3 * dep[k] - 2 * k
        if run <= B:
            out.add(k)
        run = max(run, B)
    return out


def clearance_direct(anch: list[tuple[int, int]], r: int, d: int) -> int:
    """Return direct clearance Q = max(0, max_{rho > r+d} (3*dr - 2*(rho - r - d)))."""
    e = r + d
    return max([0, *[3 * dr - 2 * (rho - e) for rho, dr in anch if rho > e]])


def complexity(word: bytes, K: int) -> int:
    """Return the number of distinct length-K factors of word."""
    return len({word[i : i + K] for i in range(len(word) - K + 1)})


# --------------------------------------------------------------- schedules
def sched_power(
    n: int, a_num: int, a_den: int, offset: int = 1, base: int = 22
) -> list[int]:
    """Return a power-law depth schedule D_i = base + ceil((i + offset)^(a_num/a_den))."""
    out = []
    for i in range(n):
        x, v = i + offset, 1
        while v**a_den < x**a_num:
            v += 1
        out.append(base + v)
    return out


def sched_irregular(n: int, base: int = 22) -> list[int]:
    """Return an irregular 0/1-increment depth schedule with D_i = Theta(sqrt(i)).

    Increments are placed at thresholds jittered by the binary digits of
    powers of 3 (a fixed, aperiodic rule).
    """
    out, D, k = [], base, 0
    thresh = 1
    for i in range(n):
        if i >= thresh:
            D += 1
            k += 1
            thresh = (k + 1) * (k + 1) + (pow(3, k, 7) % 3)
        out.append(D)
    return out


def verify_class(depths: list[int], tag: str) -> tuple[bytes, list[dict[str, int]]]:
    """Verify DIV* and H1 tending-horn conditions for a depth schedule."""
    word, blocks = build(depths)
    anch = anchors_of(word)
    pdset = pd_set(word)
    dep = depth_array(word)
    main_anchors = [(b['start'], b['D']) for b in blocks]
    mainstarts = {r for r, _ in main_anchors}
    cut = blocks[-2]['start']
    check(
        f'{tag} 0/1 increments and D >= 22',
        min(depths) >= 22
        and all(depths[i + 1] - depths[i] in (0, 1) for i in range(len(depths) - 1)),
    )
    odd_cnt, ok_p = 0, True
    for n, ltr in enumerate(word):
        if not ge3(odd_cnt, n):
            ok_p = False
            break
        odd_cnt += ltr
    check(f'{tag} P_n >= 1 at all {len(word)} positions', ok_p)
    check(
        f'{tag} boundary P in [1, 8/3)',
        all(
            ge3(b['O_after'], b['N_after'])
            and 3 ** b['O_after'] * 3 < 2 ** b['N_after'] * 8
            for b in blocks
        ),
    )
    check(
        f'{tag} every main anchor pd; no filler anchor pd; no stray pd',
        all(r in pdset for r, _ in main_anchors if r < cut)
        and not [r for r, _ in anch if r < cut and r not in mainstarts and r in pdset]
        and not [
            k
            for k in pdset
            if k < cut and not any(r <= k < r + D for r, D in main_anchors)
        ],
    )
    qs, ok_q, ok_min = [], True, True
    for i in range(len(blocks) - 2):
        b = blocks[i]
        qc = 3 * blocks[i + 1]['D'] - 2 * (1 + 3 * b['m'])
        ok_q &= qc == clearance_direct(anch, b['start'], b['D'])
        ok_min &= min(
            dep[k] for k in range(b['start'], b['start'] + b['D']) if k in pdset
        ) == -(-qc // 5)
        qs.append(qc)
    check(
        f'{tag} Q_i == L577(B) direct max, min pd depth == ceil(Q/5)',
        ok_q and ok_min,
    )
    # H1 is the coercive lower envelope Q_i > 3D_i/7 - 8, not monotonicity
    # (the greedy rotation makes Q_i itself non-monotone).
    check(
        f'{tag} H1 tending horn: Q_i > 3D_i/7 - 8 > 0 at every block',
        min(qs) > 0
        and all(qs[i] > Fraction(3 * blocks[i]['D'], 7) - 8 for i in range(len(qs))),
        f'Q_0={qs[0]}, Q_last={qs[-1]}, minQ={min(qs)}',
    )
    incs, odd_cnt = [], 0
    for b in blocks:
        incs.append(Fraction(2 ** b['start'], 3 * 3**odd_cnt))
        odd_cnt = b['O_after']
    check(f'{tag} DIV*: per-block S increment > 1/8', min(incs) > Fraction(1, 8))
    return word, blocks


def complexity_stable(
    depths_full: list[int],
    K: int,
    extras: tuple[int, ...] = (2, 4, 6),
) -> tuple[list[int], tuple[bytes, list[dict[str, int]]] | None]:
    """Compute stabilized p_w(K) for the infinite word by extending the prefix.

    Once two consecutive blocks have D >= K and filler 3m >= K, no later
    window yields a new length-K factor. An upper bound on p_w(K) is what
    the firing certificate needs, so stabilization is the load-bearing check.
    """
    i_star = next(i for i, D in enumerate(depths_full) if D >= K)
    counts: list[int] = []
    first: tuple[bytes, list[dict[str, int]]] | None = None
    for extra in extras:
        w, blocks = build(depths_full[: i_star + extra])
        if not all(3 * b['m'] >= K for b in blocks[-extra:]):
            raise AssertionError(
                f'filler condition 3*m >= {K} failed on trailing {extra} blocks'
            )
        counts.append(complexity(w, K))
        if first is None:
            first = (w, blocks)
    return counts, first


def firing_certificate(
    blocks: list[dict[str, int]], K: int, M: int, p: int
) -> tuple[bool, Any]:
    """Run exact integer test of 2^K + 2 > Phi_{w,M}(p) via peak envelope.

    Checks 3^{O_i}(3M + p) < 3 * 2^{n_i + K} at the peak of every block
    starting at or before p.
    """
    worst = None
    for b in blocks:
        if b['start'] > p:
            break
        n_i, odd_i = b['peak_n'], b['peak_O']
        lhs, rhs = 3**odd_i * (3 * M + p), 3 * 2 ** (n_i + K)
        if lhs >= rhs:
            return False, ('violated at peak', n_i)
        margin = rhs.bit_length() - lhs.bit_length()
        if worst is None or margin < worst[1]:
            worst = (n_i, margin)
    return True, worst


print('=== membership in DIV* and H1 (tending horn) ===')
S1 = sched_power(20000, 1, 2)  # a = 1/2 -> theta = 1/3
S2 = sched_power(20000, 2, 3)  # a = 2/3 -> theta = 2/5
S3 = sched_irregular(20000)  # irregular member, a = 1/2 shape
verify_class(S1[:60], 'S1 theta=1/3')
verify_class(S2[:40], 'S2 theta=2/5')
verify_class(S3[:60], 'S3 irregular')

print('=== exact subword complexity of the infinite word ===')
for tag, s in (('S1', S1), ('S3', S3)):
    for K in (12, 20, 30, 40, 60):
        counts, _ = complexity_stable(s, K)
        check(
            f'{tag} p_w({K}) stabilizes over +2/+4/+6 blocks',
            len(set(counts)) == 1,
            f'p={counts[0]}, p/K^2={counts[0] / K**2:.3f}, counts={counts}',
        )

print('=== deep stabilization (a much longer tail adds no new factor) ===')
for tag, s in (('S1', S1), ('S3', S3)):
    for K in (30, 40):
        counts, _ = complexity_stable(s, K, extras=(2, 15, 40))
        check(
            f'{tag} p_w({K}) unchanged after 40 further blocks',
            len(set(counts)) == 1,
            f'counts={counts}',
        )

print('=== the firing certificate (exact integer comparisons) ===')
for tag, s in (('S1', S1), ('S3', S3)):
    w_full, blocks_full = build(s[:1200])
    for K, m_exp in ((40, 4), (60, 18), (80, 32), (100, 46)):
        counts, _ = complexity_stable(s, K)
        p = counts[0]
        check(f'{tag} prefix covers p_w({K})={p}', len(w_full) > p)
        ok, worst = firing_certificate(blocks_full, K, 1 << m_exp, p)
        check(
            f'{tag} collision FIRES at K={K} for every seed M <= 2^{m_exp}',
            ok,
            f'p_w({K})={p}, tightest peak margin={worst}',
        )

print(f'CHECKS={NCHECK} FAILURES={len(FAIL)}')
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)

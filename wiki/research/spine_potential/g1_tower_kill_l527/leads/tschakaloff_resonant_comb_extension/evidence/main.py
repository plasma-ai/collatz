#!/usr/bin/env python3
"""Two-pose probe for the Tschakaloff link-4 transfer gap.

Everything is exact 2-adic arithmetic mod 2^PREC (integers).

Conventions (match derivation.md of tschakaloff_ramp_seed_irrationality):
  nu(w) = -sum_{k: w_k=1} 2^k 3^{-O_{k+1}},  O_N = #ones among w_0..w_{N-1}.
  Word w = prod_{i>=0} 1^{d_i} 0^{g_i}.
  Node identity: nu(w) = -1 - sum_i (2^{g_i}-1) 2^{u_i} 3^{-w_i},
      w_i = sum_{t<=i} d_t,  u_i = w_i + G_i,  G_i = sum_{t<i} g_t.
  T_q(z) = sum_j z^j q^{-j(j-1)/2}.
"""

from __future__ import annotations

from collections.abc import Callable
from math import isqrt

PREC = 2048
M = 1 << PREC
INV3 = pow(3, -1, M)


def r_mod(num: int, den: int) -> int:
    """Return num / den modulo 2^PREC."""
    return num * pow(den, -1, M) % M


def pow23(a2: int, a3: int) -> int:
    """Return 2^a2 * 3^a3 modulo 2^PREC."""
    if a2 >= PREC:
        return 0
    x = pow(2, a2, M)
    if a3 >= 0:
        x = x * pow(3, a3, M) % M
    else:
        x = x * pow(INV3, -a3, M) % M
    return x


def nu_direct(sched: Callable[[int], tuple[int, int]], nblocks: int = 10**9) -> int:
    """Compute nu(w) directly term-by-term modulo 2^PREC."""
    tot = 0
    r = 0
    depth_sum = 0
    i = 0
    while r < PREC and i < nblocks:
        d, g = sched(i)
        for j in range(d):
            k = r + j
            if k >= PREC:
                break
            tot = (tot + pow23(k, -(depth_sum + j + 1))) % M
        r += d + g
        depth_sum += d
        i += 1
    return (-tot) % M


def nodes(
    sched: Callable[[int], tuple[int, int]], upto_v2: int = PREC
) -> list[tuple[int, int, int, int, int]]:
    """Return node tuples (i, d, g, u, w) for sched until u >= upto_v2."""
    out = []
    w = 0
    gap_sum = 0
    i = 0
    while True:
        d, g = sched(i)
        w += d
        u = w + gap_sum
        out.append((i, d, g, u, w))
        if u >= upto_v2:
            break
        gap_sum += g
        i += 1
    return out


def nu_nodes(sched: Callable[[int], tuple[int, int]]) -> int:
    """Compute nu(w) via the node identity modulo 2^PREC."""
    tot = 0
    for _i, _d, g, u, w in nodes(sched):
        tot = (tot + ((1 << g) - 1) * pow23(u, -w)) % M
    return (-1 - tot) % M


def T_val(E: int, z2: int, z3: int) -> int:
    """Evaluate T_q(z) = sum_j z^j q^(-j(j-1)/2) modulo 2^PREC."""
    tot = 0
    j = 0
    while True:
        a2 = z2 * j + E * j * (j - 1) // 2
        a3 = z3 * j - E * j * (j - 1) // 2
        if a2 >= PREC:
            break
        tot = (tot + pow23(a2, a3)) % M
        j += 1
    return tot


def word_prefix(sched: Callable[[int], tuple[int, int]], N: int) -> list[int]:
    """Return the first N letters of the block word defined by sched."""
    w: list[int] = []
    i = 0
    while len(w) < N:
        d, g = sched(i)
        w += [1] * d + [0] * g
        i += 1
    return w[:N]


def positional_report(
    sched: Callable[[int], tuple[int, int]],
    N: int,
    tag: str,
    anchor_class: Callable[[int, int], str] | None = None,
) -> None:
    """Print late pd-anchor depths and monotonicity diagnostics for sched."""
    w = word_prefix(sched, N)
    v = [0] * N
    run = 0
    for k in range(N - 1, -1, -1):
        run = run + 1 if w[k] == 1 else 0
        v[k] = run
    scores = [3 * v[k] - 2 * k for k in range(N)]
    smax = [0] * N
    m = -(10**18)
    for k in range(N - 1, -1, -1):
        m = max(m, scores[k])
        smax[k] = m
    horizon = (N * 7) // 10
    pd = [k for k in range(horizon) if scores[k] == smax[k]]
    anchors = {k for k in range(1, horizon) if w[k] == 1 and w[k - 1] == 0}
    if w[0] == 1:
        anchors.add(0)
    late = [k for k in pd if k in anchors and k > horizon // 2]
    depths = [v[k] for k in late]
    ones = sum(w[:horizon])
    print(f'[{tag}] N={N} horizon={horizon} ones-density={ones / horizon:.4f}')
    print(f'  late pd anchor depths: {depths[:12]}')
    print(
        f'  nondecreasing: '
        f'{all(depths[t] <= depths[t + 1] for t in range(len(depths) - 1))}'
    )
    if anchor_class:
        print(f'  late pd classes: {sorted({anchor_class(k, v[k]) for k in late})}')


# §0 sanity: card's AP ramp a=1,b=2,g=1
sched_ap = lambda i: (2 * i + 2, 1)
if nu_direct(sched_ap) != nu_nodes(sched_ap):
    raise AssertionError('AP ramp nu_direct != nu_nodes')
if nu_direct(sched_ap) != (-r_mod(1, 1) - r_mod(4, 9) * T_val(2, 5, -4)) % M:
    raise AssertionError('AP ramp Tschakaloff identity failed')

# §1 schedule R: p=2 resonant comb (filler 1 / deep 2j+1, g=1)
sched_R = lambda i: (1 if i % 2 == 0 else i, 1)
lhs = nu_direct(sched_R)
if lhs != nu_nodes(sched_R):
    raise AssertionError('schedule R nu_direct != nu_nodes')
for i, _d, _g, u, w in nodes(sched_R)[:14]:
    j = i // 2
    if i % 2 == 0:
        if not (u == j * j + 3 * j + 1 and w == j * j + j + 1):
            raise AssertionError(f'schedule R even node mismatch at i={i}')
    elif not (u == j * j + 5 * j + 3 and w == j * j + 3 * j + 2):
        raise AssertionError(f'schedule R odd node mismatch at i={i}')
Tz1 = T_val(2, 6, -4)
if lhs != (-r_mod(5, 3) - r_mod(56, 27) * Tz1) % M:  # (COMB), one value
    raise AssertionError('schedule R (COMB) identity failed')
if T_val(2, 4, -2) != (1 + r_mod(16, 9) * Tz1) % M:  # q-difference merge
    raise AssertionError('schedule R q-difference merge failed')
if lhs == (-r_mod(5, 3) - r_mod(55, 27) * Tz1) % M:  # mutation control
    raise AssertionError('schedule R mutation control unexpectedly matched')
positional_report(
    sched_R, 4000, 'schedule R', lambda _k, dep: 'deep' if dep > 1 else 'filler'
)


# §2 general comb p=3, a=2, b=3, fillers (2,.,1), gaps (1,2,1)
def sched_C(i: int) -> tuple[int, int]:
    """Return block (d, g) for general p=3 comb schedule."""
    j, e = divmod(i, 3)
    return ([2, 4 * j + 3, 1][e], [1, 2, 1][e])


lhs = nu_direct(sched_C)
if lhs != nu_nodes(sched_C):
    raise AssertionError('comb p=3 nu_direct != nu_nodes')
Tz = T_val(4, 14, -10)
coef = (r_mod(4 * 1024, 9 * 729) + r_mod(192, 243) + r_mod(512, 729)) % M
if lhs != (-(1 + r_mod(4, 9)) - coef * Tz) % M:
    raise AssertionError('comb p=3 Tschakaloff identity failed')
positional_report(
    sched_C, 6000, 'comb p=3', lambda _k, dep: 'deep' if dep > 2 else 'filler'
)

# §3 pose 1: geometric ray c=3/2 and Fibonacci ray
_ds = [4]
while len(_ds) < 60:
    _ds.append((3 * _ds[-1] + 1) // 2)
sched_G = lambda i: (_ds[i], 1)
if nu_direct(sched_G) != nu_nodes(sched_G):  # regrouping half survives
    raise AssertionError('geometric ray nu_direct != nu_nodes')
nd = nodes(sched_G, upto_v2=6000)
ror = [nd[t + 1][3] - 2 * nd[t][3] + nd[t - 1][3] for t in range(1, 9)]
print('c-ray ratio-of-ratios v2 exponents:', ror)  # 3,5,7,11,16,24,36,54
_fib = [2, 3]
while len(_fib) < 60:
    _fib.append(_fib[-1] + _fib[-2])
sched_F = lambda i: (_fib[i], 1)
if nu_direct(sched_F) != nu_nodes(sched_F):
    raise AssertionError('Fibonacci ray nu_direct != nu_nodes')
positional_report(sched_G, 4000, 'geometric ray')
positional_report(sched_F, 4000, 'fibonacci ray')

# §4 pose 2: d_i=2i+1 (AP), g_i=isqrt(i)+1 (unbounded)
sched_X = lambda i: (2 * i + 1, isqrt(i) + 1)
if nu_direct(sched_X) != nu_nodes(sched_X):
    raise AssertionError('unbounded-gap family nu_direct != nu_nodes')
positional_report(sched_X, 6000, 'unbounded-gap family')
# primitive primes: 2^5-1=31, 2^7-1=127, 2^13-1=8191, ... support escape


# §5 non-resonant two-slope: d_{2j}=2j+1, d_{2j+1}=4j+1, g=1
def sched_N(i: int) -> tuple[int, int]:
    """Return block (d, g) for non-resonant two-slope schedule."""
    j, e = divmod(i, 2)
    return (2 * j + 1 if e == 0 else 4 * j + 1, 1)


lhs = nu_direct(sched_N)
if lhs != nu_nodes(sched_N):
    raise AssertionError('non-resonant two-slope nu_direct != nu_nodes')
# tracks: exact (3/2)^6 ladders, z0 = 2^6 3^-4, z1 = 2^10 3^-8,
# z1/z0 = (2/3)^4 = Q'^(-2/3): no integer k -> no merge; two-value form:
two = (-1 - r_mod(2, 3) * T_val(6, 6, -4) - r_mod(8, 9) * T_val(6, 10, -8)) % M
if lhs != two:
    raise AssertionError('non-resonant two-slope identity failed')


# §6 corpus witness W shape (deep 2k+3 / shallow 1, g=1): deep-first comb
def sched_W(i: int) -> tuple[int, int]:
    """Return block (d, g) for deep-first witness W shape."""
    j, e = divmod(i, 2)
    return (2 * j + 3 if e == 0 else 1, 1)


lhs = nu_direct(sched_W)
if lhs != nu_nodes(sched_W):
    raise AssertionError('witness W shape nu_direct != nu_nodes')
if lhs != (-1 - (r_mod(8, 27) + r_mod(32, 81)) * T_val(2, 8, -6)) % M:
    raise AssertionError('witness W shape identity failed')
positional_report(
    sched_W, 4000, 'witness W shape', lambda _k, dep: 'deep' if dep > 1 else 'filler'
)
print('ALL CHECKS PASSED')

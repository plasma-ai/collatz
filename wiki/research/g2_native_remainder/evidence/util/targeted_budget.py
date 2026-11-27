"""Target HB at low-one output prefixes, then minimize the literal source.

All arithmetic used for witnesses is exact. Prefix scores are heuristics only.
The meet-in-the-middle extension exhausts all suffixes of each selected prefix.
This is an author search, not an infinite-orbit test.
"""

from __future__ import annotations

import bisect
import heapq
import math

from .obligations import require

MAC = ('1101110', '1110110')


def step(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def candidates(max_depth, keep):
    powers = [3**j for j in range(7 * max_depth + 1)]
    inverse = [pow(3 ** (5 * n), -1, 128) for n in range(max_depth + 1)]
    heap = []
    serial = 0
    nodes = 0
    stack = [(1, 92, 176, 0, 8, 0, 0), (1, 40, 77, 1, 3, 0, 0)]
    while stack:
        N, r, end, code, out, ones, zeros = stack.pop()
        nodes += 1
        if N == max_depth:
            continue
        for bit, residue, deposit in ((0, 92, 172), (1, 40, 136)):
            h = (residue - end) * inverse[N] % 128
            nr = r + (h << 7 * N)
            ne = (243 * (end + powers[5 * N] * h) + deposit) // 128
            no = out + 13 * h * powers[ones]
            no_ones, no_zeros = (ones, zeros)
            nc = code | bit << N
            best = None
            for v in range(7 * (N - 1), 7 * N):
                if no % 2:
                    k = no_zeros
                    target = max(N + 1, k // 2 + 2)
                    phase = 18 if k % 2 == 0 else 15
                    score = 2 * (21 * k + phase - 7 * v) - 7 * (6 * target + N + 1)
                    row = (score, N + 1, nc, k, v, target)
                    if best is None or row[0] > best[0]:
                        best = row
                    no_zeros += 1
                else:
                    no_ones += 1
                no = step(no)
            if best is not None:
                serial += 1
                item = (best[0], serial, best)
                if len(heap) < keep:
                    heapq.heappush(heap, item)
                elif item[0] > heap[0][0]:
                    heapq.heapreplace(heap, item)
            stack.append((N + 1, nr, ne, nc, no, no_ones, no_zeros))
    rows = [item[2] for item in sorted(heap, reverse=True)]
    return dict(nodes=nodes, rows=rows)


def subsets(coeffs, modulus):
    out = [(0, 0)]
    for j, c in enumerate(coeffs):
        out += [((x + c) % modulus, m | 1 << j) for x, m in out]
    return sorted(out)


def beam_candidates(max_depth, width, keep):
    """Long-prefix first test. Beam selection is explicitly non-exhaustive."""
    powers = [3**j for j in range(7 * max_depth + 1)]
    states = [(92, 176, 0, 8, 0, 0), (40, 77, 1, 3, 0, 0)]
    best = []
    serial = 0
    nodes = 2
    for N in range(1, max_depth):
        inv = pow(3 ** (5 * N), -1, 128)
        new = []
        for r, end, code, out, ones, zeros in states:
            for bit, residue, deposit in ((0, 92, 172), (1, 40, 136)):
                h = (residue - end) * inv % 128
                nr = r + (h << 7 * N)
                ne = (243 * (end + powers[5 * N] * h) + deposit) // 128
                no = out + 13 * h * powers[ones]
                nc = code | bit << N
                no_ones, no_zeros = (ones, zeros)
                row = None
                for v in range(7 * (N - 1), 7 * N):
                    if no % 2:
                        k = no_zeros
                        target = max(N + 1, k // 2 + 2)
                        phase = 18 if k % 2 == 0 else 15
                        score = 2 * (21 * k + phase - 7 * v) - 7 * (6 * target + N + 1)
                        rr = (score, N + 1, nc, k, v, target)
                        if row is None or rr[0] > row[0]:
                            row = rr
                        no_zeros += 1
                    else:
                        no_ones += 1
                    no = step(no)
                merit = 3 * no_zeros - 14 * N - (N + 1)
                new.append((merit, (nr, ne, nc, no, no_ones, no_zeros)))
                if row is not None and N + 1 >= 15:
                    serial += 1
                    item = (row[0], serial, row)
                    if len(best) < keep:
                        heapq.heappush(best, item)
                    elif item[0] > best[0][0]:
                        heapq.heapreplace(best, item)
        nodes += len(new)
        states = [s for _, s in heapq.nlargest(width, new)]
        print(
            'depth',
            N + 1,
            'states',
            len(states),
            'best merit',
            max((x[0] for x in new)),
            flush=True,
        )
    return dict(
        nodes=nodes,
        scope='non-exhaustive beam',
        rows=[x[2] for x in sorted(best, reverse=True)],
    )


def extend(L, code, N):
    modulus = 1 << 7 * N
    inv = pow(243, -1, modulus)
    b = inv
    weights = []
    for j in range(N):
        weights.append(b)
        b = b * 128 * inv % modulus
    base = (
        -172 * sum(weights) + 36 * sum((weights[j] for j in range(L) if code >> j & 1))
    ) % modulus
    free = [36 * w % modulus for w in weights[L:]]
    cut = len(free) // 2
    aa = subsets(free[:cut], modulus)
    bb = subsets(free[cut:], modulus)
    bv = [x for x, _ in bb]
    best = None
    for a, am in aa:
        pos = bisect.bisect_left(bv, (-base - a) % modulus)
        if pos == len(bb):
            pos = 0
        b, bm = bb[pos]
        r = (base + a + b) % modulus
        if best is None or r < best[0]:
            best = (r, am | bm << cut)
    r, mask = best
    full_code = code | mask << L
    bits = [full_code >> j & 1 for j in range(N)]
    return (r, bits)


def verify(r, bits):
    N = len(bits)
    R = (13 * r - (172 - 36 * bits[0])) // 128
    require(
        128 * R == 13 * r - (172 - 36 * bits[0]),
        '128 * R == 13 * r - (172 - 36 * bits[0])',
    )
    require(2 <= R < r < 1 << 7 * N, '2 <= R < r < 1 << 7 * N')
    z = r
    word = ''.join((MAC[b] for b in bits))
    for e in word:
        require(int(z % 2 == 0) == int(e), 'int(z % 2 == 0) == int(e)')
        z = step(z)
    U = [i for i, e in enumerate(word[: 7 * (N - 1)]) if e == '0']
    V = []
    z = R
    outword = ''
    for v in range(7 * (N - 1)):
        outword += '0' if z % 2 else '1'
        if z % 2:
            V.append(v)
        z = step(z)
    k = max(range(min(len(U), len(V))), key=lambda j: abs(7 * V[j] - 6 * U[j]))
    debt = abs(7 * V[k] - 6 * U[k])
    failure = 1 << 2 * debt > r**7
    return dict(
        N=N,
        bits=''.join(map(str, bits)),
        r=r,
        R=R,
        k=k,
        U=U[k],
        V=V[k],
        debt_numerator=debt,
        log2_ratio=2 * debt - 7 * math.log2(r),
        failure=failure,
        output_word=outword,
    )

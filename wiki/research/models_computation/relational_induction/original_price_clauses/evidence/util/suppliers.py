"""Exact native clauses and finite checks; all obligations survive Python -O."""

from .common import require, affine, crt_native, follow, V, B, PBAD, v3, step
from collections import defaultdict
from functools import lru_cache


@lru_cache(None)
def peak(price):
    """Maximum full initial odd-run endpoint over odd 0<m<price."""
    require(price >= 2, 'price >= 2')
    best = 0
    for a in range(1, price.bit_length()):
        w = price >> a
        if w % 2 == 0:
            w -= 1
        if w > 0:
            best = max(best, 3**a * w - 1)
    return best


def suppliers(x, price, blocks=2):
    """All odd m<price having a path to x with at most two O blocks.

    The actual native word for each m is returned. A terminal E run may
    have length zero; the internal E run must be nonempty. Even suppliers
    add no leaf for x>=price, since their initial halvings reach a smaller
    odd supplier first. Paths with no O are dealt with by descent.
    """
    require(
        x >= price >= 2 and blocks in (1, 2), 'x >= price >= 2 and blocks in (1, 2)'
    )
    out = {}
    p1 = peak(price)
    second_price = p1 // 2 + 1
    p2 = max(p1, peak(second_price)) if blocks == 2 else p1
    if x > p2:
        return out
    amax = price.bit_length() - 1
    cmax = second_price.bit_length() - 1
    f = 0
    z = x
    while z <= p2:
        order = v3(z + 1)
        if z <= p1:
            for c in range(1, min(order, amax) + 1):
                m = 2**c * (z + 1) // 3**c - 1
                if 0 < m < price:
                    out[m] = 'O' * c + 'E' * f
        if blocks == 2:
            for c in range(1, min(order, cmax) + 1):
                u = 2**c * (z + 1) // 3**c - 1
                if not 0 < u < second_price:
                    continue
                e, v = (1, 2 * u)
                while v <= p1:
                    for a in range(1, min(v3(v + 1), amax) + 1):
                        m = 2**a * (v + 1) // 3**a - 1
                        if 0 < m < price:
                            out[m] = 'O' * a + 'E' * e + 'O' * c + 'E' * f
                    e += 1
                    v *= 2
        f += 1
        z *= 2
    for m, word in out.items():
        require(m & 1 and follow(m, word) == x, 'm & 1 and follow(m, word) == x')
    return out


def recursive_supplier(x, price, blocks, cap=2000000):
    """Complete bounded-block existence search, or an explicit work cap.

    An inner target is the odd start of the next block, so its incoming
    even run is required nonempty. Every size bound comes from price.
    """
    peaks = [price - 1]
    starts = [None]
    for r in range(1, blocks + 1):
        starts.append(price if r == 1 else max(price, peaks[-1] // 2 + 1))
        peaks.append(max(peaks[-1], peak(starts[-1])))
    stats = dict(nodes=0, candidates=0)

    @lru_cache(None)
    def visit(y, r, fmin):
        stats['nodes'] += 1
        if stats['nodes'] > cap:
            raise RuntimeError('explicit work cap; no exhaustion claim')
        if y > peaks[r]:
            return None
        z, f = (y << fmin, fmin)
        while z <= peaks[r]:
            for c in range(1, min(v3(z + 1), starts[r].bit_length() - 1) + 1):
                u = (z + 1 << c) // 3**c - 1
                if not 0 < u < starts[r]:
                    continue
                stats['candidates'] += 1
                tail = 'O' * c + 'E' * f
                if u < price:
                    return (u, tail)
                if r > 1:
                    previous = visit(u, r - 1, 1)
                    if previous:
                        return (previous[0], previous[1] + tail)
            f += 1
            z <<= 1
        return None

    result = visit(x, blocks, 0)
    if result:
        m, word = result
        require(
            0 < m < price and follow(m, word) == x,
            '0 < m < price and follow(m, word) == x',
        )
        require(
            sum(
                (
                    ch == 'O' and (i == 0 or word[i - 1] == 'E')
                    for i, ch in enumerate(word)
                )
            )
            <= blocks,
            "sum((ch == 'O' and (i == 0 or word[i - 1] == 'E') for i, ch in enumerate(word))) <= blocks",
        )
    return (result, stats)


def validate(limit):
    cases = 0
    for price in range(2, limit + 1):
        expect = defaultdict(set)
        first_peaks = []
        for m in range(1, price, 2):
            x, prev, runs = (m, 'E', 0)
            initial_peak = m
            while True:
                bit = 'O' if x & 1 else 'E'
                if bit == 'O' and prev == 'E':
                    runs += 1
                if runs > 2:
                    break
                x = step(x)
                if runs == 1 and bit == 'O':
                    initial_peak = x
                if x >= price:
                    expect[x].add(m)
                prev = bit
            first_peaks.append(initial_peak)
        require(peak(price) == max(first_peaks), 'peak(price) == max(first_peaks)')
        bound = max(peak(price), peak(peak(price) // 2 + 1))
        require(max(expect, default=0) <= bound, 'max(expect, default=0) <= bound')
        for x in range(price, bound + 1):
            got = set(suppliers(x, price))
            require(got == expect[x], 'got == expect[x]')
            recursive, _ = recursive_supplier(x, price, 2)
            require(bool(recursive) == bool(got), 'bool(recursive) == bool(got)')
            cases += 1
    mersenne = []
    for L in range(4, 41, 2):
        n, h, z = (2**L - 1, 2 ** (L - 1) - 1, (3**L - 1) // 4)
        got = suppliers(z, n)
        require(h in got, 'h in got')
        if L >= 6:
            require(not suppliers(z, n, 1), 'not suppliers(z, n, 1)')
        mersenne.append(dict(L=L, n=n, h=h, z=z, word=got[h]))
    return dict(complete_price_limit=limit, endpoint_checks=cases, mersenne=mersenne)


def fixture(r, t, s, b):
    prefix = 'OOE' + V * r + B * (7 * t) + PBAD
    cyc = ('OEO' * ((b + 2) // 3))[:b]
    wrong = 'E' if 'OEO'[b % 3] == 'O' else 'O'
    n = crt_native(prefix + 'O' * s + 'EO' + cyc + wrong)
    k = follow(n, prefix)
    w = (k + 1) // 2**s
    require(
        k + 1 == 2**s * w and w & 1 and (k % 9 == 2),
        'k + 1 == 2 ** s * w and w & 1 and (k % 9 == 2)',
    )
    u = (3 ** (s - 1) * w - 1) // 4
    require(u % 3 == 2 and v3(u + 1) == 1, 'u % 3 == 2 and v3(u + 1) == 1')
    require(
        (u + 1) % 2**b == 0 and (u + 1) // 2**b & 1,
        '(u + 1) % 2 ** b == 0 and (u + 1) // 2 ** b & 1',
    )
    require(
        follow(k, 'O' * s + 'EO') == 9 * u + 2, "follow(k, 'O' * s + 'EO') == 9 * u + 2"
    )
    old_head = (8 * n + 27) // 9
    require(
        0 < old_head < n and 9 * old_head == 8 * n + 27,
        '0 < old_head < n and 9 * old_head == 8 * n + 27',
    )
    top_head = n - 2 ** (n.bit_length() - 1)
    x, y, odd = (n, top_head, 0)
    hard = True
    for _ in range(n.bit_length() - 1):
        require(x & 1 == y & 1, 'x & 1 == y & 1')
        odd += x & 1
        x, y = (step(x), step(y))
        hard &= x >= n
    require(x - y == 3**odd, 'x - y == 3 ** odd')
    head_values = [top_head]
    while head_values[-1] not in (1, 2) and len(head_values) <= 200000:
        head_values.append(step(head_values[-1]))
    require(head_values[-1] in (1, 2), 'head_values[-1] in (1, 2)')
    rows = []
    x = 9 * u + 2
    clocks = sorted({0, 1, 2, b // 3 * 3, b})
    for i in range(b + 1):
        if i in clocks:
            found = suppliers(x, n)
            smallest = min(found, default=None)
            row = dict(
                clock=i,
                x=str(x),
                paid_heads=len(found),
                smallest=str(smallest) if smallest else None,
                word=found.get(smallest),
            )
            rows.append(row)
        if i < b:
            x = follow(x, 'OEO'[i % 3])
    return dict(
        r=r,
        t=t,
        s=s,
        b=b,
        n=str(n),
        k=str(k),
        u=str(u),
        original_bits=n.bit_length(),
        top_head=str(top_head),
        top_head_clock=len(head_values) - 1,
        hard=hard,
        phases=rows,
    )

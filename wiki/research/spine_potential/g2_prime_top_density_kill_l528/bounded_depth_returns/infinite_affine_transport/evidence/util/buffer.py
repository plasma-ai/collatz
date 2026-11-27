"""Complete finite zero buffers and exact eventual-cycle certificates. Caps are reported."""

from collections import deque

from .arithmetic import T
from .checks import require


def orbit(n, q=3, c=1, cap=10000):
    vals, seen, bits = [], {}, []
    x = n
    for t in range(cap):
        if x in seen:
            return vals, bits, seen[x]
        seen[x] = t
        vals.append(x)
        bits.append(x & 1)
        x = T(x, q, c)
    return vals, bits, None


def tape(bits, entry, count):
    require(entry is not None, 'buffer invariant at source line 30')
    return (
        bits[:count]
        if count <= len(bits)
        else bits
        + [
            bits[entry + (t - entry) % (len(bits) - entry)]
            for t in range(len(bits), count)
        ]
    )


def zero_radius(n, m, q=3, c=1):
    """Complete radius with index shift zero, for equal zero-density tails.

    Once the same number of zeros in the respective periods has passed,
    the difference sequence of corresponding zero locations repeats.
    """
    vx, bx, ex = orbit(n, q, c)
    vy, by, ey = orbit(m, q, c)
    if ex is None or ey is None:
        return None
    hx, hy = len(bx) - ex, len(by) - ey
    zx, zy = bx[ex:].count(0), by[ey:].count(0)
    if zx * hy != zy * hx or not zx:
        return {'radius': None, 'reason': 'unequal periodic zero densities'}
    # Using zx*zy zero indices advances whole periods in each tail.
    count = max(bx[:ex].count(0), by[:ey].count(0)) + 2 * zx * zy + 4
    H = max(len(bx), len(by)) + (count + 2) * max(hx, hy)
    ax = [t for t, e in enumerate(tape(bx, ex, H)) if not e][:count]
    ay = [t for t, e in enumerate(tape(by, ey, H)) if not e][:count]
    require(len(ax) == len(ay) == count, 'buffer invariant at source line 55')
    ds = [b - a for a, b in zip(ax, ay)]
    period = zx * zy
    require(
        ds[-period:] == ds[-2 * period : -period], 'buffer invariant at source line 58'
    )
    merger = next(
        (
            t
            for t in range(max(len(vx), len(vy)) + hx * hy)
            if (vx[t] if t < len(vx) else vx[ex + (t - ex) % hx])
            == (vy[t] if t < len(vy) else vy[ey + (t - ey) % hy])
        ),
        None,
    )
    return {
        'radius': max(map(abs, ds)),
        'signed_range': [min(ds), max(ds)],
        'witness_zero': max(range(count), key=lambda j: abs(ds[j])),
        'first_zero_pair': [ax[0], ay[0]],
        'source_entry': ex,
        'output_entry': ey,
        'synchronous_merger': merger,
    }


def first_violation(n, m, R, H=3000, q=3, c=1):
    """Queue rule: the kth source/output zero must arrive within R steps.

    Failure happens when an unmatched oldest zero has age R and no
    matching zero occurs at that clock. Prefix cutoff is labelled.
    """
    x, y = n, m
    xs, ys = deque(), deque()
    for t in range(H):
        if x % 2 == 0:
            xs.append(t)
        if y % 2 == 0:
            ys.append(t)
        while xs and ys:
            a, b = xs.popleft(), ys.popleft()
            if abs(a - b) > R:
                return {'clock': t, 'pair': [a, b], 'kind': 'late_zero'}
        if xs and t - xs[0] >= R:
            return {'clock': t, 'unmatched_source_zero': xs[0], 'kind': 'deadline'}
        if ys and t - ys[0] >= R:
            return {'clock': t, 'unmatched_output_zero': ys[0], 'kind': 'deadline'}
        x, y = T(x, q, c), T(y, q, c)
    return {'clock': H, 'kind': 'prefix_only'}


def full_buffer_bank(n, R, node_cap=500000):
    """Exhaust every original m<n whose first log2(n) output bits fit.

    Output zero j can only occupy [input_zero_j-R,input_zero_j+R].
    At this precision there is no unpaid higher binary digit to choose.
    """
    cut = n.bit_length()
    x = n
    zeros = []
    for t in range(cut + 2 * R + 2):
        if x % 2 == 0:
            zeros.append(t)
        x = T(x)
    # If no next zero has yet been seen, its earliest possible location
    # is beyond the look-ahead horizon, which suffices for this precision.
    zeros += [cut + 2 * R + 2 + j for j in range(cut + R + 2)]
    stack = [(0, 0, 0, 1, 1, 0)]
    visited = 0
    candidates = []
    while stack:
        t, r, z, a, mod, j = stack.pop()
        visited += 1
        if visited > node_cap:
            return {'n': n, 'R': R, 'complete': False, 'visited': visited}
        if t == cut:
            if r > 0:
                candidates.append(r)
            continue
        for bit in (0, 1):
            if bit == 0 and not (zeros[j] - R <= t <= zeros[j] + R):
                continue
            if bit == 1 and t >= zeros[j] + R:
                continue
            digit = bit ^ (z & 1)
            rr = r + digit * mod
            if rr >= n:
                continue
            zz = z + digit * a
            stack.append((t + 1, rr, T(zz), a * 3**bit, mod * 2, j + (bit == 0)))
    require(
        len(candidates) == len(set(candidates)), 'buffer invariant at source line 123'
    )
    failures = [(first_violation(n, m, R), m) for m in sorted(candidates)]
    survivors = [m for ret, m in failures if ret['kind'] == 'prefix_only']
    # Only orbit-cycle certificates allow a finite survivor to be called
    # an infinite successful path.
    certified = []
    for m in survivors:
        cert = zero_radius(n, m)
        require(
            cert is not None and cert['radius'] <= R,
            'buffer invariant at source line 131',
        )
        certified.append({'m': m, **cert})
    best = max(failures, key=lambda a: a[0]['clock'], default=None)
    return {
        'n': n,
        'R': R,
        'complete': True,
        'visited': visited,
        'candidates': len(candidates),
        'infinite_certified_count': len(certified),
        'infinite_certified_first': certified[:5],
        'latest_failure': best if not survivors else None,
    }


def run_slide(n, m, R, H=2000):
    """Disjoint variable slides 1^a0 <-> 01^a, 1<=a<=R.

    This is a strict subgrammar of the full buffer. b stays positive.
    The actual input fixes the branch; no choice of a new output is made.
    """
    x, y, b, t = n, m, n - m, 0
    histories = []
    while t < H:
        require(0 < b == x - y, 'buffer invariant at source line 149')
        if b % 2 == 0:
            bit = x & 1
            x, y = T(x), T(y)
            b = 3**bit * b // 2
            t += 1
            continue
        if x & 1:
            a = (x + 1 & -(x + 1)).bit_length() - 1
            if a > R or (b - 1) % (1 << (a + 1)) != (1 << a):
                return t, histories, [x, y, b], 'source_guard'
            bb = (3**a * (b - 1) + (1 << a)) // (1 << (a + 1))
            xx, yy = x, y
            sx, sy = [], []
            for _ in range(a + 1):
                sx.append(xx & 1)
                sy.append(yy & 1)
                xx, yy = T(xx), T(yy)
            require(
                sx == [1] * a + [0] and sy == [0] + [1] * a,
                'buffer invariant at source line 165',
            )
        else:
            a = (b + 1 & -(b + 1)).bit_length() - 1
            if a > R or x % (1 << (a + 1)) != (1 << (a + 1)) - 2:
                return t, histories, [x, y, b], 'source_guard'
            bb = (3**a * (b + 1) - (1 << a)) // (1 << (a + 1))
            xx, yy = x, y
            sx, sy = [], []
            for _ in range(a + 1):
                sx.append(xx & 1)
                sy.append(yy & 1)
                xx, yy = T(xx), T(yy)
            require(
                sx == [0] + [1] * a and sy == [1] * a + [0],
                'buffer invariant at source line 175',
            )
        histories.append([t, a, 'delay' if x & 1 else 'advance'])
        x, y, b = xx, yy, bb
        require(b == x - y, 'buffer invariant at source line 178')
        t += a + 1
    return t, histories, None, 'prefix_only'


def collect():
    small = []
    for n in (5, 27, 31, 255, 703, 871, 1023):
        best = min(
            ((zero_radius(n, m)['radius'], m, zero_radius(n, m)) for m in range(1, n)),
            key=lambda z: z[0],
        )
        small.append(
            {'n': n, 'least_radius': best[0], 'm': best[1], 'certificate': best[2]}
        )
    banks = []
    for n in (31, 703, 1023, 2368882799):
        for R in (1, 2, 3):
            banks.append(full_buffer_bank(n, R))
    slides = []
    for n in (27, 31, 255, 703, 1023):
        for R in (1, 2, 4, 8):
            best = max(
                ((run_slide(n, m, R), m) for m in range(1, n)), key=lambda z: z[0][0]
            )
            slides.append(
                {
                    'n': n,
                    'R': R,
                    'best_m': best[1],
                    'steps': best[0][0],
                    'slides': best[0][1],
                    'failure': best[0][2],
                    'kind': best[0][3],
                }
            )
    controls = [
        {'q': q, 'c': c, 'n': n, 'm': m, 'match': zero_radius(n, m, q, c)}
        for q, c, n, m in ((3, 1, 2, 1), (3, -1, 10, 5), (5, 1, 26, 13), (5, 1, 17, 13))
    ]
    out = {
        'least_full_radii': small,
        'complete_banks': banks,
        'slides': slides,
        'controls': controls,
    }
    return out

"""Verify the entire preceding height box without running an optimizer."""
from math import isqrt
from exact import require


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def certified(row):
    cert = row['certificate']
    v, w = [list(map(int, x)) for x in cert['reduced_basis']]
    cv, cw = cert['unimodular_rows']
    dd = cv[0] * cw[1] - cv[1] * cw[0]
    require(abs(dd) == 1, 'basis unimodularity')
    H = int(row['minimum'])
    candidate = list(map(int, row['vector']))
    co = list(map(int, row['coordinates']))
    i = (co[0] * cw[1] - co[1] * cw[0]) // dd
    j = (co[1] * cv[0] - co[0] * cv[1]) // dd
    require([i * a + j * b for a, b in zip(v, w)] == candidate, 'candidate membership')
    require(max(map(abs, candidate)) == H and candidate[1] % 3 != 0, 'candidate guard/height')
    require(dot(v, v) <= dot(w, w) and 2 * abs(dot(v, w)) <= dot(v, v), 'reduced basis')
    delta = v[0] * w[1] - v[1] * w[0]
    h = H - 1
    bound = isqrt(2 * h * h * dot(v, v) // (delta * delta))
    require(bound == cert['preceding_jbound'], 'exhaustive coefficient bound')
    intervals = []
    for j in range(-bound, bound + 1):
        lower = upper = None
        empty = False
        for a, b in zip(v, w):
            if a == 0:
                if abs(j * b) > h:
                    empty = True
                continue
            if a < 0:
                a, b = (-a, -b)
            lo = -((h + j * b) // a)
            hi = (h - j * b) // a
            lower = lo if lower is None else max(lower, lo)
            upper = hi if upper is None else min(upper, hi)
        if empty or lower > upper:
            intervals.append([j, None])
            continue
        intervals.append([j, [lower, upper]])
        for residue in range(3):
            first = lower + (residue - lower) % 3
            if first <= upper:
                require((first * v[1] + j * w[1]) % 3 == 0, 'smaller guarded vector')
    require(intervals == cert['preceding_intervals'], 'interval certificate')
    if 'odd_lift_multiplier' in row:
        m = int(row['odd_lift_multiplier'])
        c = list(map(int, row['original_image_coordinates']))
        base = [list(map(int, r)) for r in row['original_image_basis']]
        require(m > 0 and m % 2 == 1, 'positive odd lift')
        require([c[0] * base[0][k] + c[1] * base[1][k] for k in (0, 1)] == [m * x for x in candidate], 'lift in original image')

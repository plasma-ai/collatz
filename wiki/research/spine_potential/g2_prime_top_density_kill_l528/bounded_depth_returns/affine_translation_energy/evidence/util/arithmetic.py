"""Exact full-window P5 sets and their integer translation energies."""

from collections import Counter


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def valuation(z):
    return (z & -z).bit_length() - 1


def targets(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return b + 1, k


def future_set(b):
    lo, hi = 2**b, 2 ** (b + 1)
    target, _ = targets(b)
    stack = [(0, 0, 0)]
    found = set()
    leaves = 0
    while stack:
        time, odds, carry = stack.pop()
        if time >= target:
            for end_depth in (2, 3):
                modulus = 2 ** (time + end_depth + 1)
                residue = ((2 ** (time + end_depth) - carry)
                           * pow(3**odds, -1, modulus)) % modulus
                z = residue + ((lo - residue + modulus - 1) // modulus) * modulus
                leaves += 1
                if z < hi:
                    require(z not in found, 'distinct future cylinders')
                    found.add(z)
            continue
        for depth in (2, 3):
            stack.append((time + depth + 1, odds + depth,
                          3**depth * carry + 2 ** (time + depth)))
    return found, leaves


def past_set(b):
    lo, hi = 2**b, 2 ** (b + 1)
    _, target = targets(b)
    stack = [(0, 0, 0)]
    raw = Counter()
    leaves = 0
    while stack:
        time, odds, carry = stack.pop()
        if odds >= target:
            modulus = 3**odds
            residue = carry * pow(2**time, -1, modulus) % modulus
            positive_lo = (carry + 4 * modulus + 2**time - 1) // 2**time
            lower = max(lo, positive_lo)
            z = residue + ((lower - residue + modulus - 1) // modulus) * modulus
            leaves += 1
            if z < hi:
                raw[z] += 1
            continue
        for depth in (2, 3):
            stack.append((time + depth + 1, odds + depth,
                          2 ** (depth + 1) * carry + 2**depth * 3**odds))
    return {z for z in raw if valuation(z) in (2, 3)}, raw, leaves


def direct_future(z, target):
    t = 0
    while t < target:
        d = valuation(z)
        if d not in (2, 3):
            return False
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        t += d + 1
    return valuation(z) in (2, 3)


def direct_past(z, target):
    if target <= 0:
        return True
    for d in (3, 2):
        if (2 * z - 1) % 3**d == 0:
            u = 2**d * ((2 * z - 1) // 3**d)
            if u >= 4 and direct_past(u, target - d):
                return True
    return False


def energy(a, p):
    diff = Counter(x - y for x in a for y in p)
    diag = len(a) * len(p)
    total = sum(n * n for n in diff.values())
    require(total >= diag, 'diagonal retained')
    return diff, {'pairs': diag, 'energy': total, 'offdiag': total - diag,
                  'max_translation_hits': max(diff.values(), default=0),
                  'collision_translations': sorted((t, n) for t, n in diff.items() if n > 1)}


def band_correlation(b, h):
    """Number of z with z and z-h in the depth-{2,3} band."""
    lo, hi = max(2**b, 2**b + h), min(2 ** (b + 1), 2 ** (b + 1) + h)
    if lo >= hi:
        return 0
    total = 0
    for residue in (4, 8, 12):
        if (residue - h) % 16 in (4, 8, 12):
            first = residue + ((lo - residue + 15) // 16) * 16
            total += max(0, (hi - 1 - first) // 16 + 1)
    return total


def relaxed_energy(b, a):
    return sum(band_correlation(b, x - y) for x in a for y in a)

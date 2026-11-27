"""Complete first-exit partition, with all three valuation remainders retained."""
from .common import require
from .progression_return import val, end

def split(u):
    k = val(u + 1, 2)
    q, s = divmod(k, 3)
    z = u + 1 >> k
    X = 3 ** (2 * q + 2) * (1 << s) * z - 7
    Y = 3 ** (3 * q) * (1 << s) * z - 1
    require(end(9 * u + 2, 'OEO' * q) == X, "end(9 * u + 2, 'OEO' * q) == X")
    require(end(u, 'O' * (3 * q)) == Y, "end(u, 'O' * (3 * q)) == Y")
    if s == 0:
        e = val(X, 2)
        W = 'E' * e
        require(e >= 1 and end(X, W) % 2 == 1, 'e >= 1 and end(X, W) % 2 == 1')
    elif s == 1:
        e = 1 + val(3 ** (2 * q + 1) * z - 1, 2)
        W = 'O' * e
        require(e >= 2 and val(X + 1, 2) == e and (end(X, W) % 2 == 0), 'e >= 2 and val(X + 1, 2) == e and (end(X, W) % 2 == 0)')
    else:
        e = 1 + val(3 ** (2 * q + 3) * z - 5, 2)
        W = 'O' + 'E' * e
        require(e >= 2 and end(X, 'O') % 4 == 0 and (end(X, W) % 2 == 1), "e >= 2 and end(X, 'O') % 4 == 0 and (end(X, W) % 2 == 1)")
    return {'u': u, 'k': k, 'q': q, 's': s, 'z': z, 'source': X, 'head': Y, 'exit': W}

def main():
    counts = {}
    sample = {}
    for u in range(1, 16385):
        r = split(u)
        key = r['s']
        counts[key] = counts.get(key, 0) + 1
        sample.setdefault(key, r)
    deep = []
    for q in (2, 10, 50):
        for s in (0, 1, 2):
            r = split((3 << 3 * q + s) - 1)
            deep.append({'q': q, 's': s, 'exit': r['exit'], 'source_bits': r['source'].bit_length()})
    return {'checked': 16384, 'remainders': counts, 'examples': sample, 'deep': deep}

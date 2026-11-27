"""Exact native gap arithmetic and a bounded ternary-cylinder search."""

from itertools import product


def require(condition, message='exact arithmetic condition failed'):
    if not condition:
        raise ValueError(message)


def standard():
    out = ['A']
    old, current = 'B', 'A'
    for i, a in enumerate([1, 1, 2, 2, 3, 1, 5, 2, 23], 1):
        word = 'A'*(a-1)+'B' if i == 1 else current*a+old
        out.append(word)
        old, current = current, word
    return out


def trace(word, x):
    result = [x]
    for c in word:
        if c == 'A':
            if x % 3:
                return result
            x = 2*x//3
        elif c == 'B':
            x = (4*x+1)//3
        else:
            raise ValueError('unknown letter')
        result.append(x)
    return result


def replay(word, x):
    result = trace(word, x)
    require(len(result) == len(word)+1, (word, x, 'failed guard'))
    return result


def passes(word, x):
    return len(trace(word, x)) == len(word)+1


def classes(word, mode='g'):
    require(mode == 'g', 'only the guarded gap maps are represented')
    rows = [(0, 0)]
    p = q = 1
    for c in word:
        out = []
        for r, v in rows:
            for t in range(3):
                rr, vv = r+q*t, v+p*t
                if c == 'B' or vv % 3 == 0:
                    out.append((rr, 2*vv//3 if c == 'A' else (4*vv+1)//3))
        rows = out
        p *= 2 if c == 'A' else 4
        q *= 3
    require(len(rows) == 3**word.count('B'))
    require(len({r for r, v in rows}) == len(rows))
    require(len({v for r, v in rows}) == len(rows))
    require(all(0 <= r < q and 0 <= v < p for r, v in rows))
    return p, q, rows


def least_through(word, bound):
    """Complete positive-source search; returns None iff no source <=bound.

    Each node represents original sources r+q*t and current values v+p*t.
    Once q>bound there is only the representative to replay. No node cap,
    solver timeout, floating arithmetic or machine-integer overflow is used.
    """
    require(bound >= 1)
    best = bound+1

    def visit(m, r, v, p, q):
        nonlocal best
        least = r if r else q
        if least >= best or least > bound:
            return
        if m == len(word):
            best = least
            return
        if q > bound:
            if r and passes(word[m:], v):
                best = r
            return
        c = word[m]
        for t in range(3):
            rr, vv = r+q*t, v+p*t
            if c == 'A' and vv % 3:
                continue
            out = 2*vv//3 if c == 'A' else (4*vv+1)//3
            visit(m+1, rr, out, p*(2 if c == 'A' else 4), 3*q)

    visit(0, 0, 0, 1, 1)
    return best if best <= bound else None


def signed_data(word):
    q = 3**len(word)
    s = 0
    coefficients = []
    for i, c in enumerate(word, 1):
        s += 1 if c == 'A' else 2
        if c == 'B':
            coefficients.append(3**(i-1)*pow(2**s, -1, q) % q)
    return q, coefficients


def signed_residues(word):
    q, aa = signed_data(word)
    return {(-sum(a*d for a, d in zip(aa, digits))) % q
            for digits in product((-1, 0, 1), repeat=len(aa))}

"""Finite cheaper-inverse-word test for the F language, using exact residues."""

from .checks import require as check


def depth_words(k):
    if k == 0:
        yield ()
    for d in (2, 3):
        if k >= d:
            for rest in depth_words(k - d):
                yield ((d,) + rest)


def inverse_word(depths):
    return tuple((a for d in reversed(depths) for a in (2,) + (1,) * (d - 1)))


def inverse_data(aa):
    A = 0
    D = 0
    p = 1
    for a in aa:
        D = (1 << a) * D + p
        A += a
        p *= 3
    return (A, D, p)


def minimum_inverse_paths(k, maxA, targets):
    mod = 3**k
    inv2 = pow(2, -1, mod)
    invp = [pow(inv2, s, mod) for s in range(maxA + 1)]
    p3 = [3**i for i in range(k)]
    found = {}
    examined = 0

    def visit(i, S, res, path):
        nonlocal examined
        if i == k:
            examined += 1
            if res in targets and (res not in found or S < found[res][0]):
                found[res] = (S, path)
            return
        for a in range(1, maxA - S - (k - i - 1) + 1):
            sp = S + a
            visit(i + 1, sp, (res + p3[i] * invp[sp]) % mod, path + (a,))

    visit(0, 0, 0, ())
    return (found, examined)


def run():
    rows = []
    for k in range(2, 17):
        originals = []
        for word in depth_words(k):
            aa = inverse_word(word)
            A, D, p = inverse_data(aa)
            residue = D * pow(2, -A, p) % p
            originals.append((word, A, residue))
        maxA = max(v[1] for v in originals)
        found, examined = minimum_inverse_paths(k, maxA, {v[2] for v in originals})
        for word, A, residue in originals:
            check(found[residue][0] == A, 'no cheaper inverse exponent word')
        rows.append(
            dict(odd_steps=k, words=len(originals), exponent_compositions=examined)
        )
    check(sum(v['words'] for v in rows) == 149, 'complete declared F-word domain')
    return rows

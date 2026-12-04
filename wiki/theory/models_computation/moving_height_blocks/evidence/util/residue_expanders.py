"""Complete modular lemmas and native expanding blocks at every large height."""
from .blocks import block, require


def shortcut(n):
    return (3*n+1)//2 if n & 1 else n//2


def powers_of_three(modulus):
    out = []
    q = 1
    while q not in out:
        out.append(q)
        q = 3*q % modulus
    require(q == 1, 'complete power subgroup closes at one')
    return out


def cover(r, classes):
    modulus = 1 << (r+2)
    good = []
    for n in range(modulus):
        z = n
        for _ in range(r+1):
            z = shortcut(z)
        good.append(z % 2 == 1)
    minimum = 1 << r
    subgroup = powers_of_three(modulus)
    for q in subgroup:
        for u in range(modulus):
            counts = [0]*classes
            for i in range(1 << r):
                if good[(u+i*q) % modulus]:
                    counts[i % classes] += 1
            require(all(counts), 'finite modular covering lemma')
            minimum = min(minimum, min(counts))
    return dict(r=r, classes=classes, pairs=len(subgroup)*modulus, minimum=minimum)


def construct(rho, k, h, r, source_mod3=None):
    require(k >= 1 and rho % 2 == 1 and 0 < rho < 2**k, 'source residue')
    require(h >= 3*(k+r)+1, 'all-height hypothesis')
    L = h-r
    v, s0 = rho, 0
    for _ in range(k):
        s0 += v % 2
        v = shortcut(v)
    modulus = 1 << (L-k)
    lift = (-1-v)*pow(3**s0, -1, modulus) % modulus
    a = rho+(lift << k)
    for i in range(1 << r):
        x = (1 << h)+a+(i << L)
        if source_mod3 is not None and x % 3 != source_mod3:
            continue
        z = x
        for _ in range(h+1):
            require(z > 1, 'no early absorption')
            z = shortcut(z)
        if z % 2 == 0:
            continue
        native = block(x)
        require(x % 2**k == rho and x.bit_length() == h+1, 'source height/residue')
        require(native.A == h+1 and native.end == z, 'exact native clock crossing')
        require(native.t >= s0+L-k and 3**native.t > 2**(h+2), 'expanding power')
        require(z > 2*x, 'strict native doubling')
        return
    raise ValueError('modular lemma failed to construct a native block')


def checks(quick=False):
    lemmas = [cover(3, 1), cover(6, 3)]
    require([(r['pairs'], r['minimum']) for r in lemmas] == [(256, 1), (16384, 2)],
            'complete lemma domains')
    cases = 0
    for k in range(1, 5 if quick else 9):
        for r in (3, 6):
            for h in (3*(k+r)+1, 64, 128, 512):
                for rho in range(1, 1 << k, 2):
                    for residue in ([None] if r == 3 else [0, 1, 2]):
                        construct(rho, k, h, r, residue)
                        cases += 1
    # A representative substitution is not a native cumulative carry transfer.
    x, replacement = 8191, 1048575
    first, second = block(x), block(replacement)
    carry = 3**second.t*first.C+(1 << first.A)*second.C
    residual = (second.end << (first.A+second.A))-3**(first.t+second.t)*x-carry
    require(residual == 14362647157031141376
            == (1 << first.A)*3**second.t*(replacement-first.end),
            'full affine identity rejects representative splice')
    return dict(lemmas=lemmas, native_cases=cases, splice_residual=residual)

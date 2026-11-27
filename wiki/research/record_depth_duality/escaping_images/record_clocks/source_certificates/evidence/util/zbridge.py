"""Exact negative-cycle dictionaries, finite Z-band intervals and native controls. Finite realizers have changing initial sources."""
from fractions import Fraction as F
from itertools import product

def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)

def compose(word, multiplier=3, offset=1):
    a, b, m = (1, 0, 1)
    for c in word:
        if c == '1':
            a, b = (multiplier * a, multiplier * b + offset * m)
        m *= 2
    return (a, b, m)

def replay(x, word, multiplier=3, offset=1):
    for c in word:
        need(x % 2 == int(c), (x, word, multiplier, offset))
        x = (multiplier * x + offset) // 2 if x % 2 else x // 2
    return x

def least_source(p, q, bits):
    n = len(bits)
    b = sum((e * p ** (n - 1 - j) * q ** j for j, e in enumerate(bits)))
    m = q ** n
    return -b * pow(p ** n, -1, m) % m or m

def band_interval(p, q, bits):
    lo, hi = (F(0), F(1, q))
    for e in reversed(bits):
        lo = max(F(0), (q * lo + e) / p)
        hi = min(F(1, q), (q * hi + e) / p)
        if lo >= hi:
            return None
    return (lo, hi)

def fixture(c, word0):
    i = word0.rfind('1')
    need(i < len(word0) - 1, 'last odd needs a following even')
    word1 = word0[:i] + '01' + word0[i + 2:]
    p, b0, q = compose(word0)
    p1, b1, q1 = compose(word1)
    h = 2 ** i
    need((p1, q1) == (p, q), 'same native profile')
    need(b0 == c * (p - q) and b1 - b0 == h, 'cycle and carry increment')
    need(replay(-c, word0) == -c, 'negative native cycle')
    need(q < p < 2 * q, 'two-digit Z range')
    s = -pow(p, -1, q) % q
    guards = []
    for word, b in ((word0, b0), (word1, b1)):
        residue = -b * pow(p, -1, q) % q
        need(replay(residue, word) == (p * residue + b) // q, 'native guard')
        need((residue + c) % h == 0, 'shared-prefix entry lattice')
        guards.append(residue)
    rows, real_rows, real_max = (0, 0, 0)
    witnesses = []
    for bits in product((0, 1), repeat=8):
        g = least_source(p, q, bits)
        if h * g - c <= 0:
            g += q ** len(bits)
        start_g, x = (g, h * g - c)
        iv = band_interval(p, q, bits)
        z = F(g) + (sum(iv, F(0)) / 2 if iv else F(0))
        for e in bits:
            need(g % q == (0 if e == 0 else s), 'proper U residue')
            nxt = (p * g + e) // q
            need(nxt == (p * g + q - 1) // q, 'ceiling correction')
            x = replay(x, (word0, word1)[e])
            need(x == h * nxt - c and x > 0, 'same ordinary positive source')
            if iv:
                need(z.numerator // z.denominator == g, 'real integer part')
                need(0 <= z - g < F(1, q), 'Z band')
                z *= F(p, q)
            g = nxt
        if iv:
            need(0 <= z - g < F(1, q), 'terminal Z band')
            real_rows += 1
            real_max = max(real_max, sum(bits))
        if bits in ((0,) * 8, (1,) * 8, (1, 0, 1, 0, 0, 1, 0, 1)):
            witnesses.append(dict(code=''.join(map(str, bits)), source_g=start_g, source_x=h * start_g - c, endpoint_x=x, finite_Z_band=iv is not None))
        rows += 1
    full, partial_only = (0, 0)
    for x in range(1, 4 * q + 1):
        v, actual = (x, '')
        for _ in word0:
            actual += str(v % 2)
            v = (3 * v + 1) // 2 if v % 2 else v // 2
        if actual in (word0, word1):
            need((x + c) % h == 0, 'incoming lattice')
            if (v + c) % h == 0:
                g, gn = ((x + c) // h, (v + c) // h)
                e = 0 if actual == word0 else 1
                need(q * gn == p * g + e, 'converse dictionary')
                need(g % q in (0, s), 'converse proper residue')
                full += 1
            else:
                partial_only += 1
    lattice_passes = 0
    for g in range(1, 4 * q + 1):
        x, actual = (h * g - c, '')
        v = x
        for _ in word0:
            actual += str(v % 2)
            v = (3 * v + 1) // 2 if v % 2 else v // 2
        native = actual in (word0, word1) and (v + c) % h == 0
        need(native == (g % q in (0, s)), 'complete entry-lattice dictionary')
        if native:
            need(v == h * ((p * g + q - 1) // q) - c, 'native U equality on full lattice')
            lattice_passes += 1
    need(lattice_passes == 8, 'two residues in four complete periods')
    gap = 1
    while F(q, p) ** gap >= F(p - q, p):
        gap += 1
    bound = F(1, p) / (1 - F(q, p) ** gap)
    need(bound < F(1, q), 'uniform sparse-code tail bound')
    return dict(c=c, words=[word0, word1], p=p, q=q, h=h, offsets=[b0, b1], native_guards=guards, proper_residues=[0, s], finite_words=rows, band_nonempty=real_rows, max_ones_in_8_band=real_max, one_step_full=full, terminal_lattice_missing=partial_only, lattice_passes=lattice_passes, sparse_gap=gap, sparse_shadow_bound=str(bound), witnesses=witnesses)

def counterchecks():
    p, q = (9, 8)
    g = least_source(p, q, (1, 1))
    x = 2 * g - 5
    end = replay(replay(x, '101'), '101')
    need(g == 63 and x == 121 and (end == 155), 'finite outside-Z witness')
    need(band_interval(p, q, (1, 1)) is None, 'two ones cannot be Z')
    bits = (1,) + (0,) * 19
    iv = band_interval(p, q, bits)
    need(iv is not None, 'isolated one real band')
    g = least_source(p, q, bits)
    lam = F(g) + sum(iv, F(0)) / 2
    z = lam
    for e in bits:
        need(z.numerator // z.denominator == g and 0 <= z - g < F(1, q), 'band replay')
        g = (p * g + e) // q
        z *= F(p, q)
    need(0 <= z - g < F(1, q), 'band terminal')
    quinary_macros = []
    for word, deposit, guard in (('110', 7, 1), ('101', 9, 7)):
        need(compose(word, 5, 1) == (25, deposit, 8),
             ('quinary affine deposit', word))
        accepted = 0
        for start in range(1, 65):
            value, actual = start, ''
            for _ in word:
                actual += str(value % 2)
                value = (5 * value + 1) // 2 if value % 2 else value // 2
            need((actual == word) == (start % 8 == guard),
                 ('complete quinary parity guard', word, start))
            if actual == word:
                need(8 * value == 25 * start + deposit,
                     ('quinary native endpoint', word, start))
                accepted += 1
        need(accepted == 8, ('eight complete guard periods', word))
        quinary_macros.append(dict(word=word, multiplier=25, deposit=deposit,
                                   denominator=8, guard=guard,
                                   positive_sources_checked=64,
                                   native_sources=accepted))
    controls = []
    for multiplier, offset, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, seen, word = (start, set(), '')
        while x not in seen:
            seen.add(x)
            word += str(x % 2)
            x = (multiplier * x + offset) // 2 if x % 2 else x // 2
        need(x == start, 'control cycle')
        need(replay(start, word, multiplier, offset) == start, 'control replay')
        controls.append(dict(multiplier=multiplier, offset=offset, start=start, period=len(word), word=word))
    return dict(non_Z_native_prefix=dict(source=121, code='11', endpoint=155), finite_real_witness=dict(code=''.join(map(str, bits)), lambda_fraction=str(lam)), quinary_macros=quinary_macros, controls=controls)

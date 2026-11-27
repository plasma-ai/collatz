"""Fresh arithmetic checks of retained complete words, not cached verdicts."""

import itertools
import json
import math
from fractions import Fraction as F

from .core import ASSETS, SOURCE_ASSET, V, comps, decode, exchange, prim, rank, require
from .recursions import source, target
from .tails import construct


def read(name):
    return json.loads((ASSETS / name).read_text())


def sources():
    cells = json.loads(SOURCE_ASSET.read_text())
    rows = [(cell, row) for cell in cells for row in cell['classes']]
    require(len(cells) == 77 and len(rows) == 206, 'input scope')
    keys = set()
    for cell, row in rows:
        w = tuple(row['source'])
        n, d = V(w)
        require(set(w) <= {1, 2} and d > 0 and len(w) < sum(w) < 2 * len(w))
        key = (len(w), sum(w), math.gcd(n, d))
        require(key == (cell['K'], cell['A'], row['g']), 'source cell and gcd metadata')
        require(key not in keys, 'distinct cell/gcd classes')
        keys.add(key)
    return rows


def verify_target(w, t):
    w, t = tuple(w), tuple(t)
    n, d = V(w)
    nt, dt = V(t)
    require(len(w) == len(t) and sum(w) == sum(t) and d == dt > 0)
    require(min(t) >= 1 and max(t) >= 3 and math.gcd(n, d) == math.gcd(nt, d))
    require(rank(t) < rank(w), 'original primitive rank')
    for i, c in enumerate(t):
        rotated = t[i:] + t[:i]
        nr, dr = V(rotated)
        nn, _ = V(rotated[1:] + rotated[:1])
        require(dr == d and (1 << c) * nn == 3 * nr + d)
        require(nn % 2 == 1 and math.gcd(nr, d) == math.gcd(n, d))


def factorization(factors, value):
    product = 1
    for p_text, exponent in factors.items():
        p = int(p_text)
        require(p >= 2 and exponent >= 1)
        # All retained factors are small; trial division is exact and independent
        # of the discovery factorization package.
        require(all(p % divisor for divisor in range(2, math.isqrt(p) + 1)), 'prime factor')
        product *= p ** exponent
    require(product == value, 'complete factorization')


def check_targets():
    inputs = sources()
    targets, transport = read('fullgcd.json'), read('divisor_transport.json')
    require(len(targets) == len(transport) == len(inputs))
    for (_, given), row, chain in zip(inputs, targets, transport):
        w, t = tuple(row['source']), tuple(row['target'])
        require(w == tuple(given['source']))
        verify_target(w, t)
        n, d = V(w)
        g = math.gcd(n, d)
        require(row['D'] == d and row['g'] == g)
        require(tuple(row['source_rank']) == rank(w) and tuple(row['target_rank']) == rank(t))
        u, repeat = prim(w)
        nu, du = V(u)
        gu = math.gcd(nu, du)
        tr = t[:len(u)]
        require(tr * repeat == t and V(tr)[1] == du)
        require(d % du == 0 and n == nu * (d // du) and g == gu * (d // du))
        require(chain['D'] == d and chain['g'] == g and tuple(chain['source_root']) == u)
        require(chain['source_multiplicity'] == repeat and chain['repetition_multiplier'] == d // du)
        require(chain['root_D'] == du and chain['root_g'] == gu and tuple(chain['root_target']) == tr)
        factorization(chain['D_prime_powers'], d)
        factors = {p: entry['e'] for p, entry in chain['chains'].items()}
        factorization(factors, du)
        tail = tuple(chain['tail'])
        require((1,) * (len(tr) - len(tail)) + tail == tr)
        for p_text, entry in chain['chains'].items():
            pe = int(p_text) ** entry['e']
            phi, suffix_len = 0, 0
            residues = [0]
            for c in reversed(tail):
                phi = (1 << c) * phi + ((1 << c) - 2) * 3 ** suffix_len
                suffix_len += 1
                residues.append(phi % pe)
            require(residues == entry['suffix_phi_mod_pe'])
            require(math.gcd(phi, pe) == math.gcd(gu, pe) == entry['target_gcd_part'])
    print('206 exact targets, all rotations, full prime powers and repetition multipliers verified', flush=True)


def check_exchange_formal():
    count = 0
    for k in range(3, 14):
        for w in itertools.product((1, 2), repeat=k):
            n, d = V(w)
            if d <= 0 or sum(w) == 2*k or any(w[i] == w[(i+1) % k] == 1 for i in range(k)):
                continue
            y, t = exchange(w)
            ny, _ = V(y)
            nt, _ = V(t)
            g = math.gcd(ny, d)
            require(8*nt == 11*ny-d and math.gcd(nt, d) == g*math.gcd(11, d//g))
            count += 1
    require(count == 1260)
    w = (1, 2, 2, 2, 2, 2, 1, 2)
    y, t = exchange(w)
    require(V(y) == (26485, 9823) and V(t) == (35189, 9823))
    require(math.gcd(*V(y)) == 1 and math.gcd(*V(t)) == 11)

    def psi(word):
        e = value = 0
        for j, c in enumerate(word):
            for _ in range(c-1):
                value += pow(3, e+j, 7) * pow(4, len(word)-1-j, 7)
                e += 1
        return value % 7

    w = (1, 1, 2, 2, 2)
    require((3**8-4**5) % 7 == 0 and psi(w) == 0 and math.gcd(*V(w)) == 1)
    targets = [t for t in comps(8, 5) if max(t) >= 3]
    require(len(targets) == 25 and all(psi(t) for t in targets))


def check_controls():
    for multiplier, offset, start in [(3, -1, 1), (3, -1, 5), (3, -1, 17),
            (5, 1, 13), (5, 1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17), (3, 1, 1)]:
        x, word = start, []
        for _ in range(100):
            y = multiplier*x+offset
            require(y != 0)
            exponent = 0
            while y % 2 == 0:
                exponent += 1
                y //= 2
            require(exponent >= 1)
            word.append(exponent)
            x = y
            if x == start:
                break
        else:
            raise AssertionError('native control did not close')
        n = a = 0
        for c in word:
            n = multiplier*n + 2**a
            a += c
        require((2**a-multiplier**len(word))*start == offset*n)
    require(V((2, 2)) == (7, 7))
    require([V(t)[0] for t in [(1, 3), (3, 1)]] == [5, 11])
    # Ordinary minimum input used in the four-run sector, checked locally.
    for start in range(3, 32, 2):
        x = start
        for _ in range(37):
            y = 3*x+1
            x = y // (y & -y)
            if x < start:
                break
        require(x < start, 'ordinary minimum below 33')


def verify_profile(row):
    w, t = tuple(row['root_source']), tuple(row['root_target'])
    h = row['profile']
    require(len(h) == len(w) and h[0] == 1 and min(h) >= 0)
    require(t == tuple(w[i]+h[(i+1) % len(w)]-h[i] for i in range(len(w))))
    nw, d = V(w)
    nt, _ = V(t)
    b = charge = 0
    for i, c in enumerate(w):
        charge += 3**(len(w)-1-i)*2**b*(2**h[i]-2)
        b += c
    require(charge == 2*(nt-nw) == row['signed_charge'] < 0)
    require(row['positive_weight'] - row['negative_weight'] == charge)
    repeat = row['repeat']
    require(tuple(row['source']) == w*repeat and tuple(row['target']) == t*repeat)
    require(nw == min(V(w[i:]+w[:i])[0] for i in range(len(w))))
    verify_target(w*repeat, t*repeat)
    require(V(row['source'])[0] == row['source_N'] and V(row['target'])[0] == row['target_N'])
    require(V(row['source'])[1] == row['D'] and math.gcd(*V(row['source'])) == row['g'])
    require(tuple(row['source_rank']) == rank(row['source']) and tuple(row['target_rank']) == rank(row['target']))


def check_tails():
    inputs, retained = sources(), read('signed_tails.json')
    require(len(retained) == len(inputs))
    up = zero = 0
    for (_, given), witness in zip(inputs, retained):
        w = tuple(given['source'])
        result = construct(w)
        if 'target' in result:
            up += 1
        else:
            result = construct(w, allow_no_pulse=True)
            require('target' in result and result['pulse'] is None)
            zero += 1
        verify_profile(result)
        verify_profile(witness)
        require(tuple(result['target']) == tuple(witness['target']) and result['profile'] == witness['profile'])
    require((up, zero) == (188, 18), 'pulse and zero-pulse coverage')
    residual = read('residual.json')
    for repeat, witness in zip((1, 2, 3), read('residual_tails.json')):
        result = construct(tuple(residual['source'])*repeat)
        require('target' in result)
        verify_profile(result)
        verify_profile(witness)
        require(result['target_N'] == witness['target_N'])
    print('188 one-pulse + 18 zero-pulse classes; residual source in three presentations', flush=True)


def check_limitations():
    row = read('residual.json')
    w = tuple(row['source'])
    n, d = V(w)
    g = math.gcd(n, d)
    require((len(w), sum(w), n, d, g) == (34, 54, 86070024323609185, 1337216809815415, 5))
    rotations = [w[i:]+w[:i] for i in range(len(w))]
    values = [F(V(r)[0], d) for r in rotations]
    require(min(values) == F(row['minimum']) > 33 and max(values) == F(row['maximum']))
    for expected in row['maps']:
        p, m, q = expected['p'], expected['m'], expected['q']
        literal = admitted = 0
        for r in rotations:
            nt = F(p*V(r)[0]+m*d, q)
            t = decode(nt, d, len(w), sum(w))
            if t is not None:
                literal += 1
                admitted += math.gcd(int(nt), d) % g == 0 and rank(t) < rank(w)
        require(literal == expected['literal_rotations'] and admitted == expected['admissible_rotations'] == 0)
    verify_target(w, row['full_gcd_target'])
    require(V(row['full_gcd_target'])[0] == row['target_N'])

    high = read('bounded_word.json')
    runs = tuple(high['run_twos'])
    w = sum(map(source, runs), ())
    n, d = V(w)
    x = F(n, d)
    states, quotients = [], []
    for run in runs:
        for c in source(run):
            states.append(x)
            x = (3*x+1)/(1 << c)
        quotients.append((x-1)/(2*3**run))
    require(x == F(n, d) and prim(w)[1] == 1 and math.gcd(n, d) == 1)
    require((len(w), sum(w)) == (1277, 2024) and min(states) == F(high['minimum']) > 127955)
    require(min(quotients) == F(high['minimum_run_quotient']) > 2369)
    t = sum(map(target, runs), ())
    require(16*V(t)[0] == 21*n+29*d and sum(c > 1 for c in t) == 482)

    # General nonbinary rational supplier: no target with smaller primitive
    # rank carries the full source gcd. Enumerate just the potentially smaller
    # primitive presentations and repeated roots, not every irrelevant word.
    w = (3, 2, 1, 1, 1, 1, 4, 1, 1)
    n, d = V(w)
    require((n, d, math.gcd(n, d), rank(w)) == (125785, 13085, 5, (6, 3)))
    count = 0
    for t in comps(15, 9):
        if rank(t) < rank(w):
            count += 1
            require(V(t)[0] % 5 != 0)
    require(count == 195, 'complete smaller-rank nonbinary target set')

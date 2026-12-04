from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
K = 1551848006402113504948370330097145984603738386486617026684794267558205
N = 11839660693375499763094865902530833059878748532867040171455559530
A = 3 ** 266

@lru_cache(None)
def inv3(exponent, s):
    return pow(3, -(s - 156), 1 << exponent)

@lru_cache(None)
def future(bits):
    w = tuple((422 + x for x in bits))
    r, exponent = (1 << w[-1], w[-1] + 1)
    for s in reversed(w[:-1]):
        r = (r - K) * inv3(exponent, s) % (1 << exponent) << s
        exponent += s
    return (r, 1 << exponent)

@lru_cache(None)
def inv2(exponent, s):
    return pow(2, -s, 3 ** exponent)

@lru_cache(None)
def past(bits):
    r, exponent = (K % A, 266)
    for bit in bits:
        s = 422 + bit
        exponent += s - 156
        r = (K + 3 ** (s - 156) * r * inv2(exponent, s)) % 3 ** exponent
    return (r, 3 ** exponent)

@lru_cache(None)
def inverse(m2, m3):
    return pow(m2, -1, m3)

def context(word):
    j = len(word) // 2
    r2, m2 = future(word[j:])
    r3, m3 = past(word[:j])
    return (r2 + m2 * ((r3 - r2) * inverse(m2, m3) % m3), m2 * m3)

def v2(z):
    require(z > 0, 'z > 0')
    return (z & -z).bit_length() - 1
rows = []
for j in (6, 7):
    counts = Counter()
    edges = []
    sources = 0
    for word in product((0, 1), repeat=2 * j + 1):
        rho, M = context(word)
        require(0 < rho < M, '0 < rho < M')
        u, rem = divmod((rho >> 17) - N, 3 ** 82)
        require(rho % 2 ** 17 == rem == 0 and u > 0 and (u % 243 == 2), 'rho % 2 ** 17 == rem == 0 and u > 0 and (u % 243 == 2)')
        z = rho
        for bit in word[j:]:
            s = 422 + bit
            require(v2(z) == s, 'v2(z) == s')
            z = 3 ** (s - 156) * (z >> s) + K
        extra = v2(z)
        counts[extra] += 1
        if extra in (422, 423):
            nw = word[1:] + (extra - 422,)
            nr, nm = context(nw)
            next_z = 3 ** (266 + word[j]) * (rho >> 422 + word[j]) + K
            carry, remainder = divmod(next_z - nr, nm)
            require(remainder == 0 and carry >= 0, 'remainder == 0 and carry >= 0')
            edges.append(dict(word=word, extra=extra, next_carry=str(carry)))
        sources += 1
    require(sources == 2 ** (2 * j + 1), 'sources == 2 ** (2 * j + 1)')
    row = dict(radius=j, sources=sources, first_unspecified=dict(counts), edges=edges)
    rows.append(row)
    print(json.dumps(row), flush=True)
(Path(__file__).resolve().parents[1] / 'output' / 'zero_sources.json').write_text(json.dumps(rows, indent=2) + '\n')

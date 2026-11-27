"""Exact complementary macro-word certificates and dependency-graph checks."""

from util.obligations import require
import itertools
import math
import random


def affine(bits, a=3):
    P, Q = (a**5, 128)
    coeff = (4 * a**3 + 64, 8 * a * a + 64)
    E = 0
    for j, bit in enumerate(bits):
        E = P * E + coeff[bit] * Q**j
    return (P ** len(bits), Q ** len(bits), E)


def check_word(bits, a=3):
    k = len(bits)
    P, Q = (a**5, 128)
    r, s = (4 * a**3 + 64, 8 * a * a + 64)
    A, B, E = affine(bits, a)
    _, _, EE = affine(tuple((1 - b for b in bits)), a)
    R = (A - B) // (P - Q)
    require(EE + E == (r + s) * R, 'EE + E == (r + s) * R')
    _, _, fullE = affine(bits + tuple((1 - b for b in bits)), a)
    delta = A * A - B * B
    aa, bb = ((P - Q) * (A + B), (P - Q) * E + B * (r + s))
    require((delta, fullE) == (R * aa, R * bb), '(delta, fullE) == (R * aa, R * bb)')
    require(R % 2 == 1 and aa > 0 and (bb > 0), 'R % 2 == 1 and aa > 0 and (bb > 0)')
    require(
        aa + bb <= (P - Q + max(r, s)) * A + (P - Q + min(r, s)) * B,
        'aa + bb <= (P - Q + max(r, s)) * A + (P - Q + min(r, s)) * B',
    )
    seed = -fullE * pow(P ** (2 * k), -1, 2 ** (14 * k)) % 2 ** (14 * k)
    require(
        (aa * seed + bb) % 2 ** (14 * k) == 0, '(aa * seed + bb) % 2 ** (14 * k) == 0'
    )
    if a == 3:
        require(aa + bb < 2 ** (8 * k + 10), 'aa + bb < 2 ** (8 * k + 10)')
        require(seed * 2**10 > 2 ** (6 * k), 'seed * 2 ** 10 > 2 ** (6 * k)')
    return {
        'k': k,
        'a': a,
        'contact': 14 * k,
        'R_bits': R.bit_length(),
        'height_bits': (aa + bb).bit_length(),
        'seed_bits': seed.bit_length(),
        'extra_content': str(math.gcd(aa, bb)),
    }


def base_sign(i, power):
    sign = 0
    ks = []
    k = power
    while k <= i:
        ks.append(k)
        k *= power
    for k in reversed(ks):
        if k <= i < 2 * k:
            i -= k
            sign ^= 1
    return (i, sign)


def pbit(i, power):
    j, r = divmod(i, 7)
    if r in (0, 1, 4, 5):
        return (None, 1)
    if r == 6:
        return (None, 0)
    b, s = base_sign(j, power)
    return (b, s ^ int(r == 3))


class XorDSU:
    def __init__(self):
        self.parent = {}
        self.xor = {}
        self.rank = 0
        self.inconsistent = False

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.xor[x] = 0
        if self.parent[x] != x:
            p, s = self.find(self.parent[x])
            self.xor[x] ^= s
            self.parent[x] = p
        return (self.parent[x], self.xor[x])

    def add(self, x, y, value):
        xx, sx = self.find(x)
        yy, sy = self.find(y)
        if xx == yy:
            if sx ^ sy != value:
                self.inconsistent = True
        else:
            self.parent[xx] = yy
            self.xor[xx] = value ^ sx ^ sy
            self.rank += 1


def run():
    """Run the declared deterministic finite checks."""
    algebra_cases = 0
    for k in range(1, 13):
        for bits in itertools.product((0, 1), repeat=k):
            check_word(bits)
            algebra_cases += 1
    rng = random.Random(528403)
    samples = [
        check_word(tuple((rng.randrange(2) for _ in range(k))), a)
        for a in (3, 5)
        for k in (16, 32, 64, 128, 512)
    ]
    graph_cases = 0
    contradictory = 0
    for power in (8, 16, 512):
        for _ in range(6000):
            a = rng.randrange(0, 20000)
            p = rng.randrange(1, 20001)
            L = rng.randrange(1, 12000)
            horizon = a + p + L
            km = 0
            k = power
            while 7 * k < horizon:
                km = k
                k *= power
            prev = km // power if km > power else 0
            old_end = 2 * prev
            phase = 3 if p % 7 == 6 else 2
            start = a + p + (phase - (a + p)) % 7
            dsu = XorDSU()
            e = 0
            for j in range(start, horizon, 7):
                target, ts = pbit(j, power)
                source, ss = pbit(j - p, power)
                require(target is not None, 'target is not None')
                if target < old_end:
                    continue
                if source is not None and source < old_end:
                    source = None
                if source == target:
                    require(ts != ss, 'ts != ss')
                dsu.add(target, source, ts ^ ss)
                e += 1
            require(e >= L // 7 - 4 * prev, 'e >= L // 7 - 4 * prev')
            if not dsu.inconsistent:
                require(4 * dsu.rank >= e, '4 * dsu.rank >= e')
            else:
                contradictory += 1
            graph_cases += 1
    require(4 * 4481**2 < 2**32, '4 * 4481 ** 2 < 2 ** 32')
    require(3**5 < 2**8, '3 ** 5 < 2 ** 8')
    require(5**5 < 2**14, '5 ** 5 < 2 ** 14')
    return {
        'all_binary_half_words_through_k': 12,
        'algebra_cases': algebra_cases,
        'samples': samples,
        'dependency_graph_cases': graph_cases,
        'inconsistent_graphs': contradictory,
        'probability_constant_K': 1792,
        'hierarchy_base': 512,
    }

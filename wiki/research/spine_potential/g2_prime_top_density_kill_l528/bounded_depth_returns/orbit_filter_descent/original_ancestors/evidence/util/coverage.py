"""Regenerated finite ternary covers; no cached success is consumed."""

from fractions import Fraction as F
from .exact import carry, require


class Cover:
    def __init__(self):
        self.level = {}
        self.witness = {}
        self.insertions = 0
        self.max_threshold = F(0)

    def contains(self, residue, depth):
        if depth < 2:
            return 3 in self.level.get(2, set())
        for j in range(2, depth + 1):
            if residue % 3**j in self.level.get(j, set()):
                return True
        return False

    def add(self, residue, depth, witness):
        if (residue - 3) % 3 ** min(depth, 2) or self.contains(residue, depth):
            return
        self.insertions += 1
        self.max_threshold = max(self.max_threshold, witness['threshold'])
        self.witness[depth, residue] = witness
        if depth < 2:
            depth, residue = (2, 3)
        modulus = 3**depth
        for j in self.level:
            if j > depth:
                self.level[j] = {a for a in self.level[j] if a % modulus != residue}
        self.level.setdefault(depth, set()).add(residue)
        while depth > 2:
            modulus = 3 ** (depth - 1)
            parent = residue % modulus
            siblings = {parent + i * modulus for i in range(3)}
            current = self.level[depth]
            if not siblings <= current:
                break
            current.difference_update(siblings)
            depth -= 1
            residue = parent
            self.level.setdefault(depth, set()).add(residue)

    def measure(self):
        return sum((F(len(s), 3 ** (j - 2)) for j, s in self.level.items()), F(0))


def records(l, c, v):
    power = 2**l
    for phase, b in enumerate((5, 7, 10)):
        H = 3**v - c - power * b
        if not (H < 0 and H % 2):
            raise ValueError('Failed obligation: H < 0 and H % 2')
        a = 0
        remainder = H
        while remainder % 3 == 0:
            remainder //= 3
            a += 1
        for j in range((a - phase) // 2 + 1):
            t, O = (3 * j + phase, 2 * j + phase)
            J = H // 3**O
            q = 2**t
            r = max(1, v - O)
            while q * 3**r <= 4 * power:
                r += 1
            d = r + O - v
            B = 5 * power + q * J
            modulus = 3**r
            residue = -B * pow(power, -1, modulus) % modulus
            threshold = max(
                F((q * modulus if d == 0 else 0) - B, power),
                F(4 * B - q * modulus, q * modulus - 4 * power),
            )
            yield dict(
                t=t,
                O=O,
                l=l,
                v=v,
                phase=phase,
                H=H,
                valuation=a,
                J=J,
                r=r,
                d=d,
                power=power,
                q=q,
                B=B,
                residue=residue,
                threshold=threshold,
            )


def replay(cover):
    from .ancestors import normal_form, crt_source, construct

    for (r, a), w in cover.witness.items():
        V = ''.join(str((w['bits'] >> i) & 1) for i in range(w['l']))
        f = normal_form(w['t'], V)
        require(
            f['r'] == r and f['residue'] == a and f['d'] == w['d'],
            'independently reconstructed guard',
        )
        construct(crt_source(f), f)
    levels = cover.level
    for r, residues in levels.items():
        for a in residues:
            require(
                a % 9 == 3
                and all(a % 3**j not in levels.get(j, set()) for j in range(2, r)),
                'disjoint reduced cells',
            )
    R = max(2, max(r for r, _ in cover.witness))
    size = 3 ** (R - 2)
    raw, reduced = bytearray(size), bytearray(size)
    for r, a in cover.witness:
        if r < 2:
            raw[:] = b'\1' * size
            continue
        stride, start = 3 ** (r - 2), (a - 3) // 9
        raw[start::stride] = b'\1' * ((size - 1 - start) // stride + 1)
    for r, residues in levels.items():
        stride = 3 ** (r - 2)
        for a in residues:
            start = (a - 3) // 9
            reduced[start::stride] = b'\1' * ((size - 1 - start) // stride + 1)
    require(
        raw == reduced and F(sum(raw), size) == cover.measure(),
        'independent direct residue union',
    )


def all_attachments():
    cover = Cover()
    max_t = 0
    for l in range(1, 19):

        def visit(i, c, v, bits):
            nonlocal max_t
            if i < l:
                visit(i + 1, c, v, bits)
                visit(i + 1, 3 * c + 2**i, v + 1, bits | (1 << i))
                return
            for w in records(l, c, v):
                max_t = max(max_t, w['t'])
                if (w['residue'] - 3) % 3 ** min(w['r'], 2):
                    continue
                cover.add(w['residue'], w['r'], {**w, 'bits': bits})

        visit(1, 0, 0, 0)
    require(cover.measure() == F(28223, 59049), 'all-attachment length-18 measure')
    require(
        sum(map(len, cover.level.values())) == 1987 and len(cover.witness) == 2030,
        'all-attachment cells and witnesses',
    )
    require(
        max_t == 20 and max(w['t'] for w in cover.witness.values()) == 10,
        'derived attachment bounds',
    )
    require(
        [n for n in range(3, 100, 9) if not cover.contains(n, 36)]
        == [3, 39, 48, 66, 75, 84, 93],
        'uncovered finite sample',
    )
    replay(cover)


def fixed_attachments():
    """Optional larger first test: all tails through 24, 1<=t<=7, t<l."""
    cover = Cover()
    for l in range(2, 25):
        cache = {}
        for t in range(1, min(7, l - 1) + 1):
            O, c_in = carry(('110' * (t // 3 + 1))[:t])
            p = 2 ** (l - t)
            r0 = 1
            while 3**r0 <= 4 * p:
                r0 += 1
            for v in range(l):
                r = max(r0, v - O)
                cache[t, v] = (r, 3**r, pow(p, -1, 3**r), 3**O, r + O - v, p, c_in)

        def visit(i, c, v, bits):
            if i < l:
                visit(i + 1, c, v, bits)
                visit(i + 1, 3 * c + 2**i, v + 1, bits | (1 << i))
                return
            for t in range(1, min(7, l - 1) + 1):
                r, modulus, inverse, denominator, d, p, c_in = cache[t, v]
                K = p * c_in + 3**v - c
                if K % denominator:
                    continue
                B = K // denominator
                residue = -B * inverse % modulus
                if (residue - 3) % 3 ** min(r, 2) or cover.contains(residue, r):
                    continue
                threshold = max(
                    F((modulus if d == 0 else 0) - B, p),
                    F(4 * B - modulus, modulus - 4 * p),
                )
                cover.add(
                    residue,
                    r,
                    dict(t=t, l=l, bits=bits, v=v, r=r, d=d, threshold=threshold),
                )

        visit(1, 0, 0, 0)
    require(
        cover.measure() == F(2842042, 4782969), 'fixed-attachment length-24 measure'
    )
    require(
        sum(map(len, cover.level.values())) == 83562 and len(cover.witness) == 85573,
        'fixed-attachment cells and witnesses',
    )
    replay(cover)

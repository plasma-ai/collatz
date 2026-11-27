"""Exact tests of exponent descent. Modular states certify finite words only."""
import json
import sys
from pathlib import Path

def v2(x):
    if not x:
        raise ValueError('zero needs more precision')
    return (x & -x).bit_length() - 1

def A(h, u=1, bits=128):
    return pow(9, (1 << h) * u, 1 << bits + h + 3) - 1 >> h + 3

def peak(h, u=1, bits=128):
    return (pow(3, h + 2, 1 << bits) * A(h, u, bits) - 1) % (1 << bits)

def invert_A(h, target, bits):
    u = target & 1
    for j in range(1, bits):
        if (A(h, u, j + 1) - target) % (1 << j + 1):
            u += 1 << j
        if not (A(h, u, j + 1) - target) % (1 << j + 1) == 0:
            raise AssertionError('Exact mathematical check failed')
    return u

def successor_fixture(h, k):
    bits = k + 3
    mod = 1 << bits
    e = 4 * ((1 << k) - 1) * pow(3, -1, mod) % mod
    target = (e + 1) * pow(pow(3, h + 2, mod), -1, mod) % mod
    u = invert_A(h, target, bits)
    if not u % 2 == 1:
        raise AssertionError('Exact mathematical check failed')
    r = (1 << h) * u - 1
    e = peak(h, u, bits)
    if not e % 4 == 0:
        raise AssertionError('Exact mathematical check failed')
    x = 3 * e // 4
    if not v2(x + 1) == k:
        raise AssertionError('Exact mathematical check failed')
    return dict(h=h, k=k, u=u, r=r, peak_residue=e, bits=bits)

def main():
    rows = []
    for h, g in [(2, 6), (2, 10), (4, 20), (4, 36), (6, 70), (6, 134), (8, 264)]:
        av = v2((A(g) - A(h)) % (1 << 128))
        zv = v2((peak(g) - peak(h)) % (1 << 128))
        if not av == h + 2:
            raise AssertionError('Exact mathematical check failed')
        j = v2(g - h)
        if j != h:
            if not zv == 2 + min(j, h):
                raise AssertionError('Exact mathematical check failed')
        rows.append(dict(h=h, g=g, parameter_valuation=j, cofactor_valuation=av, peak_valuation=zv))
    print(json.dumps(dict(test='continuity', rows=rows)), flush=True)
    rows = [successor_fixture(h, k) for h in (1, 2, 4, 8) for k in (1, 3, 8, 16, 32, 64)]
    print(json.dumps(dict(test='arbitrary_second_run', rows=rows)), flush=True)
    row = successor_fixture(2, 3)
    h, u, r = (row['h'], row['u'], row['r'])
    y = 12 * 9 ** r - 3

    def step(x):
        return (3 * x + 1) // 2 if x & 1 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4
    word = 'op' + 'o' * (h + 2) + 'u' + 'o' * 3
    for c in word:
        if not c == ('o' if y & 1 else 'u' if y % 4 == 0 else 'p'):
            raise AssertionError('Exact mathematical check failed')
        y = step(y)
    if not y % 2 == 0:
        raise AssertionError('Exact mathematical check failed')
    print(json.dumps(dict(test='literal_replay', h=h, u=u, r=r, word=word, endpoint_bits=y.bit_length())), flush=True)
    B = 128
    L = A(B - 2, bits=B)
    for h in range(1, 120):
        if not v2((L - A(h, bits=B)) % (1 << B)) == h + 2:
            raise AssertionError('Exact mathematical check failed')
    eta = 0
    for j in range(1, 120):
        mod = 1 << j + 3
        if (pow(3, eta + 3, mod) * L + 1) % mod:
            eta += 1 << j
        if not (pow(3, eta + 3, mod) * L + 1) % mod == 0:
            raise AssertionError('Exact mathematical check failed')
    rows = []
    for h in range(2, 100, 2):
        second = v2((pow(3, h + 3, 1 << B) * A(h, bits=B) + 1) % (1 << B)) - 2
        distance = v2((h - eta) % (1 << 120))
        if distance != h:
            if not second == min(distance, h):
                raise AssertionError('Exact mathematical check failed')
        rows.append([h, second, distance])
    print(json.dumps(dict(test='limit_root', precision=120, eta=eta, eta_low32=eta % (1 << 32), rows=rows)), flush=True)
    a4 = (9 ** 16 - 1) // 128
    next_unit = (3 ** 7 * a4 + 1) // 32
    a3 = (9 ** 8 - 1) // 64
    if not (a4, next_unit, a3) == (14476720225405, 989393347905023, 672605):
        raise AssertionError('Exact mathematical check failed')
    print(json.dumps(dict(test='closure', h=4, second_run=3, old_cofactor=a4, next_cofactor=next_unit, proposed_A3=a3)), flush=True)
if __name__ == '__main__':
    main()

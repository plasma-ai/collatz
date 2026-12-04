"""Literal trigger, all-order carry family and both native controls."""
from fractions import Fraction as F
from pathlib import Path
import json
import random
from support import info, source, replay, require
HERE = Path(__file__).resolve().parents[1] / "assets"

def check_witness():
    r = json.loads((HERE / 'head_witness.json').read_text())
    w, v = (r['w'], r['head'])
    N, O, C = info(w)
    M, P, D = info(v)
    require((N, O, M, P) == (72, 48, 67, 45), 'counts')
    require(2 ** M * C - 2 ** N * D == 103 * 2 ** (N - 5) * 3 ** P, 'affine intercept')
    n0 = source(w)
    for k in (0, 1, 2, 17, 10 ** 20):
        n = n0 + k * 2 ** N
        require((27 * n + 103) % 32 == 0, 'integer head')
        m = (27 * n + 103) // 32
        require(0 < m < n, 'physical improvement')
        z = replay(n, w)
        require(replay(m, v) == z, 'actual join')
        require(2 ** M * z - D == 3 ** P * m, 'entire conductor')
        require(replay((n + 1) // 4, '111' + v) == z, 'normalized same-count gain four')
    clocks = []
    o = 0
    for j, b in enumerate(w, 1):
        o += int(b)
        clocks.append(F(3 ** o, 2 ** j))
    require(min(clocks) >= 1, 'admissible original')
    require((27 * n0 + 103) // 32 % 2 != int('0' if v[0] == '1' else '1'), 'mutated first bit is rejected')
    controls = []
    for a, s in ((3, -1), (5, 1)):
        carry = odd = 0
        for j, b in enumerate(w):
            if b == '1':
                carry = a * carry + s * 2 ** j
                odd += 1
        n = -carry * pow(a, -odd, 2 ** N) % 2 ** N
        replay(n, w, s, a)
        require(n % 4 == 1 and (n + 1) % 4 != 0, 'control normalized guard fails')
        require((27 * n + 103) % 32 != 0, 'control raw guard fails')
        controls.append(dict(multiplier=a, sign=s, source=n, normalized_guard_remainder=(n + 1) % 4, raw_guard_remainder=(27 * n + 103) % 32))
    return dict(source=n0, donor=(n0 + 1) // 4, minimum_nonempty_clock=str(min(clocks)), controls=controls)

def trigger_transport():
    r = json.loads((HERE / 'head_witness.json').read_text())
    w, v = (r['w'], r['head'])
    rows = []
    for k in (0, 1, 2, 3, 10, 25, 80, 200):
        ww = '110' * k + w
        vv = '1' * (3 + 2 * k) + v
        N, O, C = info(ww)
        M, P, D = info(vv)
        require(P == O and N - M == k + 2, 'all-order clocks and counts')
        require(2 ** (k + 2) * D - C == (2 ** (k + 2) - 5) * 3 ** O, 'all-order carry identity')
        n = source(ww)
        require((n + 5) % 2 ** (k + 2) == 0, 'source divisibility')
        m = (n + 5) // 2 ** (k + 2) - 1
        require(0 < m < n and replay(n, ww) == replay(m, vv), 'positive all-order actual join')
        rows.append(dict(prehistory_blocks=k, N=N, M=M, O=O, Theta=f'2^{k + 2}', source_bits=n.bit_length()))
    random.seed(91)
    mixed = 0
    for s in (1, 3, 8, 15, 30):
        for rrun in (0, 1, 4, 12):
            head = ''.join((random.choice(('110', '101')) for _ in range(s - 1))) + '101'
            ww = head + '110' * rrun + w
            vv = '1' * (3 + 2 * rrun) + v
            n = source(ww)
            z = replay(n, ww)
            M, P, D = info(vv)
            require((2 ** M * z - D) % 3 ** P == 0, 'mixed complete conductor')
            m = (2 ** M * z - D) // 3 ** P
            require(replay(m, vv) == z, 'mixed actual join')
            N, O, C = info(ww)
            theta = F(2 ** N * 3 ** P, 2 ** M * 3 ** O)
            require(theta == 4 * 2 ** rrun * F(8, 9) ** s, 'entire mixed prehistory price')
            mixed += 1
    return dict(pure_run_family=rows, mixed_price_checks=mixed)

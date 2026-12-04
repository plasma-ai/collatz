'Exact phase identities on the complete retained native boundary panel.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from pathlib import Path
import json
import sys
from reference_checks import native_block

def phase_identity(x, q=3, sign=1):
    h = x.bit_length() - 1
    if h == 0:
        return None
    s = x - (1 << h)
    n = s
    k = 0
    c = 0
    m = min(h, 16)
    for i in range(h):
        if n & 1:
            n = (q * n + sign) // 2
            k += 1
            c = q * c + (1 << i)
        else:
            n //= 2
        if i + 1 == m:
            cm = c
            km = k
    P = q ** k
    require((1 << h) * n == P * s + sign * c, '(1 << h) * n == P * s + sign * c')
    require(0 <= n < P, '0 <= n < P')
    qb = F(c, P)
    qm = F(cm, q ** km)
    require(qb >= qm, 'qb >= qm')
    for d in (0, min(1, h), min(4, h)):
        a = 1 << h - d
        require(F(a * n, P) == (s + sign * qb) / (1 << d), 'F(a * n, P) == (s + sign * qb) / (1 << d)')
        if d <= m:
            require(abs((s + sign * qb) / (1 << d) - (s + sign * qm) / (1 << d)) == (qb - qm) / (1 << d), 'abs((s + sign * qb) / (1 << d) - (s + sign * qm) / (1 << d)) == (qb - qm) / (1 << d)')
    return dict(h=h, k=k, prefix=m)

def panel(x, q=3, sign=1):
    n = x
    T = A = C = 0
    first = None
    phase = []
    for j in range(1, 17):
        phase.append(phase_identity(n, q, sign))
        n, t, a, c, _ = native_block(n, q, sign)
        C = q ** t * C + (1 << A) * c
        T += t
        A += a
        require(n << A == q ** T * x + C, 'n << A == q ** T * x + C')
        if n < x and first is None:
            first = j
    return dict(x=str(x) if x.bit_length() < 100 else '2^3000-1', q=q, sign=sign, first_boundary_descent=first, phase=phase)
if __name__ == '__main__':
    require(F(99, 70) ** 2 > 2, 'F(99, 70) ** 2 > 2')
    require((4 * F(483, 500) ** 2 - 2) ** 2 > 3, '(4 * F(483, 500) ** 2 - 2) ** 2 > 3')
    require(F(44, 7) * F(33, 70) * F(500, 17) < 88, 'F(44, 7) * F(33, 70) * F(500, 17) < 88')
    require(F(44, 7) * F(2, 9) / (1 - F(11, 15)) == F(110, 21), 'F(44, 7) * F(2, 9) / (1 - F(11, 15)) == F(110, 21)')
    require(F(2, 3) ** 17 < F(1, 880), 'F(2, 3) ** 17 < F(1, 880)')
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, 2 ** 3000 - 1, 4934522710657, 493122600554790303]
    rows = [panel(x) for x in originals]
    require([r['first_boundary_descent'] for r in rows] == [7, 8, 12, 3, 3, 4, 14, 16], "[r['first_boundary_descent'] for r in rows] == [7, 8, 12, 3, 3, 4, 14, 16]")
    controls = [panel(x, q, sign) for q, sign, x in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27))]
    require(all((r['first_boundary_descent'] is None for r in controls)), "all((r['first_boundary_descent'] is None for r in controls))")
    cells = []
    for h, m, r in ((75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)):
        for x in (r + (1 << m) * i for i in range(4, 8)):
            for sign, y in ((1, x), (-1, 3 * (1 << h) - x)):
                cells.append(dict(h=h, sign=sign, x=str(y), phase=phase_identity(y, 3, sign)))
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(originals=rows, controls=controls, cells=cells), indent=2))
    print('PASS exact phase/carry identities, all original boundaries, native controls, and retained cells')

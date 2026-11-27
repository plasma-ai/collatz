"""Growth and increasing B/A do not give common positive Hankel sections.

This is an explicit abstract sequence, not a realized shortcut word. Its
integer prefix tolls lack the actual joint-clock constraints. It tests the
tempting extension of the TO positive-coefficient argument to all complete
words using only superexponential growth and asymptotic log comparability.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction
import json
HERE = Path(__file__).resolve().parent

def exponents(j):
    f = g = Fraction(0)
    T = 1
    while T < j:
        f += Fraction(min(max(j - T, 0), T), T)
        g += Fraction(min(max(j - 4 * T, 0), 4 * T), 4 * T)
        T *= 16
    U = j * f
    V = j * (g + 6)
    return (U.numerator // U.denominator, V.numerator // V.denominator)

def main():
    N = 4096
    rows = [exponents(j) for j in range(2 * N + 1)]
    require(rows[0] == (0, 0), 'simultaneous_pd_control: rows[0] == (0, 0)')
    min_gap = None
    zeros_a = zeros_b = 0
    examples = []
    for j in range(1, N + 1):
        U, V = rows[j]
        UU, VV = rows[2 * j]
        du = UU - 2 * U
        dv = VV - 2 * V
        require(du >= 0 and dv >= 0 and (du == 0 or dv == 0), 'simultaneous_pd_control: du >= 0 and dv >= 0 and (du == 0 or dv == 0)')
        zeros_a += du == 0
        zeros_b += dv == 0
        pU, pV = rows[j - 1]
        require(U >= pU and V - U >= pV - pU, 'simultaneous_pd_control: U >= pU and V - U >= pV - pU')
        gap = V - U - (pV - pU)
        min_gap = gap if min_gap is None else min(min_gap, gap)
        if j <= 12 or j in (16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
            examples.append(dict(j=j, U=U, V=V, double_U_defect=du, double_V_defect=dv))
    result = dict(checked=N, zero_A_minor_count=zeros_a, zero_V_defect_count=zeros_b, min_increment_V_minus_U=min_gap, examples=examples, is_actual_word=False)
    (OUT / 'simultaneous_pd_control.json').write_text(json.dumps(result, indent=1))
    print('4096 exact checks: no common strictly positive 2 by 2 Hankel section starting at 0.')
if __name__ == '__main__':
    main()

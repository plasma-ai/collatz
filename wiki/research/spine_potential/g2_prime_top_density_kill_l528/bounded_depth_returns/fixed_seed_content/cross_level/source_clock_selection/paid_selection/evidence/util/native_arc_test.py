"""First test of rotation-like balance from native two-arc geometry.

All sources below are finite ordinary cylinders. The infinite error tape is
a real control, never an infinite positive integer orbit.
"""
from shared import OUTPUT, need
import json
from fractions import Fraction as F
from pathlib import Path
HERE = OUTPUT
P, Q = (243, 128)

def period_error(code, phase):
    digits = [9 - code[(phase + j) % len(code)] for j in range(len(code))]
    beta = F(Q, P)
    return -sum((F(d, P) * beta ** j for j, d in enumerate(digits))) / (1 - beta ** len(code))

def main():
    code = [0, 0, 1, 1, 0]
    digits = [9 - e for e in code]
    k = len(code)
    deposit = sum((d * P ** (k - 1 - j) * Q ** j for j, d in enumerate(digits)))
    Y = deposit * pow(P ** k, -1, Q ** k) % Q ** k
    need(Y > 0, 'Y > 0')
    n = 36 * Y - 5
    z = n + 1
    etaY = Y + period_error([0, 0, 1, 1], 0)
    etaW = F(115, 128) * etaY
    data = []
    x = n
    for i, (e, d) in enumerate(zip(code, digits)):
        need(x == 36 * Y - 5, 'x == 36 * Y - 5')
        ynext = (P * Y - d) // Q
        need(Q * ynext == P * Y - d, 'Q * ynext == P * Y - d')
        expected = (P * x + (251 + 36 * e)) // Q
        word = ''
        for _ in range(7):
            word += str(x % 2)
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        need(word == ('1110110' if e == 0 else '1101110'), "word == ('1110110' if e == 0 else '1101110')")
        need(x == expected == 36 * ynext - 5, 'x == expected == 36 * ynext - 5')
        error = etaY * F(P, Q) ** i - Y
        need(error == period_error([0, 0, 1, 1], i), 'error == period_error([0, 0, 1, 1], i)')
        need(-F(9, 115) <= error <= -F(8, 115), '-F(9, 115) <= error <= -F(8, 115)')
        w = ynext - Y
        need(w > 0 and w % 115 == (17 if e == 0 else 79), 'w > 0 and w % 115 == (17 if e == 0 else 79)')
        ew = etaW * F(P, Q) ** i - w
        need(abs(ew) <= F(1, P), 'abs(ew) <= F(1, P)')
        need(0 <= ew <= F(1, P) if e == 0 else -F(1, P) <= ew <= 0, '0 <= ew <= F(1, P) if e == 0 else -F(1, P) <= ew <= 0')
        data.append(dict(i=i, X=36 * Y - 5, Y=Y, e=e, d=d, w=w, error_Y=error, error_w=ew, literal_word=word))
        Y = ynext
    factors = sorted({''.join(map(str, code[j:j + 2])) for j in range(k - 1)})
    need(factors == ['00', '01', '10', '11'], "factors == ['00', '01', '10', '11']")
    infinite_control = []
    for i in range(16):
        ey = period_error([0, 0, 1, 1], i)
        e = [0, 0, 1, 1][i % 4]
        ew = (115 * ey + (9 - e)) / 128
        need(abs(ew) <= F(1, P), 'abs(ew) <= F(1, P)')
        e2 = [0, 0, 1, 1][(i + 1) % 4]
        ey2 = period_error([0, 0, 1, 1], i + 1)
        ew2 = (115 * ey2 + (9 - e2)) / 128
        need(Q * ew2 == P * ew - (e2 - e), 'Q * ew2 == P * ew - (e2 - e)')
        infinite_control.append((i, e, ey, ew))
    result = dict(n=n, z=z, word='00110', rows=data, etaY=etaY, etaW=etaW, length_two_factors=factors, normalized_arcs=[[F(17, 115), F(17, 115) + F(1, P * 115)], [F(79, 115) - F(1, P * 115), F(79, 115)]], single_arc=[F(106, 115), F(107, 115)], real_periodic_error_control=infinite_control)
    (HERE / 'native_arc_test.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    print('finite ordinary source n=', n, 'shifted z=', z)
    print('code 00110, factors', factors)
    print('native arc geometry and integrality checked for all five blocks')
    print('exact transformed recurrence: 128 Y_next=243 Y-(9-e), Y=(X+5)/36')
    print('single arc [106/115,107/115], width1/115; no interval exclusion imported')
    print('PASS: finite native cylinder violates balance; infinite real error tape passes geometry but has no claimed integer part')
if __name__ == '__main__':
    main()

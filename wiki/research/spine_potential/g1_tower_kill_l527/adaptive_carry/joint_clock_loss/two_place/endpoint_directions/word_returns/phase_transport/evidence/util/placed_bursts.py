from local_checks import OUT, require
"""L3808 bursts after a fully paid word prefix of fixed original phase four."""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
HERE = OUT
from phase_tests import H, lg, val, price
from common import exponent

def run(K):
    h = 4
    base = exponent(K)
    choice = None
    for t in range(3 ** (h + 1)):
        D = base + t * (1 << K - 1)
        z = D - 1
        for Q in range(1, 5 * h + 1):
            if (3 * z - Q) % 2:
                continue
            G = (3 * z - Q) // 2
            if G % 2 != 1:
                continue
            raw = (1 << G) * ((1 << z) - 1) + 1
            if raw % 3 ** h or raw // 3 ** h % 3 == 0:
                continue
            choice = (D, z, G, Q, raw // 3 ** h)
            break
        if choice:
            break
    require(choice, 'placed_bursts:33: choice')
    D, z, G, Q, M = choice
    x0 = (M << h) - 1
    require(val(x0 + 1, 3) == 0 and val(x0 + 1, 2) == h, 'placed_bursts:36: val(x0 + 1, 3) == 0 and val(x0 + 1, 2) == h')
    x = 3 ** h * M - 1
    require(x == (1 << G) * ((1 << z) - 1), 'placed_bursts:40: x == (1 << G) * ((1 << z) - 1)')
    for _ in range(G):
        require(not x % 2, 'placed_bursts:42: not x % 2')
        x //= 2
    require(x == (1 << z) - 1, 'placed_bursts:44: x == (1 << z) - 1')
    for _ in range(z):
        require(x % 2, 'placed_bursts:46: x % 2')
        x = (3 * x + 1) // 2
    require(x == 3 ** z - 1, 'placed_bursts:48: x == 3 ** z - 1')
    for b in (0, 1, 0):
        require(x % 2 == b, 'placed_bursts:50: x % 2 == b')
        x = (3 * x + 1) // 2 if b else x // 2
    require(val(x + 1, 2) == K - 3 and val(x + 1, 3) == 0, 'placed_bursts:52: val(x + 1, 2) == K - 3 and val(x + 1, 3) == 0')
    m2 = (3 ** D + 7) // (1 << K)
    require(m2 << K - 3 == x + 1 and math.gcd(m2, 6) == 1, 'placed_bursts:54: m2 << K - 3 == x + 1 and math.gcd(m2, 6) == 1')
    C0 = (1 << G) - 1
    K0 = G + z
    require(3 ** h * M + C0 == 1 << K0, 'placed_bursts:57: 3 ** h * M + C0 == 1 << K0')
    require(C0 ** 1000 <= 1 << 951 * K0, 'placed_bursts:58: C0 ** 1000 <= 1 << 951 * K0')
    require(7 ** 1000 <= 1 << 951 * K, 'placed_bursts:59: 7 ** 1000 <= 1 << 951 * K')
    require(0 < Q <= 5 * h and 5 * G <= 3 * K0 - 1, 'placed_bursts:60: 0 < Q <= 5 * h and 5 * G <= 3 * K0 - 1')
    require(15 <= 3 * K - 1, 'placed_bursts:61: 15 <= 3 * K - 1')
    U1 = F(1 << K0, 3 ** h)
    P0 = (M + 1) * H(U1 - M)
    N = K0 + K
    require(P0 >= 1 << N, 'placed_bursts:65: P0 >= 1 << N')
    q0, qj = (F(-1, 3 ** h), F(-7, 1 << K))
    W, primitive_Q, gcd = price(M, m2, N, h + D, q0, qj)
    common = 3 ** h * (1 << K)
    U = int(common * (M + q0))
    V = int(common * (m2 + qj))
    main = 3 ** (h + D) * U
    residual = (V << N) - main
    require(gcd == math.gcd(main, residual) == 3 ** (h + D) * (1 << G + K), 'placed_bursts:75: gcd == math.gcd(main, residual) == 3 ** (h + D) * (1 << G + K)')
    require(main // gcd == (1 << z) - 1 and primitive_Q == 1, 'placed_bursts:76: main // gcd == (1 << z) - 1 and primitive_Q == 1')
    require(W == (M + 1) * 3 ** h * (1 << K), 'placed_bursts:77: W == (M + 1) * 3 ** h * (1 << K)')
    require(1 << N - 1 < W < 1 << N, 'placed_bursts:78: 1 << N - 1 < W < 1 << N')
    require(F(W, 1 << N) == 1 - F(1, 1 << z) + F(3 ** h + 1, 1 << G + z), 'placed_bursts:79: F(W, 1 << N) == 1 - F(1, 1 << z) + F(3 ** h + 1, 1 << G + z)')
    return dict(K=K, D=D, original_phase=h, original_w=0, G=G, clearance=Q, first_clock=K0, first_D=h, source_bits=lg(M), source_formula='M=(2^G*(2^(D-1)-1)+1)/3^4; x0=2^4*M-1', middle_bank=1, middle_phase=z, first_toll_formula='2^G-1', endpoint_formula='(3^D+7)/2^K', N=N, S=h + D, cut_source_price_bits=lg(P0), source_price_alone_excludes=True, balanced_source_center='-1/81', balanced_endpoint_center='-7/2^K', balanced_primitive_P='2^(D-1)-1', balanced_primitive_Q=1, balanced_price_formula='(M+1)*81*2^K', balanced_saving_less_than_one_bit=True, finite_word_pd_inequalities=True, scope='One ordinary integer for each complete two-edge control; M varies between controls')
if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    rows = [run(K) for K in (6, 8, 10)]
    (HERE / 'placed_bursts.json').write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(row, flush=True)

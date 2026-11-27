"""Original paid, pd, floor-preserving finite bursts at one fixed carry.

Symbolic family: w=000(111111110)^R, L=3+9R; choose k so
3^k-1 has w, u=1+43*2^(L+6)*v, n=2^k*u-1 and
m=43^2*2^L*v-1. Compare x=T^k(n) to the ORIGINAL paid m.
The synchronous auxiliary is y0=2^k*m with original slope 43/64.
Its state at k is (Delta,b)=(-k,-43/64), and its next L output bits
are odd, while the input expands. No divergent orbit is constructed.
"""
from pathlib import Path
from fractions import Fraction as F
import json, sys
from common import ASSETS, OUTPUT, require
from core import seed, word, T, d, Jless, A

def exponent(w):
    L = len(w)
    target = seed(w) + 1
    require(target % 8 == 1, 'defect_family.py: obligation 19')
    k = 0
    for h in range(3, L):
        mod = 2 ** (h + 1)
        if pow(3, k, mod) != target % mod:
            k += 2 ** (h - 2)
        require(pow(3, k, mod) == target % mod, 'defect_family.py: obligation 24')
    return (k, 2 ** (L - 2))

def main():
    out = []
    for R in (1, 2):
        w = [0] * 3 + ([1] * 8 + [0]) * R
        L = len(w)
        k, order = exponent(w)
        for mod3 in (0, 1):
            v = next((v for v in (1, 3, 5) if (pow(2, k, 3) * (1 + 43 * pow(2, L + 6, 3) * v) - 1) % 3 == mod3))
            u = 1 + 43 * 2 ** (L + 6) * v
            while k < 6 or 3 ** (3 * k) * u ** 3 > 2 ** (5 * k) or 3 ** k < 2 ** (k + L) * u ** 8:
                k += order
            p3 = 3 ** k
            n = 2 ** k * u - 1
            m = 43 ** 2 * 2 ** L * v - 1
            x = p3 * u - 1
            y = m
            q = p3 - 1
            b = -A
            aa = A / F(p3)
            require(d(n) == k and n % 3 == mod3 and Jless(m, n) and (d(m) == L), 'defect_family.py: obligation 40')
            require(y + 1 == aa * (x + 1) + b, 'defect_family.py: obligation 41')
            require(word(q, L) == w and word(x, L) == w, 'defect_family.py: obligation 42')
            require(3 ** (3 * k) * u ** 3 <= 2 ** (5 * k), 'defect_family.py: obligation 43')
            require(p3 >= 2 ** (k + L) * u ** 8, 'defect_family.py: obligation 44')
            y0 = 2 ** k * m
            b0 = 1 - 107 * 2 ** (k - 6)
            require(y0 + 1 == A * (n + 1) + b0, 'defect_family.py: obligation 47')
            Jn = 2 ** k * u ** 9
            for bit in w:
                require(x % 2 == bit and y % 2 == 1 and (x + 1 >= Jn), 'defect_family.py: obligation 50')
                x, y = (T(x), T(y))
            require(x + 1 >= Jn, 'defect_family.py: obligation 52')
            mu = F(3 ** (8 * R), 2 ** L)
            require(mu > 1, 'defect_family.py: obligation 54')
            row = dict(R=R, L=L, k=k, v=v, mod3=mod3, n_bits=n.bit_length(), source=str(m), initial_depth=k, full_Dn=3 * k, cut_delta=-k, cut_b='-43/64', output_depth=L, multiplier=str(mu), original_price=True, floor_through=k + L)
            out.append(row)
            print(row, flush=True)
    (OUTPUT / 'defect_family.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()

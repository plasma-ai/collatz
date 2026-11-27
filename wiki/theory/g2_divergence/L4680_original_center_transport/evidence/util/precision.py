"""The late-precision height scale at one ordinary integer original.

For any n>=1, t>=0, K>=1 with 2^(t+K)>n, the original center
zeta=n-2^(t+K) is negative, matches n to t+K bits, and has a negative
image under n's actual length-t word. Every negative rational center with
that contact has primitive height at least 2^(t+K)/n. Thus the least
original height lies between 2^(t+K)/n and 2^(t+K)-n+1.
This controls the precision scale; it does not supply a bound on K.
"""
from checks import require
from fractions import Fraction as F
import json
from transport import HERE, EV, val, height, v2f

def checked_case(n, p, sigma, t, K):
    x = n
    k = 0
    injection = 0
    for s in range(t):
        e = x % 2
        injection = p ** e * injection + sigma * e * 2 ** s
        k += e
        x = (p * x + sigma) // 2 if e else x // 2
    require(F(x) == F(p ** k * n + injection, 2 ** t), 'precision: obligation 23')
    require(2 ** (t + K) > n and K >= 1, 'precision: obligation 24')
    L = t + K
    center = F(n - 2 ** L)
    local = (p ** k * center + injection) / 2 ** t
    require(center < 0 and local < 0, 'precision: obligation 27')
    require(center.denominator == local.denominator == 1, 'precision: obligation 28')
    require(v2f(n - center) == L, 'precision: obligation 29')
    require(height(center) == 2 ** L - n + 1, 'precision: obligation 30')
    require(n * height(center) >= 2 ** L, 'precision: obligation 31')
    return dict(n=str(n), p=p, sigma=sigma, t=t, K=K, original_height_bits=height(center).bit_length(), local_center_negative=True)

def main():
    count = 0
    for p, sigma in ((3, 1), (3, -1), (5, 1)):
        for n in range(1, 501):
            checked_case(n, p, sigma, 0, n.bit_length())
            count += 1
            for extra, K in ((0, 1), (3, 4), (12, 9)):
                checked_case(n, p, sigma, n.bit_length() + extra, K)
                count += 1
    c = json.loads((EV / 'assets/circuits.json').read_text())
    n = int(c['final']['n'])
    rows = [checked_case(n, 3, 1, n.bit_length() + extra, K) for extra, K in ((0, 1), (100, 32), (1000, 128))]
    bounds = 0
    from math import gcd
    for n in range(1, 100):
        for u in range(1, 100):
            for v in range(1, 100, 2):
                if gcd(u, v) != 1:
                    continue
                L = val(n * v + u, 2)
                require(2 ** L <= n * v + u <= n * (u + v), 'precision: obligation 59')
                bounds += 1
    block_checks = 0
    for n in range(1, 501):
        x = n
        runs = 0
        was_odd = False
        for t in range(30):
            odd = x % 2 == 1
            if odd and (not was_odd):
                runs += 1
            if runs > 3:
                break
            x = (3 * x + 1) // 2 if odd else x // 2
            require((x + 1) ** 5 ** runs <= (n + 1) ** 8 ** runs, 'precision: obligation 73')
            was_odd = odd
            block_checks += 1
    out = dict(actual_word_checks=count, literal_original_cases=rows, primitive_lower_bound_checks=bounds, bounded_odd_run_checks=block_checks)
    (HERE / 'precision.json').write_text(json.dumps(out, indent=2) + '\n')
    print(out)
if __name__ == '__main__':
    main()

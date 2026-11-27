"""Exact controls for the source-one reduction and potential oscillation.

The conclusions for infinite families are proved in L3787 and L3791; these are finite
checks of the formulas, with every constructed bank an ordinary integer.
"""
import bootstrap
from checks import require
import json
import math
from pathlib import Path

def fixed_source():
    cycle = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'positive_cycle.json').read_text())
    steps = cycle['steps']
    count = 0
    for h in (1, 2, 3, 8, 16, 64):
        k = 1
        while 1 << k <= 3 ** h:
            k += 1
        require(k >= h, 'k >= h')
        for m in (1, 5, 7, 173, 475, 2 ** 128 + 1):
            if math.gcd(m, 6) != 1:
                continue
            c = (m << k) - 3 ** h
            require(c > 0 and math.gcd(c, 6) == 1, 'c > 0 and math.gcd(c, 6) == 1')
            require(c < m << k, 'c < m << k')
            close_k = (3 ** h * m).bit_length()
            close_c = (1 << close_k) - 3 ** h * m
            require(close_k >= h and close_c > 0 and (math.gcd(close_c, 6) == 1), 'close_k >= h and close_c > 0 and (math.gcd(close_c, 6) == 1)')
            require(m * 3 ** h << 99 * close_k + 1 > close_c ** 100, 'm * 3 ** h << 99 * close_k + 1 > close_c ** 100')
            count += 1
    for repetitions in (1, 2, 4, 16):
        history = steps * repetitions
        ds = [s['D'] for s in history]
        ks = [s['K'] for s in history]
        cs = [s['C'] for s in history]
        p, b = (sum(ds), 0)
        source = 3 ** p
        partial = source
        for d, k, c in zip(ds, ks, cs):
            p -= d
            term = 3 ** p * c << b
            require((term & -term).bit_length() - 1 == b, '(term & -term).bit_length() - 1 == b')
            partial += term
            b += k
            require((partial & -partial).bit_length() - 1 == b, '(partial & -partial).bit_length() - 1 == b')
        require(partial == 1 << sum(ks), 'partial == 1 << sum(ks)')
        require(p == 0, 'p == 0')
        prod_c = math.prod(cs)
        require(1 << 99 * sum(ks) > prod_c ** 100 << 880 * len(cs), '1 << 99 * sum(ks) > prod_c ** 100 << 880 * len(cs)')
        count += 1
    print(json.dumps(dict(test='source_one_and_cycle_prefixes', checks=count)), flush=True)

def eventual_power_period(base, modulus):
    seen = {}
    value = 1
    for exponent in range(10 * modulus + 1):
        if value in seen:
            return (seen[value], exponent - seen[value])
        seen[value] = exponent
        value = value * base % modulus
    raise AssertionError('Period search failed')

def oscillation():
    records = []
    for h in (2, 3, 5):
        for modulus in (1, 5, 8, 35, 97):
            r = 1
            up_mod = (1 << h + 1) * 3 * modulus
            pre, period = eventual_power_period(3, up_mod)
            d0 = max(h, pre)
            c_up = ((r << h) - pow(3, d0, up_mod)) % up_mod or up_mod
            require(math.gcd(c_up, 6) == 1, 'math.gcd(c_up, 6) == 1')
            up = []
            for j in (1, 2, 4):
                d = d0 + j * period
                n = 3 ** d + c_up >> h
                require(n << h == 3 ** d + c_up, 'n << h == 3 ** d + c_up')
                require(math.gcd(n, 6) == 1 and n % modulus == r % modulus, 'math.gcd(n, 6) == 1 and n % modulus == r % modulus')
                up.append((d, n.bit_length()))
            down_mod = 3 ** (h + 1) * 2 * modulus
            pre, period = eventual_power_period(2, down_mod)
            k0 = max(h, pre)
            c_down = (pow(2, k0, down_mod) - 3 ** h * r) % down_mod or down_mod
            require(math.gcd(c_down, 6) == 1, 'math.gcd(c_down, 6) == 1')
            down = []
            for j in (1, 2, 4):
                k = k0 + j * period
                m = ((1 << k) - c_down) // 3 ** h
                require(m > 0 and 1 << k == 3 ** h * m + c_down, 'm > 0 and 1 << k == 3 ** h * m + c_down')
                require(math.gcd(m, 6) == 1 and m % modulus == r % modulus, 'math.gcd(m, 6) == 1 and m % modulus == r % modulus')
                down.append((k, m.bit_length()))
            records.append(dict(h=h, modulus=modulus, c_up=c_up, c_down=c_down, up=up, down=down))
    print(json.dumps(dict(test='residue_matched_up_down', families=records)), flush=True)
if __name__ == '__main__':
    fixed_source()
    oscillation()

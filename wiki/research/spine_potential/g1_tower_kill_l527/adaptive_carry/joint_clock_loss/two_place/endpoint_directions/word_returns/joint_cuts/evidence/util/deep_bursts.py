"""Exact actual-pd bursts with toll 7; subsequent phase is not reset freely."""
from local_checks import require, OUT
from pathlib import Path
import json
import math
HERE = OUT

def exponent(K):
    target = (1 << K) - 7
    D = 0
    for j in range(3, K + 1):
        modulus = 1 << j + 1
        if pow(3, D, modulus) != target % modulus:
            D += 1 << j - 2
        require(pow(3, D, modulus) == target % modulus, 'pow(3, D, modulus) == target % modulus')
    D += 1 << K - 1
    require(pow(3, D, 1 << K + 1) == target % (1 << K + 1), 'pow(3, D, 1 << K + 1) == target % (1 << K + 1)')
    return D

def v2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1
rows = []
for K in range(6, 19):
    D = exponent(K)
    d = K - 3
    v = D - K + 2
    x0 = (3 ** v << d) - 1
    x = x0
    for _ in range(d):
        require(x & 1, 'x & 1')
        x = (3 * x + 1) // 2
    require(x == 3 ** (D - 1) - 1 and x % 2 == 0, 'x == 3 ** (D - 1) - 1 and x % 2 == 0')
    for bit in (0, 1, 0):
        require(x % 2 == bit, 'x % 2 == bit')
        x = (3 * x + 1) // 2 if bit else x // 2
    require(v2(x + 1) == d, 'v2(x + 1) == d')
    m = 3 ** D + 7 >> K
    require(x + 1 == m << d and math.gcd(m * 7, 6) == 1, 'x + 1 == m << d and math.gcd(m * 7, 6) == 1')
    require(5 * 3 <= 3 * K - 1 and 7 ** 1000 <= 1 << 951 * K, '5 * 3 <= 3 * K - 1 and 7 ** 1000 <= 1 << 951 * K')
    Dnext = K - 2
    next_K = v2(3 ** Dnext * m + 7)
    rows.append(dict(K=K, D=D, depth=d, initial_phase=D - 1, terminal_phase=d, next_D=Dnext, next_K=next_K, bank_bits=m.bit_length(), input_bits=x0.bit_length(), original_source_changes=True))
modular = []
for K in (32, 64, 128, 256):
    D = exponent(K)
    modular.append(dict(K=K, D=str(D), depth=K - 3, exact_modulus_bits=K + 1, huge_bank_materialized=False))
result = dict(actual_word=[0, 1, 0], toll=7, source_outside_bank=1, replayed=rows, symbolic_modular_probes=modular, scope='Each row has its own positive integer source; no infinite orbit is asserted.')
(HERE / 'deep_bursts.json').write_text(json.dumps(result, indent=2) + '\n')
for row in rows:
    print({k: row[k] for k in ('K', 'D', 'depth', 'next_D', 'next_K', 'bank_bits')}, flush=True)
print('all exact parity, depth, floor and phase-coupling checks passed', flush=True)

"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
import json, math, sys
import guarded as base
P = 243
Q = 128

def witness(M, s):
    b = (M & -M).bit_length() - 1
    odd = M >> b
    mod = math.lcm(odd, 115)
    r115 = (98 - s) * pow(256, -1, 115) % 115
    a = P * P * pow(Q * Q, -1, mod) % mod
    c = (P - Q) * s * pow(Q * Q, -1, mod) % mod
    x = r115
    seen = {}
    orbit = []
    while x not in seen:
        seen[x] = len(orbit)
        orbit.append(x)
        x = (a * x + c) % mod
        if not x % 115 == r115:
            raise ValueError('evidence obligation failed')
    period = len(orbit) - seen[x]
    length = 2 * period
    pow2 = 2 ** (b + 7 * length + 6)
    r2 = -s * pow(P + Q, -1, pow2) % pow2
    mu = r2 + pow2 * ((x - r2) * pow(pow2, -1, mod) % mod)
    if not (mu > 0 and mu % 115 == r115):
        raise ValueError('evidence obligation failed')
    initial = mu
    ss = s
    nu0 = 256 * mu + s
    nu = nu0
    for _ in range(length):
        z = P * mu + ss
        if not (z % Q == 0 and z // Q % 2 == 1):
            raise ValueError('evidence obligation failed')
        mu = z // Q
        ss = -ss
        nn = 256 * mu + ss
        if not (P * mu + ss) % 64 == 0:
            raise ValueError('evidence obligation failed')
        if not (nn >= 98 and nn % 115 == 98 and (nn % 128 in (1, 127))):
            raise ValueError('evidence obligation failed')
        if not base.literal(nu) == nn:
            raise ValueError('evidence obligation failed')
        nu = nn
    if not (ss == s and mu > initial and (mu % M == initial % M)):
        raise ValueError('evidence obligation failed')
    n0 = (18 * nu0 - 269) // 115
    n1 = (18 * nu - 269) // 115
    if not (18 * nu0 - 269 == 115 * n0 and 18 * nu - 269 == 115 * n1 and (n0 > 1)):
        raise ValueError('evidence obligation failed')
    return {'modulus': M, 'sign': s, 'return_length': length, 'mu': str(initial), 'mu_target': str(mu), 'source_n': str(n0), 'target_n': str(n1), 'binary_guard_exponent': b + 7 * length + 6, 'odd_modulus': mod, 'progression_step': str(pow2 * mod)}
records = [witness(M, s) for M in (1, 2, 3, 4, 5, 7, 8, 9, 16, 23, 53, 64, 115, 371) for s in (-1, 1)]
json.dump({'standing': 'finite tests of the symbolic general-M proof', 'witnesses': records}, open(O / 'quasipolynomial_test.json', 'w'), indent=2)
print('PASS', len(records), 'complete ordinary paths; longest return path', max((r['return_length'] for r in records)))

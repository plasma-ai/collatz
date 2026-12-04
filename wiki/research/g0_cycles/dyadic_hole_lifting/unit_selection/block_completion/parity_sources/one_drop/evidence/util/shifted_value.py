"""Exact rational verification of the shifted-value UOD counterexample.

No floating-point arithmetic or large orbit expansion. Logarithms are enclosed
by rational atanh series with a proved geometric tail. The suffix determines
the required residue independently of the repeated prefix.
"""
from obligations import require
from pathlib import Path
import json
import math
import gmpy2 as g

def log_interval(z, terms=1024):
    z = g.mpq(z)
    z2 = z * z
    power = z
    total = g.mpq(0)
    for j in range(terms):
        total += 2 * power / (2 * j + 1)
        power *= z2
    tail = 2 * power / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)
path = Path(__file__).resolve().parents[1] / 'assets' / 'shifted_witness.json'
data = json.loads(path.read_text())
K, E = (data['K'], data['E'])
ln2l, ln2u = log_interval(g.mpq(1, 3))
ln3l, ln3u = log_interval(g.mpq(1, 2))
require(E * ln2l - K * ln3u > 0, 'exact obligation: E * ln2l - K * ln3u > 0')
alpha_l, alpha_u = (ln3l / ln2u, ln3u / ln2l)
require(0 < E - K * alpha_u <= E - K * alpha_l < g.mpq(1, K), 'exact obligation: 0 < E - K * alpha_u <= E - K * alpha_l < g.mpq(1, K)')
lo, hi = (alpha_l, alpha_u)
p0, p1, q0, q1 = (0, 1, 1, 0)
for j in range(data['cf_index'] + 1):
    a = int(g.floor(lo))
    require(a == int(g.floor(hi)), 'exact obligation: a == int(g.floor(hi))')
    p, q = (a * p1 + p0, a * q1 + q0)
    p0, p1, q0, q1 = (p1, p, q1, q)
    lo, hi = (1 / (hi - a), 1 / (lo - a))
require((p, q) == (E, K), 'exact obligation: (p, q) == (E, K)')
require(math.gcd(E, K) == 1, 'exact obligation: math.gcd(E, K) == 1')
require(K == 4 * data['mc'] + 1, "exact obligation: K == 4 * data['mc'] + 1")
require(E == 6 * data['mc'] + data['k'], "exact obligation: E == 6 * data['mc'] + data['k']")
require(data['k'] > 3 and data['mc'] > 3, "exact obligation: data['k'] > 3 and data['mc'] > 3")
suffix = data['final_climb_blocks']
require(suffix == [[1, 1, 1, 3], [3, 1, 1, 1]], 'exact obligation: suffix == [[1, 1, 1, 3], [3, 1, 1, 1]]')
mod = 3 ** 6
residues = []
for incoming in range(3):
    x = incoming
    for block in suffix:
        for e in block:
            x = (3 * x + 1) * pow(2, -e, mod) % mod
    x = (3 * x + 1) * pow(2, -data['k'], mod) % mod
    residues.append((x + 1) % mod)
require(residues == [243, 243, 243], 'exact obligation: residues == [243, 243, 243]')
require(1 + sum(map(len, suffix)) == 9, 'exact obligation: 1 + sum(map(len, suffix)) == 9')
require(pow(2, data['k'], mod) == pow(2, data['k'] % (2 * 3 ** 5), mod), "exact obligation: pow(2, data['k'], mod) == pow(2, data['k'] % (2 * 3 ** 5), mod)")
require(data['prefix_block'][:3] == [1, 1, 1], "exact obligation: data['prefix_block'][:3] == [1, 1, 1]")
require(data['v3_x0_plus_one'] == 5 and data['v3_x3_plus_one'] == 8, "exact obligation: data['v3_x0_plus_one'] == 5 and data['v3_x3_plus_one'] == 8")
report = dict(exact_log_terms=1024, continued_fraction_index=data['cf_index'], K_digits=len(str(K)), k_mod_486=data['k'] % 486, positive=True, primitive=True, suffix_rows=9, x0_plus_one_mod_729=243, v3_x0_plus_one=5, v3_x3_plus_one=8)
(Path(__file__).resolve().parents[1] / 'output' / 'shifted_value.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report))

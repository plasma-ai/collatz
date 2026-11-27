"""Exact replay of the separated second-run obstruction and its sharp case."""
from paths import OUT, ASSETS
import json
import sys
from fractions import Fraction as F
from pathlib import Path
base = OUT
from core import counts, affine
from heads import heads, forward_rational

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)
targets = json.loads((base / 'second_run.json').read_text())
for row in targets:
    J = row['J']
    a, b = counts(J)
    v = row['v']
    d = row['d']
    check(J and J[0] != 'o', 'reduced zero head')
    check(forward_rational(J, 0) == F(3) ** v * F(2) ** (d - v - 2), 'monomial target')
    check(b == v + 2 - d, 'exact denominator')
    _, offset = affine(J)
    check(offset * (1 << b) >= 3 ** max(0, a - 1), 'first positive offset lower bound')
    check(a <= v + 1 and row['gain'] <= 0, 'no positive inner gain')
E = 'u' + 'p' * 7 + 'u'
aE, bE = counts(E)
Fword = next((W for a, b, W in heads(forward_rational(E, 0), 0) if aE - a == -6))
J = 'uopoopopoppp'
v = 11
t = -17
checks = []
for s in (17, 18, 32, 128):
    B = 'u' + 'o' * s + E
    D = J + 'o' * (s + t) + Fword
    check(forward_rational(B, 0) == forward_rational(D, 0), 'uniform second-run equality')
    aB, bB = counts(B)
    aD, bD = counts(D)
    check(bB == bD and aD - aB == -6, 'loss of six ternary factors')
    checks.append(dict(s=s, gain=aD - aB))
for s in (1, 2, 17, 128):
    for v in range(s + 1):
        J = 'u' + 'o' * v
        check(J + 'o' * (s - v) + E == 'u' + 'o' * s + E, 'zero-gain split')
out = dict(E=E, F_word=Fword, J='uopoopopoppp', target='3^11 / 2^19', nontrivial_uniform_examples=checks, positive_inner_gain=False, theorem_scope='normalized separated odd-run matching, not all recursive grammars')
(base / 'second_run_replay.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))

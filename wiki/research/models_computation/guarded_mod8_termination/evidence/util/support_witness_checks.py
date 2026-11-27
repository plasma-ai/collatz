"""Replay retained chain witnesses and construction parameters exactly.

The finite scope is specified by support_chain_inputs.json and the explicit
two-segment witness. No asymptotic theorem is inferred from these checks.
"""

import json
from pathlib import Path

import carry_chain as cc
from support_checks_common import CHECKER, require

HERE = Path(__file__).resolve().parent.parent
ASSETS = HERE / 'assets'
INPUTS = json.loads((ASSETS / 'support_chain_inputs.json').read_text())

for key, filename in (
    ('six_state_chains', 'carry_chain_results.json'),
    ('three_residue_chains', 'mod3_chain_results.json'),
    ('residue_bases', 'cyclic_support_results.json'),
    ('periodic_preimages', 'preimage_period_results.json'),
):
    rebuilt = json.loads((HERE / 'output' / filename).read_text())
    require(rebuilt == INPUTS[key], 'fresh replay matches the retained ' + key)

require([x['L'] for x in INPUTS['six_state_chains']] == [1, 2, 3, 4],
        'complete six-state chain domain')
require([x['L'] for x in INPUTS['three_residue_chains']] == [1, 2, 3, 4],
        'complete three-residue chain domain')
require([x['L'] for x in INPUTS['residue_bases']] == [1, 2, 3, 4, 8, 12, 20],
        'complete residue-span domain')
require([x['target_word'] for x in INPUTS['periodic_preimages']]
        == ['0', '1', '010', '0011', '0010011'], 'complete periodic-preimage domain')

for n in range(1, 8192):
    word = bin(n)[2:]
    require(cc.x6_value(word) == cc.matrix_value(word), 'six-state value formula')

witness = json.loads((ASSETS / 'two_segment_chain.json').read_text())
sigma = witness['sigma']
require(sigma == '10110110110' * 4, 'declared two-segment parity word')
m = len(sigma)
A = 3 ** sigma.count('1')
gamma = 0
for i, bit in enumerate(sigma):
    if bit == '1':
        gamma = 3 * gamma + 2 ** i
require((m, A, gamma) == (witness['m'], witness['A'], witness['gamma']),
        'affine parameters recomputed from parities')
xs = witness['x']
tt = witness['t']
r = witness['r']
require(xs == [r + (tt << (2 * m)), witness['c1'] + A * (tt << m),
               witness['c2'] + A * A * tt], 'three integer endpoints')
require(witness['c1'] * 2 ** m == A * r + gamma, 'first affine numerator')
require(witness['c2'] * 2 ** (2 * m) == A * A * r + gamma * (A + 2 ** m),
        'second affine numerator')
require(tt == witness['tau'] * 2 ** (witness['F'] + witness['s'])
        + 2 ** witness['s'] * witness['v'] + witness['rho'], 'free-bit construction')
values = [cc.matrix_value(bin(x)[2:]) for x in xs]
require(values == witness['Y_X6'] == [1136, 1049831, 274877908543],
        'strictly increasing full natural matrix values')
require([x.bit_length() for x in xs] == [633, 633, 634], 'endpoint lengths')
require([cc.zero_parity(x) for x in xs] == [1, 1, 1], 'accepted endpoint parities')
for window in witness['windows']:
    require((xs[window['endpoint']] >> window['bit']) % 2 ** window['width']
            == window['value'], 'forced finite window')
n = xs[0]
lowest = n
for i, bit in enumerate(sigma * 2):
    require(n > 0 and n % 3 != 0 and cc.guarded(n), 'positive unit and E4 guard')
    require(n % 2 == int(bit), 'specified shortcut parity')
    lowest = min(lowest, n)
    n = cc.T(n)
    if i + 1 == m:
        require(n == xs[1], 'first segment endpoint')
require(n == xs[2] and n % 3 != 0 and cc.guarded(n), 'last guarded unit endpoint')
require(lowest == witness['min_chain_point'], 'minimum along the chain')
require(all(x % 2 ** witness['s'] == r % 2 ** witness['s'] for x in xs),
        'common low suffix')

raise SystemExit(CHECKER.finish())

"""Exact certificates for the two-state half-target construction.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11062_two_state_half_targets/evidence/main.py

Checks every positive target word, affine identity, ordinary local block and
selected rational cyclic control. Standard-library exact integers/Fraction;
inputs are assets/targets.json and L11060's assets/template.json. A few seconds,
no files written. Universal cyclic selection is proved in the owning proof,
not inferred from the finite controls. No independent review is claimed.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
GSTAR = 1004872583
L = 848*GSTAR


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def numerator(word, forcing=None):
    if forcing is None:
        forcing = [1]*len(word)
    num, clock = 0, 0
    for e, f in zip(word, forcing, strict=True):
        num, clock = 3*num+f*2**clock, clock+e
    return num


def follow(start, word):
    cur = start
    for e in word:
        value = 3*cur+1
        need(value.denominator % 2 == 1 and value > 0, 'positive odd-denominator transport')
        p = value.numerator
        valuation = (p & -p).bit_length()-1
        need(valuation == e, 'exact prescribed odd-step valuation')
        cur = value/2**e
    return cur


def source_constants():
    path = HERE.parent.parent/'L11060_anticycle_conductor_resonance/evidence/assets/template.json'
    template = json.loads(path.read_text())
    alpha, states = template['alpha'], template['states']
    need(len(alpha) == 21 and sum(alpha) == 36, 'literal source totals')
    Q = numerator(alpha, [1+2**abs(h) for h, _ in states[:-1]])
    need(Q == 560836332719 and Q+5*(2**36-3**21) == L, 'source block constant')
    need(L == 852131950384 and GSTAR == 11*13*191*36791, 'full integer factors')
    # The precise mod-53 argument consumed from L11060.
    y, x = 2*pow(3, -1, 53) % 53, pow(2, 36, 53)*pow(3, -21, 53) % 53
    need(pow(y, 13, 53) == 1 and all(pow(y, k, 53) != 1 for k in range(1, 13)),
         'order of fixed-edge slope modulo 53')
    need(pow(x, 13, 53) == 23 and pow(23, 2, 53) == 52 and pow(23, 4, 53) == 1,
         '53 in the conductor requires block count divisible by four')
    need(2**40-3**25 == 251*GSTAR and F(16*L, 2**40-3**25) == F(13568, 251),
         'all-four source fixed point remains nonordinary')
    # Shared two words are taken from the actual zero-height source cut.
    source = template['source_word']
    half = source[37:]+source[:12]
    other = source[12:37]
    need(len(half) == len(other) == 25 and sum(half) == sum(other) == 40,
         'source zero-height split has equal clocks')
    return half, other


def check_system(system):
    parameter = system['parameter']
    gamma = F(system['gamma_numerator'], system['gamma_denominator'])
    offsets = system['offsets']
    need(gamma == F(171+251*parameter, 13568), 'exact affine coefficient')
    expected = {
        121: {(4, -10): -4, (4, -4): -10, (5, -10): -10, (5, -4): -10},
        117: {(4, -6): 0, (4, 0): -6, (5, -6): 0, (5, 0): -6,
              (6, -6): -6, (6, 0): -6},
    }[parameter]
    need(offsets == ([111-parameter, 117-parameter]), 'complete offset set')
    found = {}
    for row in system['transitions']:
        l, d, dn, word = (row[k] for k in ['fixed_edges', 'from', 'to', 'word'])
        n, b = 21+l, 36+l
        key = (l, d)
        need(key not in found and key in expected and dn == expected[key], 'exact transition table')
        need(len(word) == n and sum(word) == b and min(word) >= 1, 'positive target word domain')
        rho = numerator(word)
        need(rho == row['rho'] == gamma*2**l*L+2**b*(dn-1)-3**n*(d-1),
             'target numerator equals affine transition')
        found[key] = row
        # A complete ordinary local block with a next boundary divisible by 16.
        # The next-boundary integrality is imposed by one exact dyadic class.
        modulus = 2**(b+4)
        N = (-2**l*GSTAR*pow(3**n, -1, modulus)) % modulus
        Nn = F(3**n*N+2**l*GSTAR, 2**b)
        need(N > 0 and Nn.denominator == 1 and int(Nn) % 16 == 0, 'ordinary source local closure')
        need(N % 2**(l+1) == 2**l and N % 16 == 0, 'exact boundary two-adic valuation')
        z, zn = gamma*848*N+d-1, gamma*848*Nn+dn-1
        need(z.denominator == zn.denominator == 1 and int(z) % 2 == int(zn) % 2 == 1,
             'ordinary odd target boundaries')
        need(follow(z, word) == zn, 'complete ordinary local target transport')
    need(set(found) == set(expected), 'all required transitions present')
    return gamma, found


def check_cycle(ls, system, gamma, transitions):
    t, a = 21*len(ls)+sum(ls), 36*len(ls)+sum(ls)
    D = 2**a-3**t
    need(len(ls) % 2 == 1 and D > 0, 'rational control in positive odd-block domain')
    # Compose X -> lambda X + mu exactly, without relying on a saved numerator.
    slope, offset = F(1), F(0)
    for l in ls:
        lam = F(3**(21+l), 2**(36+l))
        slope, offset = lam*slope, lam*offset+F(L, 2**36)
    X = offset/(1-slope)
    closed_states = []
    for start in system['offsets']:
        d = start
        for l in ls:
            d = transitions[l, d]['to']
        if d == start:
            closed_states.append(start)
    need(len(closed_states) == 1, 'reset gives a unique periodic state path')
    d = closed_states[0]
    z = gamma*X+d-1
    curX, curz, word = X, z, []
    for l in ls:
        row = transitions[l, d]
        curX = (3**(21+l)*curX+2**l*L)/2**(36+l)
        curz = follow(curz, row['word'])
        d = row['to']
        need(curz == gamma*curX+d-1, 'same-source target at every boundary')
        word.extend(row['word'])
    need(curX == X and curz == z and d == closed_states[0], 'complete target seam')
    need(len(word) == t and sum(word) == a and a < 2*t, 'target half totals and nonfixed clock')
    need(z == F(numerator(word), D) and z > 0, 'closed positive target numerator')
    need(X.denominator != 1, 'control retains its missing ordinary S')


def main():
    evidence_parser(__doc__).parse_args()
    shared = source_constants()
    data = json.loads((HERE/'assets/targets.json').read_text())
    need([s['parameter'] for s in data['systems']] == [121, 117], 'two systems in declared order')
    for system in data['systems']:
        gamma, transitions = check_system(system)
        ds = system['offsets']
        need(transitions[4, ds[0]]['word'] == shared[0]
             and transitions[4, ds[1]]['word'] == shared[1], 'shared alternating source words')
        orders = ([[4, 4, 5], [4, 5, 4, 5, 4, 5, 4]] if system['parameter'] == 121
                  else [[4, 4, 4, 4, 6], [4, 6, 4, 4, 4], [4, 4, 4, 5, 6]])
        for ls in orders:
            check_cycle(ls, system, gamma, transitions)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

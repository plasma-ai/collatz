"""Exact author evidence for the one-exception S conductor.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2729_one_exception_s_conductor/evidence/main.py

Reads assets/anticycle.json and the literal L2728 word. Checks every finite
edge and block datum used in the infinite proof, representative physical
words, the order-factor countercontrols and native integer cycles. Uses
exact integers/Fractions and retained closed-word formulas; under a minute,
512 MiB, no writes. The prose proof supplies the infinite quantifier.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]/'research/g0_cycles/full_u_weighted_selection/evidence/util'))
from model import closed_word, core, norm, primitive, profile, rho

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def affine(states, alpha):
    p, r, q = 1, 1, 0
    for (h, _), a in zip(states, alpha):
        p, q, r = 3*p, 3*q+(1+2**abs(h))*r, 2**a*r
    return p, r, q


def block(states, alpha, padding):
    return [states[0]]*padding+states, [1]*padding+alpha


def circuit(states, alpha, order):
    ss, aa = [states[0]], []
    for i, bit in enumerate(order):
        bs, ba = block(states, alpha, 11+bit)
        sign = (-1)**i
        need(ss[-1] == tuple(sign*z for z in bs[0]), 'block entry matches reflected state')
        ss.extend(tuple(sign*z for z in s) for s in bs[1:])
        aa.extend(ba)
    w1 = [a+max(-ss[i+1][0], 0)-max(-ss[i][0], 0) for i, a in enumerate(aa)]
    w2 = [a+max(ss[i+1][0], 0)-max(ss[i][0], 0) for i, a in enumerate(aa)]
    return tuple(w1+w2), ss, aa


def check_word(states, alpha, order):
    w, ss, aa = circuit(states, alpha, order)
    p = profile(w)
    need(primitive(w) and min(w) > 0 and all(e % 2 for e in w), 'primitive legal all-odd physical word')
    need(p['alpha'][:p['t']] == aa and p['h'][:p['t']] == [s[0] for s in ss[:-1]],
         'actual half heights and alpha match the prescribed anticycle')
    need(p['U'][:p['t']] == [s[1] for s in ss[:-1]] and all(u.denominator == 1 for u in p['U']),
         'literal physical cycle has full integer U')
    need(set(map(abs, p['h'])) == {2, 4, 6, 8, 10, 12} and min(p['x']) > 6,
         'changing heights and uniform physical lower bound')
    need(3**p['t'] < 2**p['a'] < 4**p['t'] and any(s.denominator > 1 for s in p['S']),
         'positive band and missing ordinary S')
    return p


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE/'assets/anticycle.json').read_text())
    states, alpha = [tuple(s) for s in data['states']], data['alpha']
    need(len(alpha) == 16 and sum(alpha) == 32 and len(states) == 17, 'unpadded half totals')
    need(states[0] == (4, 15) and states[-1] == (-4, -15), 'antiperiodic boundary states')
    for (h, u), (hh, v), a in zip(states, states[1:], alpha):
        e, ee = a+max(-hh, 0)-max(-h, 0), a+max(hh, 0)-max(h, 0)
        need(2**a*v == 3*u+2**max(-h, 0)-2**max(h, 0), 'exact U edge')
        need(e > 0 and ee > 0 and e % 2 and ee % 2, 'both physical edge exponents positive and odd')
    need(2*15 == 3*15+1-16, 'fixed alpha-one padding edge')
    p0, r0, q0 = affine(states, alpha)
    need((p0, r0, q0) == (43046721, 4294967296, 66919948177), 'unpadded S affine data')
    a_states, a_alpha = block(states, alpha, 11)
    b_states, b_alpha = block(states, alpha, 12)
    p, r, q = affine(a_states, a_alpha)
    P, R, Q = affine(b_states, b_alpha)
    need((p, r, q) == (7625597484987, 8796093022208, 265188496472939), 'A block data')
    need((P, R, Q) == (22876792454961, 17592186044416, 660012150190657), 'B block data')
    need(p == 3**27 and r == 2**43 and P == 3*p and R == 2*r and Q == 17*p+2*q,
         'one-edge block extension formulas')
    kappa = (p-r)*Q-(P-R)*q
    need(kappa == p*2**11*(17*(p0-r0)-q0) == -2173958104773483964306685952,
         'explicit nonzero commutator')
    need(core(kappa) == 26852353 and r > p and 2*r**3-3*p**3 > core(kappa),
         'uniform conductor exclusion constants')
    fixed = F(q, r-p)
    need(F(p*fixed+q, r) == fixed and P > R and F(P*fixed+Q, R) > fixed,
         'block boundary monotonicity above A fixed point')
    physical = []
    for bs, ba in ((a_states, a_alpha), (b_states, b_alpha)):
        S = fixed
        for (h, u), a in zip(bs, ba):
            physical.extend(((S+u)/2**(1+max(-h, 0)), (S-u)/2**(1+max(h, 0))))
            S = (3*S+1+2**abs(h))/2**a
    need(min(physical) == F(7738470731707, 1170495537221) > 6,
         'every within-block physical phase has the claimed lower bound')
    for J in (3, 5, 7, 9, 11):
        pr = check_word(states, alpha, [0]*(J-1)+[1])
        D = 2*r**J-3*p**J
        need((pr['t'], pr['a'], pr['D']) == (27*J+1, 43*J+1, D), 'family totals and conductor')
        need(pr['w'].count(7) == J and len(pr['w']) == 54*J+2, 'primitivity marker count')
        diff = pr['S'][27]-pr['S'][0]
        need(diff == F(r**(J-2)*kappa, D) and norm(diff) == F(core(kappa), D) < 1,
             'one-exception difference and strict normalized cut')
        if J == 3:
            literal = json.loads((HERE.parents[1]/'L2728_full_u_positive_triple_obstruction/evidence/assets/word.json').read_text())
            need(pr['w'] == tuple(literal), 'J=3 equals the literal positive-triple obstruction word')
    pr = check_word(states, alpha, [0, 0, 1, 0, 0, 0, 1])
    extra = 22116797153582935734715250566788514007616981747605075
    need((pr['t'], pr['a']) == (191, 303), 'multiple-exception test totals')
    need(norm(pr['S'][27]-pr['S'][0]) == F(26852353*extra, pr['D']) < 1,
         'multiple exceptions contribute a nontrivial order factor')
    xs, z = [], F(1721)
    for bit in (0, 0, 1, 1, 1):
        xs.append(z)
        z = (9*z+466)/8 if bit else (3*z+233)/4
    need(xs == [1721, 1349, 1070, 1262, 1478] and z == xs[0], 'integral changed-forcing affine circuit')
    delta, kk = 4**2*8**3-3**2*9**3, (3-4)*466-(9-8)*233
    need(delta == 1631 and kk == -699 and kk % delta, 'unrestricted-order commutator divisibility is false')
    for mul, forcing, word in ((3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)),
                               (5, 1, (1, 4)), (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3))):
        xs = closed_word(word, mul, forcing)
        need(all(x > 0 and x.denominator == 1 for x in xs), 'native positive ordinary cycle')
        pp, rr, qq = mul, 2**word[0], forcing
        PP, RR, QQ = mul**(len(word)-1), 2**sum(word[1:]), forcing*rho(word[1:], mul)
        kk, dd = (pp-rr)*QQ-(PP-RR)*qq, RR*rr-PP*pp
        need(xs[1]-xs[0] == F(kk, dd) and norm(xs[1]-xs[0], (2, mul)) >= 1,
             'native difference identity retains its integral norm bound')
    print('One-exception identity, infinite-family inputs and order/native controls passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

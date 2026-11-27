"""Attack tests: exact cylinders, conductor dependence and scalar cone.

Exact retained source and arithmetic checks; no orbit census.
"""
from paths import ASSETS, write_result
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, log2
import json
import sys

from paths import BASE
JC = BASE / 'source_transport/repeated_rows/joint_clocks/evidence'
sys.path.insert(0, str(JC / 'util'))
sys.path.insert(0, str(BASE / 'evidence/util'))
from relocation import rotated_build
from balanced_kernel import parameters, sum_prefix_certificate


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def v2(x):
    x = abs(x)
    need(x != 0, 'nonzero valuation')
    return (x & -x).bit_length() - 1


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def normal_numerator(word):
    R = A = 0
    for ell in word:
        R = 3*R + (1 << A)
        A += ell
    return R, A


def fixture_cylinders():
    fixtures = json.loads((JC / 'assets/sources.json').read_text())
    counts = dict(sources=0, odd_rational_phases=0, one_edge_residues=0,
                  normal_seed_paths=0, high_terminal_paths=0,
                  eligible_high_terminal_paths=0, full_sum_nonintegral=0)
    examples = []
    for row in fixtures:
        H, gamma, rev = row['H'], row['gamma'], set(row['rev'])
        beta = gamma*2
        t, B = len(beta), 1 << H
        c = B-1
        pr, literal = rotated_build(H, beta, rev)
        W = [l-B*s for l, s in pr]
        S = [l+B*s for l, s in pr]
        f = lcm(*(x.denominator for pair in pr for x in pair))
        d = (W[0]/c).denominator
        # These are the actual reduced difference numerators, before scaling f.
        V = [w*d/c for w in W]
        need(all(x.denominator == 1 for x in V), 'one actual denominator')
        V = [int(x) for x in V]
        need(all(gcd(abs(x), d) == 1 for x in V), 'reduced states')
        counts['sources'] += 1
        counts['full_sum_nonintegral'] += S[0].denominator != 1
        for j, alpha in enumerate(beta):
            nxt = (j+1) % t
            eps = -1 if j in rev else 1
            need(all(x.numerator % 2 and x.denominator % 2 for x in pr[j]), 'odd rational pair')
            need(3*V[j]-d == eps*(1 << alpha)*V[nxt], 'full difference step')
            need(v2(3*V[j]-d) == alpha, 'exact terminal exponent')
            need(residue(W[j], 1 << alpha) == c*pow(3, -1, 1 << alpha) % (1 << alpha), 'cylinder before ordinary cancellation')
            counts['odd_rational_phases'] += 2
            counts['one_edge_residues'] += 1
            if not 0 < 3*V[j] < d or j in rev:
                continue
            # Follow the actual normal seed excursion to its first reversal.
            inds = []
            q = j
            while True:
                inds.append(q)
                if q in rev:
                    break
                q = (q+1) % t
                need(q != j, 'a reversal is present')
            word = [beta[i] for i in inds]
            R, A = normal_numerator(word)
            m = len(word)
            out = V[(q+1) % t]
            need(out > 0 and d*R == 3**m*V[j] + (1 << A)*out, 'whole normal cylinder')
            modulus = 1 << (A+1)
            need((3**m*V[j]-d*R) % modulus == (1 << A), 'odd terminal cylinder')
            counts['normal_seed_paths'] += 1
            counts['high_terminal_paths'] += word[-1] > H
            counts['eligible_high_terminal_paths'] += word[-1] > H and 3*out >= d
            if len(examples) < 6:
                examples.append(dict(H=H, f=f, d=d, seed=V[j], word=word, output=out,
                                     full_sum_den=S[0].denominator,
                                     raw_difference_den=W[0].denominator))
    return dict(counts=counts, examples=examples)


def cone_tests():
    rows = []
    base_checks = []
    for J in range(1, 2049):
        p, q = 3**J+2**J, 3**J
        # Direct backwards reference, independent of its closed form.
        pp, qq = 5, 3
        for _ in range(J-1):
            pp, qq = 2*pp+qq, 3*qq
        need((pp, qq) == (p, q), 'single-two reference')
        H = 2*J
        m = (7*J)//2
        for g in (1, 7, 21, 255):
            upper_pass = (1 << (m+1))*g < (1 << H)*p
            lower_pass = 3**m*p > q*(1 << (m+H+2))*g
            if J % 2 == 0 and J >= 256:
                need(upper_pass and lower_pass and m >= J+1, 'uniform residual cone witnesses')
            if J in (64, 128, 256, 512, 1024, 2048):
                rows.append(dict(J=J,H=H,m=m,k=m-J-1,g=g,
                                 upper_pass=upper_pass,lower_pass=lower_pass))
    # Induction J -> J+2, m -> m+7. Upper p grows by at least four,
    # but use the dominant exact term 3^J alone at the base instead.
    J, m, H, g = 256, 896, 512, 255
    need((1 << (m+1))*g < (1 << H)*3**J, 'upper cone base')
    need(3**m > (1 << (m+H+2))*g, 'lower cone base')
    need(9*16 > 128 and 3**7 > 2**11, 'strict cone induction multipliers')
    lam = log2(3)
    return dict(J_checked=[1,2048], references_checked=2048,
                exact_uniform_cone='even J>=256, H=2J, m=7J/2, 1<=g<=255',
                size_upper_slope=lam*(lam-1)/(2-lam),sample_rows=rows)


def plus_minus_match():
    count = 0
    for J in range(1, 17):
        for k in range(17):
            m = J+k+1
            p, q = 3**J+2**J, 3**J
            # Signed cylinder starts at a positive minus-map crossing seed.
            R = 3**(k+1)*p - 2**(m+1)
            direct, A = normal_numerator([1]*(J-1)+[2]+[1]*k+[7])
            need(R == direct and A == m+7, 'signed convention')
            # Under y=-v/d, plus-map starts negative, not at a positive
            # first magnitude. Its exact terminal congruence is the same.
            mod = 1 << (m+7)
            minus_v = (R*pow(3**m,-1,mod)) % mod
            plus_y = (-1 - pow(2,J,mod)*pow(pow(3,J,mod),-1,mod)
                      + 2*pow(2,m,mod)*pow(pow(3,m,mod),-1,mod)) % mod
            need(plus_y == -minus_v % mod, 'negated sign convention')
            count += 1
    r = (1 << 127)-1
    t, gap = parameters(r)
    prefix = sum_prefix_certificate(r,t,gap)
    R,A = normal_numerator(prefix['prefix'])
    need(A == 180 and len(prefix['prefix']) == 138, 'H42 exact finite prefix')
    # Difference prefix is computed in Z_2 directly, independently of full
    # odd conductor integrality. It starts at a reversal cut and has one
    # reversal at letter 70, with alpha=43.
    eps_prod, signed_R, total = 1, 0, 0
    for i, alpha in enumerate(prefix['prefix']):
        eps = -1 if alpha == 43 else 1
        eps_prod *= eps
        signed_R = eps*(3*signed_R - (1 << total))
        total += alpha
    mod = 1 << total
    wres = (-(2**42-1)*signed_R*pow(eps_prod*3**138,-1,mod)) % mod
    return dict(convention_cases=count, H42=dict(prefix_letters=138,prefix_total=180,
                 difference_prefix_residue=wres,
                 sum_prefix_residue=prefix['residue'],
                 sum_upper=prefix['strict_real_upper_bound'],
                 difference_status='Full actual denominator fails at 79; prefix residue still exists.',
                 first_eligible_event='Not located; full difference-integral premise absent.'))


def main():
    out = dict(cylinders=fixture_cylinders(), cones=cone_tests(), signs=plus_minus_match())
    write_result('first_tests.json', out)
    print(json.dumps({key:(val.get('counts') or {k:v for k,v in val.items() if k != 'sample_rows'}) for key,val in out.items()}, indent=2))

    return out


if __name__ == '__main__':
    main()

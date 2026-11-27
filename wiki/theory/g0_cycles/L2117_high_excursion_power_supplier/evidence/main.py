"""L2117 compressed rational excursion and finite word controls."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
P, Q, S, R, K = 3**12, 2**17, 3**10, 2**16, 111031013


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def after(f, g, modulus):
    p, c, q = f
    s, b, r = g
    return s*p % modulus, (s*c+q*b) % modulus, r*q % modulus


def run_map(length, modulus):
    return (pow(3, 12+10*length, modulus),
            K*pow(3, 10*length, modulus) % modulus,
            pow(2, 17+16*length, modulus))


def tm_prefix(length, base, modulus):
    tables = [[run_map(base, modulus), run_map(base+1, modulus)]]
    for _ in range(length.bit_length()):
        left, right = tables[-1]
        tables.append([after(left, right, modulus), after(right, left, modulus)])
    out, complement = (1, 0, 1), 0
    while length:
        level = length.bit_length()-1
        out = after(out, tables[level][complement], modulus)
        length -= 1 << level
        complement ^= 1
    return out


def log_bounds(value, terms):
    z = F(value-1, value+1)
    low = 2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)), F(0))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return low, low+tail


def literal_pairs():
    tables = {
        'A': ((2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1),
              (1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1), P, 607537, Q),
        'B': ((2, 1, 2, 1, 3, 1, 1, 3, 4, 1),
              (1, 1, 1, 1, 2, 2, 1, 2, 1, 1), S, 70025, R),
    }
    for first, second, p, c, q in tables.values():
        x, y, h = (F(8), F(1)), (F(1), F(0)), 3
        heights = []
        for e, f in zip(first, second):
            heights.append(abs(h))
            left, right = F(2)**max(-h, 0), F(2)**max(h, 0)
            need(left*x[0] == right*y[0], 'U independent of the light coordinate')
            need((left*x[1]-right*y[1]).denominator == 1, 'U ordinary at every phase')
            x = 3*x[0]/2**e, (3*x[1]+1)/2**e
            y = 3*y[0]/2**f, (3*y[1]+1)/2**f
            h += f-e
        need(x == (F(p, q), F(c, q)) and y == (8*x[0], 8*x[1]+1) and h == -3,
             'literal paired endpoints exchange')
        need(len(set(heights)) > 1, 'absolute half height is nonconstant')


def finite_word_controls():
    prefix_cases = 0
    for modulus in (7, 23, 97):
        for base in (12, 14):
            out = (1, 0, 1)
            for length in range(129):
                need(tm_prefix(length, base, modulus) == out,
                     'compressed prefix matches direct composition')
                out = after(out, run_map(base+length.bit_count()%2, modulus), modulus)
                prefix_cases += 1
    need(prefix_cases == 774, 'complete modular prefix test domain')
    controls = 0
    for k in range(1, 5):
        for ell in range(1, 5):
            runs = ([12+j.bit_count()%2 for j in range(2*k)] + [17]
                    + [14+j.bit_count()%2 for j in range(2*ell)])
            twice_runs = runs+runs
            for period in range(1, len(runs)//3+1):
                for start in range(len(runs)):
                    block = twice_runs[start:start+period]
                    need(twice_runs[start:start+3*period] != block*3,
                         'finite cyclic run control has no cube')
            word = ''.join('A'+'B'*length for length in runs)
            twice = word+word
            fourths = 0
            for period in range(1, len(word)//4+1):
                for start in range(len(word)):
                    block = twice[start:start+period]
                    if 'A' in block and twice[start:start+4*period] == block*4:
                        fourths += 1
            need(fourths == 0, 'finite cyclic macro control has no fourth power containing A')
            controls += 1
    need(controls == 16, 'complete finite join-control domain')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).parent/'assets/excursion.json').read_text())
    k, ell, h = int(data['k']), int(data['ell']), data['delimiter']
    terms = data['log_series_terms']
    need(h == 17 and terms == 240 and min(k, ell) > 0, 'declared compressed input')
    m, n = 2*k+2*ell+1, 25*k+29*ell+h
    total, v, u = m+n, 12*m+10*n, 17*m+16*n
    need(total % 2 == 1 and gcd(v, u) == 1, 'primitive physical period certificate')
    l2, u2 = log_bounds(2, terms)
    l3, u3 = log_bounds(3, terms)
    al, au = 12*l3-17*u2, 12*u3-17*l2
    bl, bu = 16*l2-10*u3, 16*u2-10*l3
    dl, du = n*bl-m*au, n*bu-m*al
    need(0 < dl < du < F(1, 100), 'positive tiny total logarithmic drift')
    rho = F(3**132, 2**209)
    need(rho > 1 and m > 100, 'uniform return multiplier bound')
    partial = sum((rho**(-j) for j in range(100)), F(0))
    need(F(K, P)*partial*(1-du)/du > 3**140, 'minimum at every cyclic cut exceeds 3^140')
    need(al-13*bu > 0, 'every expanding return increases')
    need(2*k*(al-13*bu) > 10*total.bit_length(), 'excursion ratio exceeds N^10')
    need(288*3**140 > 70025 and total**10 > 2*(1+total**9),
         'Y coordinate also has the required relative spread')
    composed = after(after(tm_prefix(2*k, 12, 7), run_map(h, 7), 7),
                     tm_prefix(2*ell, 14, 7), 7)
    need((composed[2]-composed[0]) % 7 == 0 and composed[1] == 2,
         'exact nonordinary unit closure modulo seven')
    need(pow(2, u, 7) == pow(3, v, 7), 'independent conductor residue')
    need(gcd(7, 288*6487*16) == 1, 'Y and S retain the denominator prime')
    level = (k//2).bit_length()-1
    need(level == 204 and 4*(1 << level) <= 2*k < 8*(1 << level),
         'two separated identical binary blocks fit')
    need(50*137*(1 << level) > v, 'equal context covers the rigidity threshold')
    literal_pairs()
    finite_word_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())

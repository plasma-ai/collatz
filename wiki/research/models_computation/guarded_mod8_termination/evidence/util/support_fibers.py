"""Exact counterexamples to the unrestricted deep-support argument."""
from fractions import Fraction
from pathlib import Path
import json


from support_checks_common import CHECKER, require as need, output_file


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def omega(n):
    if n <= 0 or n % 3 == 0:
        return False
    for _ in range(5):
        if n % 8 == 7:
            return False
        n = T(n)
    return True


def matrix_value(word, residue):
    # Three one-way layers crossed with the genuine value-mod-3 tracker.
    v = [0]*9
    v[0] = 1
    for ch in word:
        b = int(ch)
        z = [0]*9
        for layer in range(3):
            for r in range(3):
                q = (2*r+b) % 3
                value = v[3*layer+r]
                if layer != 1:
                    z[3*layer+q] += value
                elif b == 0:
                    z[3+q] += 2*value
                if b == 1 and layer < 2:
                    z[3*(layer+1)+q] += value
        v = z
    return v[6+residue]


def zero_run_sum(word):
    return sum(1 << len(run) for run in word.split('1')[1:-1])


for n in range(1, 20000):
    for residue in range(3):
        need(matrix_value(bin(n)[2:], residue) ==
             (zero_run_sum(bin(n)[2:]) if n % 3 == residue else 0),
             'full matrices equal the masked zero-run value')

records = []
for residue, connector in [(0, '100'), (2, '110')]:
    for S in (10, 12, 20, 40):
        k = 12
        w = '11' + '0'*k + connector + '1'*(S-3) + '011'
        n = int(w, 2)
        need(n % 3 == residue, 'wall acceptance residue')
        need(matrix_value(w, residue) >= 2**k, 'accepted heavy h0 loop')
        if residue == 2:
            need(omega(n), 'unit-compatible wall relevance')
        records.append({'residue': residue, 'S': S, 'heavy_length': k,
                        'n': n, 'value': matrix_value(w, residue),
                        'in_Omega': omega(n)})

# Constant U and the residue-zero mask give an identically zero pair on Omega.
for n in range(1, 20000):
    if omega(n) and omega(T(n)):
        need(matrix_value(bin(n)[2:], 0) == 0 ==
             matrix_value(bin(T(n))[2:], 0), 'literal deep theorem counterexample')

# Even the unit-relevant residue-two mask rejects every j >= 1 of this chain.
for L in (1, 3, 12):
    t = 3 * 12345
    for j in range(1, L+1):
        n = (9**j * t << (9+3*(L-j))) - 5
        need(omega(n) and n % 3 == 1, 'chain is an admissible unit')
        need(matrix_value(bin(n)[2:], 2) == 0, 'zero acceptance probability')

# FT.1's proposed interval uses theta where the fractional carry eta is needed.
A, L, j = 9, 2, 1
theta = Fraction(1, 3)
Q = A**L
C = int(Q * (1+theta) / A**j)
delta = Fraction(1, A**(L-j))
eta = Q * (1+theta)/A**j - C
actual = (theta-eta*delta, theta+(1-eta)*delta)
claimed = (theta-theta*delta, theta+(1-theta)*delta)
need(actual == (Fraction(1,3), Fraction(4,9)), 'exact normalized limiting interval')
need(actual != claimed, 'false FT interval identity')
N = 7
cell = (Fraction((theta*2**N).__floor__(), 2**N),
        Fraction((theta*2**N).__floor__()+1, 2**N))
need(cell[0] < actual[0], 'theta-prefix cylinder is not contained in interval')

# A legal second fixed carry repairs the one-sided junction in this example.
period = 18
v = Fraction(4,27)*((1 << period)-1)
need(v.denominator == 1, 'whole rational input period')
v = int(v)
for carry in (11,12):
    need((carry+81*v) >> period == carry, 'both adjacent carries are fixed')
    outword = (carry//9+9*v) % (1 << period)
    need(format(outword,'018b') == '01'*9, 'same heavy word at both carries')

# Changing the guarded block can reach each finite 3-adic unit fibre.
fibres = []
for v3 in (1,2,3):
    modulus = 3**v3
    images = []
    for k in range(2*3**(v3-1)):
        K = max(v3,6*k+2)
        a = 9**K
        power2 = 2**(3*K+k)
        b = 5*(9**K-8**K)
        den = a-power2
        need(den > 0, 'expanding guarded block')
        pmod = (-b*pow(den,-1,modulus)) % modulus
        need(pmod == -5*pow(2,-k,modulus) % modulus,
             'prescribed 3-adic fixed-point centre')
        images.append(pmod)
    need(set(images) == {r for r in range(modulus) if r % 3},
         'all finite unit fibres reached')
    fibres.append({'modulus':modulus,'centres':images})

out = {'checks': 'PASS', 'wall_witnesses': records,
       'FT_interval': {'A': A, 'L': L, 'j': j, 'theta': str(theta),
                       'C': C, 'eta': str(eta), 'actual': list(map(str, actual)),
                       'claimed': list(map(str, claimed)),
                       'prefix_cell': list(map(str, cell))},
       'mask_mod3_test_limit': 20000}
out['alternate_centres'] = fibres
output_file('support_fibers.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))

raise SystemExit(CHECKER.finish())

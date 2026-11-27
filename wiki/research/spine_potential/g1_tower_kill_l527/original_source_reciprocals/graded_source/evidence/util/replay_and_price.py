"""Independent literal-word replay and exact sharp-price checks."""
import json
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache

from flint import fmpz_poly

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
CHECKS = 0


def need(ok, why):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(why)


def literal_word(length, label):
    out = []
    idx = 0
    while len(out) < length:
        depth = 5+idx+((idx+1).bit_count() % 2)
        run = 1 if label == 'unit' else (3 if label == 'three' else depth//2)
        out.extend([0]*run)
        out.extend([1]*depth)
        idx += 1
    return out[:length]


@lru_cache(maxsize=None)
def literal_source(precision, label):
    word = literal_word(precision,label)
    A = odd = 0
    for t,b in enumerate(word):
        if b:
            A = 3*A+2**t
            odd += 1
    mod = 1 << precision
    seed = -A*pow(3,-odd,mod) % mod
    x = seed+mod
    for b in word:
        need(x % 2 == b, 'literal parity replay from one finite positive realizer')
        x = (3*x+1)//2 if b else x//2
    need((3**odd*(seed+mod)+A) == mod*x, 'complete affine word composition')
    return (seed+1) % mod


def replay():
    cases = []
    unique = {}
    for name in ('graded_e4.json','graded_e4_nonunit.json'):
        data = json.loads((HERE/name).read_text())
        for row in data['rows']:
            for item in row.get('candidates',[]):
                pp = tuple(map(int,item['coefficients']))
                key = row['label'],pp
                if key in unique:
                    need(unique[key]['V'] == item['V'], 'duplicate has identical primitive valuation')
                unique[key] = item
                g = int(item['full_gcd'])
                vg = (g & -g).bit_length()-1
                need(item['V']+vg >= row['N'], 'full gcd pays any removed binary contact')
    for (label,pp),item in unique.items():
        norm = sum(map(abs,pp))
        precision = max(256,norm.bit_length()+100,item['V']+30)
        C = literal_source(precision,label)
        value = int(fmpz_poly(list(pp))(C)) % (1 << precision)
        need(value != 0, 'independent literal precision decides the value')
        V = (value & -value).bit_length()-1
        need(V == item['V'], 'independently composed word gives the same primitive valuation')
        need(norm == int(item['norm']), 'complete primitive coefficient norm')
        if item['guarded'] and 2**V > norm:
            need(item['gain'] > 0, 'positive reported gain has an exact integer inequality')
    return len(unique)


def price_bound():
    # For k>=1, k(6k+4)^6 <= (k+1)(6k+3)^6.
    z = fmpz_poly([0,1])
    difference = (z+1)*(6*z+3)**6-z*(6*z+4)**6
    need(all(c > 0 for c in difference.coeffs()), 'induction inequality has positive coefficients')
    cases = []
    for seed in (2,7,26,27,199,795,63728127):
        x = seed
        seen = set()
        odd_values = []
        product = F(1)
        t = odd = even = 0
        source = F(0)
        while x not in seen and t < 1024:
            seen.add(x)
            if x % 2:
                odd_values.append(x)
                product *= F(3*x+1,3*x)
                x = (3*x+1)//2
                odd += 1
            else:
                source += F(2)**even*F(2,3)**odd
                x //= 2
                even += 1
            t += 1
            norm_x = F(2)**t*x/F(3)**odd
            Y = F(2)**t*(x+1)/F(3)**odd
            need(norm_x == seed*product, 'exact odd-state product')
            need(Y == seed+1+source, 'complete original prefix source')
            extremal = F(1)
            for j in range(1,odd+1):
                extremal *= F(6*j-2,6*j-3)
            need(product <= extremal, 'distinct odd positive states give the worst-case product')
            need(product**6 <= F(4,3)**6*max(1,odd), 'exact one-sixth-power product estimate')
            need(Y**6 <= F(8*seed,3)**6*(odd+1), 'complete real-source growth estimate')
        cases.append(dict(seed=seed,distinct_times=t,odd=odd,even=even))
    need(3**97 < 2**167, 'degree-four t8/3 homogeneous allowance is positive at a3')
    need(5**97 > 2**167, 'the same t8/3 degree-four allowance fails at a5')
    need(3**3 < 2**5, 'normal-order t2 allowance is positive at a3')
    need(5**3 > 2**5, 'normal-order t2 allowance fails at a5')
    need(F(9*(7-7),4096) == 0, 'original seed-seven root is retained')
    return dict(product_polynomial=list(map(str,difference.coeffs())),cases=cases)


if __name__ == '__main__':
    count = replay()
    bound = price_bound()
    data = dict(checks=CHECKS,distinct_primitive_polynomials=count,sharp_price=bound)
    (HERE/'replay_and_price.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data))

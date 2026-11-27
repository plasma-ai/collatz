"""Exact retained witnesses for L9107 and L9108.

Run from the repository root:
  uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/evidence/main.py

Checks three native cross-ratio recipes, one ordinary-path class escape,
support failures, control cycles, and the explicit mixed-junction/block
exchange witness. Inputs are recipes.json and the displayed integers below.
Uses exact Python integers and fractions; expected runtime under one second.
Default and --quick check the same witnesses. This is not a source census,
an independent review, or a proof of the ordinary cyclic-source supplier.
All obligations remain active under python -O; outputs are disposable.
"""
import json
import math
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parent


def require(condition, context):
    if not CHECK.check(str(context), bool(condition)):
        raise ValueError(context)


def valuation(n, p):
    require(n != 0, ('nonzero valuation input', p))
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def step(x, q, d):
    top = q*x+d
    require(top != 0 and top % 2 == 0, ('odd input row', x, q, d))
    exponent = valuation(top, 2)
    return top // 2**exponent, exponent


def primes(n):
    require(n > 0, 'positive factor input')
    answer, p = set(), 2
    while p*p <= n:
        while n % p == 0:
            answer.add(p)
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        answer.add(n)
    return answer


def carry(word, q=3):
    total, result = 0, 0
    for exponent in word:
        require(exponent >= 1, 'positive exponent')
        result = q*result + 2**total
        total += exponent
    return result, 2**total-q**len(word)


def validate_cycle(states, q, d):
    require(states and len(set(states)) == len(states), 'primitive cycle list')
    require(states[0] == min(states), 'minimum first')
    for i, x in enumerate(states):
        require(x > 0 and x % 2 and x % q and math.gcd(x, d) == 1,
                ('primitive positive input', q, d, x))
        require(step(x, q, d)[0] == states[(i+1) % len(states)],
                ('cyclic endpoint', q, d, x))
    word = [step(x, q, d)[1] for x in states]
    c, conductor = carry(word, q)
    require(d*c == conductor*states[0], 'full conductor equation')
    return word, c, conductor


def cross_ratio(parents, q, d, x):
    a, b, c, e = parents
    require(a < b < c < e, 'four ordered distinct parents')
    left, right = (b-a)*(e-c), (c-b)*(e-a)
    divisor = math.gcd(left, right)
    u, v = left // divisor, right // divisor
    w = u+v
    require(left+right == (c-a)*(e-b), 'difference identity')
    ratios = [Fraction(q*n+d, q*n) for n in parents]
    literal = ((ratios[0]-ratios[2])*(ratios[1]-ratios[3]) /
               ((ratios[0]-ratios[1])*(ratios[2]-ratios[3])))
    require(literal == Fraction(w, u), 'source-ratio cross-ratio identity')
    row = Fraction(q*x+d, q*x)
    require(row in (Fraction(w, u), Fraction(w, v),
                    Fraction(u, w), Fraction(v, w)), 'literal row orientation')
    require(u == abs(d) or v == abs(d), 'primitive reduced gap')
    return [u, v, w]


def recipe(row):
    q, d = row['q'], row['d']
    source, target = row['source'], row['target']
    source_word, _, source_d = validate_cycle(source, q, d)
    support = set().union(*(primes(x) for x in source))
    pool, checked = set(source), []
    for operation in row['operations']:
        x, parents = operation['x'], operation['parents']
        require(all(n in pool for n in parents), 'accepted parent incidence')
        if operation['op'] == 'crossratio':
            reduced = cross_ratio(parents, q, d, x)
        else:
            require(operation['op'] == 'endpoint' and len(parents) == 1,
                    'endpoint operation domain')
            require(step(parents[0], q, d)[0] == x, 'literal endpoint addition')
            reduced = None
        y, exponent = step(x, q, d)
        require(x > 0 and x % 2 and x % q and math.gcd(x, d) == 1,
                'primitive integer generated input')
        require(y > 0 and primes(x) <= support and primes(y) <= support,
                ('paid generated row', x, y))
        ratio = Fraction(q*x+d, q*x)
        require(valuation(ratio.numerator, 2)-valuation(ratio.denominator, 2)
                == exponent, 'dyadic character')
        require(valuation(ratio.numerator, q)-valuation(ratio.denominator, q)
                == -1, 'multiplier character')
        pool.add(x)
        checked.append(dict(x=x, y=y, exponent=exponent, reduced=reduced))
    require(set(target) <= pool, 'target has accepted rows')
    word, c, target_d = validate_cycle(target, q, d)
    require(min(target) < min(source), 'native minimum descent')
    require(all(primes(x) <= support for x in target), 'all target support paid')
    unit_initial = Fraction(c, target_d)
    require(unit_initial == Fraction(target[0], d), 'normalization identity')
    source_e = abs(source_d) // math.gcd(abs(source_d), abs(d))
    target_e = abs(target_d) // math.gcd(abs(target_d), abs(d))
    if d > 1:
        require(target_e > 1 and math.gcd(source_e, target_e) == 1,
                'new effective conductor genuinely coprime')
        require(unit_initial.denominator != 1, 'ordinary normalization fails')
    return dict(steps=checked, source_word=source_word, source_E=source_e,
                target=target, word=word, C=c, D=target_d, E=target_e,
                unit_initial=str(unit_initial), occupation=[1]*len(target))


def ordinary_witness():
    path = [2639]
    while path[-1] != 5:
        require(len(path) < 1000, 'ordinary path terminates within stated cap')
        path.append(step(path[-1], 3, 1)[0])
    support = set().union(*(primes(x) for x in path))
    parents = [263, 265, 319, 337]
    require(set(parents) <= set(path), 'parents lie on one ordinary path')
    require(cross_ratio(parents, 3, 1, 37) == [1, 111, 112],
            'ordinary reduced triple')
    require(step(37, 3, 1) == (7, 4), 'ordinary generated row')
    require(primes(37) | primes(7) <= support, 'ordinary row support')

    def parity(x):
        radicand = 3*x*(3*x+1)
        return (valuation(radicand, 37)+valuation(radicand, 107)) % 2

    require(all(parity(n) == 0 for n in path), 'dual vanishes on source span')
    require(parity(37) == 1, 'dual detects generated class')
    require(valuation(112, 3)-valuation(111, 3) == -1,
            'ordinary multiplier character')
    failing_parents = [91, 103, 323, 325]
    require(set(failing_parents) <= set(path), 'failure uses same path')
    cross_ratio(failing_parents, 3, 1, 715)
    for x, y in [(715, 1073), (1073, 805), (805, 151)]:
        require(step(x, 3, 1)[0] == y, 'forced supported continuation')
        require(primes(x) | primes(y) <= support, 'paid prefix')
    require(step(151, 3, 1)[0] == 227 and not primes(227) <= support,
            'endpoint completion requires new support')
    return dict(source=path, parents=parents, row=[37, 7], dual=[37, 107])


def junction_witness():
    source = [185, 307, 245, 397, 625, 967]
    target = [149, 253, 409, 643, 497, 775]
    word, old_c, conductor = validate_cycle(source, 3, 59)
    new_word, new_c, new_d = validate_cycle(target, 3, 59)
    require(word == [1, 2, 1, 1, 1, 4] and
            new_word == [1, 1, 1, 2, 1, 4], 'coupled triple replacement')
    require((old_c, new_c, conductor, new_d) == (925, 745, 295, 295),
            'equal-clock carry values')
    require(carry([2, 1, 1])[0] == 29 and carry([1, 1, 2])[0] == 19,
            'local carry change')
    require(new_c-old_c == 2*3**2*(19-29), 'weighted additive exchange')
    support = set().union(*(primes(x) for x in source))
    missing = set().union(*(primes(x) for x in target))-support
    require(missing == {11, 23, 31, 71, 149, 409, 643}, 'unpaid target primes')
    arcs = [(0, 1), (0, 2), (4, 3)]
    joined, gaps, charge, prefix = [], [], 0, 0
    for i, (start, length) in enumerate(arcs):
        local = [word[(start+j) % len(word)] for j in range(length)]
        joined.extend(local)
        prefix += sum(local)
        suffix = sum(size for _, size in arcs[i+1:])
        gap = source[(start+length) % len(source)]-source[arcs[(i+1) % len(arcs)][0]]
        gaps.append(gap)
        charge += 2**prefix*3**suffix*gap
    c, d = carry(joined)
    require(gaps == [122, -380, 122], 'mixed junction gaps')
    require(joined == [1, 1, 2, 1, 4, 1], 'joined word')
    require(charge == 59*c-source[0]*d == d*(253-source[0]),
            'full junction charge identity')
    return dict(source=source, target=target, gaps=gaps, charge=charge,
                missing_primes=sorted(missing))


def main():
    evidence_parser(__doc__).parse_args()
    rows = json.loads((HERE/'assets'/'recipes.json').read_text())
    require([r['name'] for r in rows] == ['M17', 'offset137', 'offset313'],
            'complete recipe domain')
    result = {r['name']: recipe(r) for r in rows}
    r313 = rows[2]
    require(all(pow(n, 156, 313) == 312 for n in r313['source']),
            'original 313 Legendre character')
    require(pow(629, 156, 313) == 1, 'cross-ratio changes Legendre character')
    require(step(-5, 3, 1) == (-7, 1) and step(-7, 3, 1) == (-5, 2),
            'negative ordinary control')
    controls = [(3, 1, [1]), (3, -1, [5, 7]),
                (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])]
    for q, d, states in controls:
        validate_cycle(states, q, d)
        require(len(states) < 4, 'no four distinct initial control inputs')
    for q in (3, 5):
        for exponent in range(1, 17):
            u = q*2**exponent
            v = q*q+q*2**exponent+2**(2*exponent)
            require(math.gcd(u, v) == 1 and u+v == (q+2**exponent)**2,
                    'constant-clock reduced triple')
            require(u % 2 == 0 and v % 2 and (u//q) % 2 == 0
                    and (u+v) % q, 'constant-clock primitive-row rejection')
    result['ordinary_path'] = ordinary_witness()
    result['junction'] = junction_witness()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'witnesses.json').write_text(json.dumps(result, indent=2)+'\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())

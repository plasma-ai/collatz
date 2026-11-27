"""Exact finite witnesses for L8195--L8199 and L8201 and the limitations of L8200.

The default replays all declared rows and controls. It checks kernel membership,
source divisibility, native conductors, complete original affine lifts and gcds,
two-functional rank and recurrence witnesses, balanced geometric evaluations,
circulant denominators and rational control paths. Integer/Fraction arithmetic
and single-threaded python-flint are used. Logarithms are output diagnostics.
No shortest-vector optimum, cofinal source bound or conjecture is certified.
Run from the repository root as documented in the evidence index.
"""
import json
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
from random import Random

from flint import ctx, fmpq_poly, fmpz_mat
from tools import evidence_parser
from util.checks import checker, need
from util.native import P, Q, R, dot, kernel_row, lift, native, paired_lift, paired_realizer, parity_realizer

ctx.threads = 1
HERE = Path(__file__).resolve().parent
RECORDS = []


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def bits(value):
    if isinstance(value, F):
        return log2(abs(value.numerator)) - log2(value.denominator)
    return log2(abs(value))


def emit(**record):
    RECORDS.append(record)


def native_rows():
    rows = asset('two_functionals.json')
    need(len(rows) == 15, 'all fifteen two-functional witnesses')
    for item in rows:
        seed, n, mult, carry = int(item['seed']), item['N'], item['m'], item['c']
        ell, b = 3*n//4, n+1
        m = b+ell
        data = native(seed, m, mult, carry)
        ns, gs, ys, ds = data[:4]
        t = [[ds[k-i] for i in range(b)] for k in range(b, m)]
        source, unit = list(reversed(ys[1:b+1])), list(reversed(gs[1:b+1]))
        rank = fmpz_mat(t + [unit, source]).rank() - fmpz_mat(t).rank()
        need(rank == item['joint_rank'], 'exact joint rank by row-space dimensions')
        need((len(ns) == len(set(ns))) == item['distinct'], 'literal prefix distinctness')
        if rank <= 1:
            phi = item['recurrence']
            need(any(phi) and len(phi) <= ell+2, 'nonzero recurrence at the claimed degree')
            need(all(dot(phi, ds[j:j+len(phi)]) == 0 for j in range(1, n)),
                 'every rank-one recurrence window')
            alpha, beta = item['relation']
            dep = [alpha*g + beta*y for g, y in zip(unit, source)]
            need((alpha != 0 or beta != 0) and fmpz_mat(t+[dep]).rank() == fmpz_mat(t).rank(),
                 'joint functional dependence with actual map constants')
            emit(test=item['test'], seed=str(seed), N=n, rank=rank)
            continue
        a = item['row']
        ratio, lower = kernel_row(a, data, n, ell, mult)
        v = lift(seed, a, data, mult)
        need(v['source'] == 0 and v['gamma'] == int(item['Gamma']) != 0,
             'literal source-zero auxiliary-useful row')
        need(v['A'] == int(item['source_affine_A']) and v['B'] == int(item['source_affine_B']),
             'both retained original affine coefficients')
        emit(test=item['test'], seed=str(seed), N=n, rank=rank,
             normalized_price_bits=bits(ratio), lower_bound_bits=bits(lower),
             zero_affine_image=v['A'] == v['B'] == 0,
             full_content_bits=v['content'].bit_length(), lift_bits=v['lift'].bit_length())
    sources = asset('source_rows.json')
    need(len(sources) == 16, 'all sixteen source-nonzero witnesses')
    for item in sources:
        seed, n = int(item['n0']), item['N']
        mult, carry, ell = item['mult'], item['carry'], 3*n//4
        data = native(seed, n+ell+1, mult, carry)
        a = item['row']
        kernel_row(a, data, n, ell, mult)
        v = lift(seed, a, data, mult)
        need(v['source'] != 0 and v['bill'] >= 2**ell, 'source-detecting paid quantum')
        emit(test='source_nonzero_row', seed=str(seed), N=n, bill_excess_bits=bits(v['bill'])-ell)
    quotients = asset('quotient_rows.json')
    need(len(quotients) == 5, 'all five quotient representatives')
    for item in quotients:
        seed, n = int(item['seed']), item['N']
        ell = 3*n//4
        data = native(seed, n+ell+1)
        a = item['primitive_quotient_row']
        kernel_row(a, data, n, ell)
        v = lift(seed, a, data)
        need(v['source'] == 2**ell * int(item['sigma_gcd']), 'literal retained quotient value')
        emit(test='quotient_representative', seed=str(seed), N=n,
             bill_excess_bits=bits(v['bill'])-ell)
    print('Native row, rank, lift and price witnesses passed.', flush=True)


def balanced():
    lam = F(Q, P)
    for t in (40, 41, 42):
        upper = 96*F(3, 2)**((t+2)//3)
        need(6*P**2*upper*lam**(t+3) < 1, 'uniform geometric tail bound')
        need((5*(t+1)+1)*upper*lam**(6*(t+1)) < F(1, 4*P**2),
             'uniform usefulness comparison')
    need(F(3, 2)*lam**3 < 1 and 3*lam**18 < 1, 'all three residue-class bounds decrease')
    need(2+lam+lam**2 < 3 and 1+lam+lam**3 < 2, 'rational tail and denominator constants')
    for item in asset('balanced_rows.json'):
        t = item['t']
        n, m, u = 5*(t+1), 6*(t+1), 2*t//3
        candidates, starts = [], []
        for direction in range(3):
            initial = [int(i == direction) for i in range(3)]
            for _ in range(u):
                initial = [-initial[1]-initial[2], initial[0], initial[1]]
            starts.append(initial)
            row = initial[:]
            for j in range(t):
                row.append(-row[j]-row[j+2])
            height = max(map(abs, row))
            eva = sum(F(ai)*lam**i for i, ai in enumerate(row))
            low = row[0]+(row[0]+row[1])*lam+(row[1]+row[2])*lam**2
            tail = lam**(t+3)*(row[t]+row[t+2]+row[t+1]*lam+row[t+2]*lam**2)
            need((1+lam+lam**3)*eva == low+tail, 'exact finite generating identity')
            need(abs(tail) <= 3*height*lam**(t+3), 'absolute finite tail')
            need(height <= 96*F(3, 2)**((t+2)//3), 'rational balanced height bound')
            candidates.append((abs(low), row, height, eva, low))
        need(abs(int(fmpz_mat(starts).det())) == 1, 'unimodular balanced initial states')
        need(gcd(*(int(c[4]*P**2) for c in candidates)) == 1, 'primitive geometric numerator functional')
        _, row, height, eva, low = max(candidates, key=lambda x: x[0])
        need(row == item['row'] and eva == F(item['geometric_value']), 'literal chosen balanced row')
        need(abs(eva) > (n+1)*height*lam**m, 'actual geometric usefulness')
        if t >= 40:
            need(abs(eva) > F(1, 4*P**2), 'uniform geometric separation')
        word = [0]*m
        for j in (n+1, n-1, n-2):
            word[j] = 1
        a = row+[0]*(n+1-len(row))
        need(all(sum(a[i]*word[k-i] for i in range(n+1)) == 0 for k in range(n+1, m)),
             'literal hard Toeplitz kernel')
        x0, ys, offsets = paired_realizer(word)
        source, bill, aa, bb, weight, common = paired_lift(a, x0, ys, offsets)
        need(source != 0 and source % Q**t == 0, 'balanced source evaluation and divisibility')
        need(ys[0] % Q**(n-2) == 0, 'initial-zero source charge')
        need(bill >= Q**t and aa == 115*P**(n+1)*eva, 'source price and actual geometric lift')
        emit(test='balanced', t=t, height_bits=bits(height), original_bits=x0.bit_length(),
             bill_excess_bits=bits(bill)-7*t, lift_bits=weight.bit_length(),
             full_content_bits=common.bit_length(),
             primitive_affine_height_bits=max(abs(aa//common), abs(bb//common)).bit_length())
    print('Balanced hard-component directions and every native paired guard passed.', flush=True)


def periodic_defects():
    for item in asset('periodic_defects.json'):
        ell = item['L']
        n = 5*(ell+1) if ell == 251 else (10*(ell+1)+2)//3
        m = n+ell+1
        period = list(map(int, item['period']))
        need(len(period) == ell and set(period) <= {0, 1}, 'literal binary period')
        f = fmpq_poly(period)
        modulus = fmpq_poly([-1]+[0]*(ell-1)+[1])
        g, inv, other = f.xgcd(modulus)
        den = int(item['denominator'])
        need(g == 1 and f*inv+modulus*other == 1, 'circulant polynomial inverse identity')
        need(inv.degree() < ell and int(inv.denom()) == den, 'complete least inverse denominator')
        need((f*fmpq_poly(inv.numer())) % modulus == den, 'integral inverse numerator identity')
        need(den*2*P**(n+2) > R*Q**m > 2*P**(n+2), 'exact conservative price comparison')
        word = [period[j % ell] for j in range(m)]
        word[-1] ^= 1
        need(all(word[k-1] == word[k-ell-1] for k in range(n+1, m)), 'height-one useful kernel row')
        eva = F(Q, P)*(1-F(Q, P)**ell)
        need(eva > (n+1)*F(Q, P)**m, 'exact periodic-defect geometric separation')
        a = [0]*(n+1)
        a[1], a[ell+1] = 1, -1
        x0, ys, offsets = paired_realizer(word)
        source, bill, aa, bb, weight, common = paired_lift(a, x0, ys, offsets)
        need(source > 0 and source % Q**ell == 0, 'fully native useful evaluation')
        need(aa*x0+bb == 36*Q**(n+1)*source, 'full periodic-defect lift')
        emit(test='periodic_defect', L=ell, N=n, M=m, denominator_bits=bits(den),
             conservative_cutoff_bits=bits(F(R*Q**m, 2*P**(n+2))),
             original_bits=x0.bit_length(), actual_cutoff_bits=7*ell-bits(sum(ys[1:n+2])),
             lift_bits=weight.bit_length(), full_content_bits=common.bit_length(),
             primitive_affine_height_bits=max(abs(aa//common), abs(bb//common)).bit_length())
        print(f'Periodic defect L={ell}: exact inverse, useful row and full native lift passed.', flush=True)


def normalization():
    items = asset('normalization.json')
    need(len(items) == 9, 'all normalization and companion controls')
    for item in items:
        if item['test'] == 'native_diagonal_cross_ratio':
            h = item['h']
            word = list(map(int, item['word']))
            seed, data = parity_realizer(word)
            need(seed == int(item['n0']), 'retained original for the cross-ratio word')
            n, ds = 2*h, data[3]
            rows = [[ds[k-i] for i in range(n+1)] for k in (2*h+1, 3*h+1)]
            sub = [[row[h], row[2*h]] for row in rows]
            need(sub == item['matrix'] == [[1, 1], [3**(h-1), 1]], 'literal exponential cross-ratio')
            need(gcd(*rows[0]) == gcd(*rows[1]) == 1, 'primitive complete digit rows')
        elif item['test'] == 'native_nonunit_companion':
            r, coeff = item['order'], item['coefficients']
            data = native(item['seed'], 2*r)
            ds = data[3]
            need(ds == item['digits'], 'literal local native digit window')
            hankel = fmpz_mat([[ds[j+i] for i in range(r)] for j in range(r)])
            need(hankel.det() != 0 and coeff[-1] != 0, 'unique local monic recurrence')
            need(all(dot(coeff, ds[j:j+r+1]) == 0 for j in range(r)), 'every local recurrence equation')
            determinant = abs(F(coeff[0], coeff[-1]))
            need(determinant == F(item['determinant_absolute']), 'exact nonunit companion determinant')
            cleaned = abs(determinant.numerator*determinant.denominator)
            while cleaned % 2 == 0:
                cleaned //= 2
            while cleaned % 3 == 0:
                cleaned //= 3
            need(cleaned == item['prime_to_six_part'] > 1, 'additional prime charge')
        else:
            h = item['H']
            a, b = (h+1)//2, -(h-1)//2
            need(h*a+(h+2)*b == 1 and h*abs(a)+(h+2)*abs(b) == h*h+h-1,
                 'primitive quotient representative and full bill')
            need(h*h+h-1 > h, 'primitive value can overprice one useful direction')
    print('Native normalization, nonunit companion and quotient controls passed.', flush=True)


def real_control():
    for item in asset('real_control.json'):
        if item['test'] == 'finite_native_realizer':
            k = item['k']
            length = item['word_length']
            word = [int(j < 2 or (j & (j-1)) != 0) for j in range(length)]
            seed, data = parity_realizer(word)
            j, ell = 2**k+1, 2**k-1
            need(seed == int(item['original']), 'literal finite ordinary realizer')
            need((data[0][j]+1) % 2**ell == 0, 'full long-odd divisibility')
            lower = 2**ell*F(2, 3)**j
            need(seed+1 >= lower == F(item['source_lower_bound']), 'unchanged-source lower charge')
            continue
        n, ell, m = item['N'], item['L'], item['M']
        word = [int(j < 2 or (j & (j-1)) != 0) for j in range(m)]
        gs, ys, ds, ns = [1], [F(1)], [], [F(1)]
        for bit in word:
            ds.append(bit*gs[-1])
            ys.append((3*ys[-1]+ds[-1])/2)
            gs.append(gs[-1] if bit else 3*gs[-1])
            ns.append(ys[-1]/gs[-1])
        need(next(j for j, v in enumerate(ns) if v.denominator > 1) == 2,
             'rational control is not an ordinary native path')
        a, b = item['row'], n+1
        need(all(sum(a[i]*ds[k-i] for i in range(b)) == 0 for k in range(b, m)),
             'real-control digit kernel')
        need(dot(a, reversed(ys[1:b+1])) == 0, 'real-control exact source zero')
        gamma = dot(a, reversed(gs[1:b+1]))
        need(gamma == int(item['Gamma']) != 0, 'real-control auxiliary value')
        bill = dot(map(abs, a), reversed(ys[1:b+1]))
        ratio = max(ys[j+ell]/ys[j]*F(2, 3)**ell for j in range(1, b+1))
        lower = min(ns[ell+1:m+1])/ratio
        normalized = bill/(2**ell*abs(gamma))
        need(normalized == F(item['bill_per_gamma_ratio']) >= lower == F(item['lower_bound']),
             'real-only price inequality with exact rational states')
    print('Real-only failure control and separate finite ordinary realizers passed.', flush=True)


def overlap_and_controls():
    rng = Random(8196)
    for _ in range(20000):
        n, nn = rng.randrange(1, 100), rng.randrange(1, 100)
        ell, ll = rng.randrange(nn+1), rng.randrange(n+1)
        d, dd = rng.randrange(ell+1), rng.randrange(ll+1)
        s, ss = rng.randrange(1, ell+2-d), rng.randrange(1, ll+2-dd)
        overlap = min(s+n+d-1, ss+nn+dd-1)-max(s, ss)+1
        need(overlap >= d+dd, 'sharp overlap including unequal and zero orders')
    for seed, mult, carry, expected in [(5, 3, -1, (9, 8, -5)),
                                        (17, 3, -1, (2187, 2048, -2363)),
                                        (13, 5, 1, (125, 128, 39)),
                                        (17, 5, 1, (125, 128, 51))]:
        n, steps, odd, offset = seed, 0, 0, 0
        while True:
            bit = n % 2
            if bit:
                offset = mult*offset+carry*2**steps
                odd += 1
            n = (mult*n+carry)//2 if bit else n//2
            steps += 1
            need(steps <= 100, 'literal cycle return within declared finite guard')
            if n == seed:
                break
        need((mult**odd, 2**steps, offset) == expected, 'cycle actual affine period constants')
        need((mult**odd-2**steps)*seed+offset == 0, 'actual positive cycle fixed equation')
    for length in range(1, 11):
        for mult, carry in [(3, 1), (3, -1), (5, 1)]:
            values = set()
            for encoded in range(2**length):
                odd, offset = 0, 0
                for j in range(length):
                    if (encoded >> j) & 1:
                        odd += 1
                        offset = mult*offset+carry*2**j
                value = F(offset, mult**odd)
                need(value not in values, 'injective normalized block carry through length ten')
                values.add(value)
    need(2**2 < 3**1 * 2**1 and 3**4 < 2**7, 'positive-three growth margin below three quarters')
    need(5 > 2**2, 'five-map logarithmic threshold exceeds one')
    print('Sharp-overlap, finite block decoding and literal cycle controls passed.', flush=True)


def binary_blocks():
    blocks = ((1, 1, 0, 1, 1, 1, 0), (1, 1, 1, 0, 1, 1, 0))
    offsets = (287, 251)
    rho = F(243, 128)
    cases = 0
    for depth in range(1, 7):
        for encoded in range(2**depth):
            letters = [(encoded >> i) & 1 for i in range(depth)]
            word = [bit for letter in letters for bit in blocks[letter]]
            seed, data = parity_realizer(word)
            ns, gs, ys, ds, parities, bank, odd_counts = data
            need(len(ns) == 7*depth+1, 'complete seven-bit finite word')
            cap = F(seed)+F(287, 115)
            normalized = [F(2**j*ns[j], 3**odd_counts[j]) for j in range(len(ns))]
            need(all(F(seed) <= value <= cap for value in normalized),
                 'direct binary-block normalization with actual source')
            for r, letter in enumerate(letters):
                need(128*ns[7*(r+1)] == 243*ns[7*r]+offsets[letter],
                     'literal binary-block affine constants')
                need(ns[7*r] >= rho**r*seed, 'binary-block positive growth')
            for j, value in enumerate(ns):
                need(value >= F(seed, 64)*rho**(j//7), 'within-block geometric lower bound')
            for r in range(1, depth):
                x = ns[7*r]
                need(x % 36 == 31, 'native paired entry after one complete block')
                y = (115*x+251)//36
                need(36*y == 115*x+251 and y > 0 and y % 115 == 106,
                     'integral native paired chart with full coset')
                if r == 1:
                    need(128*36*y == 115*243*seed+115*offsets[letters[0]]+128*251,
                         'initial original-to-paired affine transformation retained')
                if r+1 < depth:
                    yy = (115*ns[7*(r+1)]+251)//36
                    eta = int(letters[r] == 0)
                    need(128*yy == 243*y+115*eta, 'binary letter and paired digit correspondence')
            for n in range(2, len(word)):
                ell, b = 3*n//4, n+1
                m = b+ell
                if m > len(word):
                    break
                ratio = max(normalized[j+ell]/normalized[j] for j in range(1, b+1))
                future = min(ns[ell+1:m+1])
                lower = F(seed*seed, 64)/cap*rho**((ell+1)//7)
                need(F(future)/ratio >= lower, 'exact GE_bin directional-price lower bound')
            cases += 1
    need(cases == 126, 'all binary words through six complete blocks')
    emit(test='GE_bin_finite_blocks', words=cases, maximum_blocks=6,
         offsets=list(offsets), multiplier=243, divisor=128)
    print('GE_bin: both exact block laws, all 126 native finite words and source prices passed.', flush=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        native_rows()
        balanced()
        periodic_defects()
        normalization()
        real_control()
        overlap_and_controls()
        binary_blocks()
    except Exception as exc:
        checker.check('complete declared exact replay', False, f'{type(exc).__name__}: {exc}')
        print(f'{type(exc).__name__}: {exc}', flush=True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'records.json').write_text(json.dumps(RECORDS, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

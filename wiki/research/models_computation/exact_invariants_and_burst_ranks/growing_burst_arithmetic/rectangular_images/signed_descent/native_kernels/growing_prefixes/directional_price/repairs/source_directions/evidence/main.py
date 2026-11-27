"""Exact finite checks for source filters and reversed-jet constructions.

Run uv run --no-sync python PATH/evidence/main.py from the repository root,
where PATH is the owning source_directions directory. Checks the retained
integer kernels, source lifts, conductors, jet indices, counterexamples,
Padé boundaries and actual affine controls. Uses integers, Fraction and
single-threaded python-flint; allow two minutes. Default: full replay.
No optimal shortest-vector claim, unbounded price or infinite exclusion.
"""
import json
import random
import sys
from fractions import Fraction as F
from math import comb, gcd, log, prod
from pathlib import Path

from flint import ctx, fmpq_mat, fmpz_mat
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checks import checker, require
from filters import binary, data, divide_linear, native
from jets import congruence, dot, jet, point, rank_mod, strip, threshold
from linear_checks import direct_pade, shift_bound
from realizers import realize
from windows import kernel_basis, weak_pade_slack, window

ctx.threads = 1


def read(name):
    return json.loads((HERE / 'assets' / name).read_text())


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def weighted(a, beta):
    return sum((abs(x) * beta ** i for i, x in enumerate(a)), F(0))


def charge(row, R, q):
    G, denominator = int(row['g']), int(row['filter_denominator'])
    C = list(map(F, row['C']))
    h = max(i for i, x in enumerate(C) if x)
    require(denominator % (G // gcd(G, R * q ** h)) == 0,
            'all-prime source-filter content charge')


def filters():
    for old in read('native_filters.json'):
        rec = native(old['n0'], old['N'], old['m'], old['c'])
        require(rec == old, 'complete native source, Gamma, lifts and filter coefficients')
        for key, R, q in (('source', old['c'], 2), ('gamma', -(old['m'] - 1), 1)):
            if key in rec and not rec[key]['zero']:
                charge(rec[key], R, q)
    for old in read('binary_filters.json'):
        rec = binary(old['p'], old['q'], old['N'])
        require(rec == old, 'complete native binary realizer and primitive source image')
        charge(rec['filter'], rec['p'] - rec['q'], rec['q'])


def primitive_lifts():
    records = []
    for rec in read('source_lifts.json'):
        N, L = rec['N'], rec['L']
        e, w = list(map(int, rec['word'])), list(map(int, rec['w']))
        y = 1
        ys = []
        for bit in e:
            ys.append(y)
            require(bit == y % 2, 'unchanged auxiliary ceiling source digit')
            y = (3 * y + bit) // 2
        T, B, _ = data(window(e, N, L))
        vals = [dot([int(B[i, j]) for j in range(N + 1)], ys[1:N + 2][::-1])
                for i in range(B.nrows())]
        require(gcd(*vals) == 2 ** L, 'full primitive source image')
        relation = rec['shift']['relations'][0]
        C = list(map(int, relation['filter']))
        require(list(map(int, relation['b'])) == [3, -2], 'native forward operator')
        cvalue = sum((F(c) * F(3, 2) ** i for i, c in enumerate(C)), F(0))
        require(cvalue == F(1, 2 ** L), 'full source filter denominator')
        for j in range(1, N + 1):
            require(2 * w[j] - 3 * w[j - 1] == sum(c * e[j + i] for i, c in enumerate(C)),
                    'literal shift equation of retained integer lift')
        for i in range(B.nrows()):
            require(dot([int(B[i, j]) for j in range(N + 1)], w[::-1]) * 2 ** L == vals[i],
                    'lift is the primitive source dual, with sign fixed')
        v = fmpq_mat([[x] for x in w[::-1]])
        projection = v - fmpq_mat(T).transpose() * fmpq_mat(T * T.transpose()).inv() * fmpq_mat(T) * v
        norm2 = sum(F(str(projection[i, 0])) ** 2 for i in range(N + 1))
        require(norm2 == F(rec['projection_norm_squared']) and norm2 > 0,
                'exact nonzero dual norm')
        extended = fmpz_mat([[e[j + s] for j in range(1, N)] for s in range(L + 2)])
        require(extended.rank() == L + 2, 'independent windows for first-order filter elimination')
        vL = pow(3 ** L, -1, 2 ** L)
        if 2 * vL > 2 ** L:
            vL -= 2 ** L
        u = (1 - vL * 3 ** L) // 2 ** L
        target = [u] + [0] * (L - 1) + [vL]
        change = divide_linear([target[i] - C[i] for i in range(L + 1)], 3, 2)
        require(all(h.denominator == 1 for h in change), 'integral sparse-filter change')
        neww = [w[j - 1] + sum(int(h) * e[j + i] for i, h in enumerate(change))
                for j in range(1, N + 2)]
        for j in range(1, N + 1):
            require(2 * neww[j] - 3 * neww[j - 1] == u * e[j] + vL * e[j + L],
                    'two-term filter preserves exact primitive dual class')
        require(abs(u) >= F(3, 2) ** L - F(1, 2 ** L), 'sparse filter has its full height cost')
        change2 = divide_linear([2 ** L * C[0] - 1] + [2 ** L * x for x in C[1:]], 3, 2)
        require(all(h.denominator == 1 for h in change2), 'integral constant-filter change')
        restored = [2 ** L * w[j - 1] - sum(int(h) * e[j + i] for i, h in enumerate(change2))
                    for j in range(1, N + 2)]
        require(restored == ys[1:N + 2], 'paying the multiplier restores the original source states')
        records.append(dict(N=N, L=L, sparse_filter=list(map(str, target)),
                            transformed_lift=list(map(str, neww))))
    return records


def skew_and_pade():
    records = []
    for rec in read('periods.json'):
        e, N, L = list(map(int, rec['word'])), rec['N'], rec['L']
        period = list(map(int, rec['period_word']))
        require(e == [period[j % len(period)] for j in range(len(e))], 'retained periodic word')
        require(weak_pade_slack(e, L) == rec['pade_slack'], 'exact finite weak-Pade predicate')
        B = kernel_basis(e, N, L)
        gram = B * B.transpose()
        determinant = int(gram.det())
        dual = fmpq_mat(gram).inv() * fmpq_mat(B)
        integral = fmpz_mat([[int(dual[i, j] * determinant) for j in range(B.ncols())]
                            for i in range(B.nrows())])
        content = gcd(*(int(x) for row in integral.tolist() for x in row))
        reduced = fmpz_mat([[int(x) // content for x in row] for row in integral.tolist()]).lll()
        best = min(reduced.tolist(), key=lambda row: sum(int(x) ** 2 for x in row))
        f = [F(int(x) * content, determinant) for x in best]
        require(any(f), 'nonzero exhibited dual vector')
        require(all(dot(f, row) == 0 for row in window(e, N, L)),
                'exhibited dual vector lies in the real kernel')
        require(all(dot(f, list(map(int, row))).denominator == 1 for row in B.tolist()),
                'exhibited vector pairs integrally with the saturated kernel')
        norm2 = sum(x * x for x in f)
        records.append(dict(N=N, L=L, period=rec['period'], dual_norm_squared=str(norm2),
                            skew_lower_rate=-(log(norm2.numerator) - log(norm2.denominator)) / (2 * N)))
    for rec in read('shift_relations.json'):
        e, w = list(map(int, rec['word'])), list(map(int, rec['w']))
        N, L = rec['N'], rec['L']
        require(weak_pade_slack(e, L) == rec['pade_slack'], 'structured-word Pade predicate')
        rel = rec['shift']
        r = rel['r']
        if rel['type'] == 'shift_relation':
            for row in rel['relations']:
                B, C = list(map(int, row['b'])), list(map(int, row['filter']))
                require(any(B), 'nonzero retained shift operator')
                for j in range(1, N + 2 - r):
                    require(sum(b * w[j - 1 + i] for i, b in enumerate(B)) +
                            sum(c * e[j + i] for i, c in enumerate(C)) == 0,
                            'retained full shift-filter relation')
    rng = random.Random(20261028)
    for N, L in ((8, 3), (12, 7), (20, 15)):
        for _ in range(40):
            e = [rng.randrange(2) for _ in range(N + L + 1)]
            require((weak_pade_slack(e, L) <= 0) == direct_pade(e, L), 'Pade test agrees with exact rational rank')
    require(shift_bound() == 60, 'sixty independent exact shift-wedge checks')
    return records


def jet_lattices():
    records = []
    for rec in read('jet_lattices.json'):
        p, q, N, L, H = (rec[k] for k in ('p', 'q', 'N', 'L', 'H'))
        e, ys = list(map(int, rec['original_word'])), list(map(int, rec['source_states']))
        for j, bit in enumerate(e):
            require(q * ys[j + 1] == p * ys[j] + (p - q) * bit, 'exact chart source sequence')
        if p == 3:
            require(ys[0] == 1 and all(e[j] == ys[j] % 2 for j in range(len(e))), 'fixed ceiling control')
        else:
            old = next(x for x in read('binary_filters.json') if x['p'] == p)
            require(ys[0] == int(old['normalized_source']), 'retained guarded ordinary source')
        T, B, _ = data(window(e, N, L))
        base_gram = int((B * B.transpose()).det())
        d, index = B.nrows(), 1
        require(T.rank() == L and d == N + 1 - L, 'saturated kernel dimension')
        for stage in rec['stages']:
            s, t = stage['jet_count'], stage['precision']
            require(t == threshold(N, s - 1, p, q, H), 'exact strict jet threshold')
            B, increment = congruence(B, jet(N, s - 1, p, q), p ** t)
            require(increment == int(stage['index']), 'exact relative congruence index')
            index *= increment
            vectors = []
            for row in stage['vectors']:
                a = list(map(int, row['a']))
                vectors.append(a)
                require(all(dot(a, list(map(int, r))) == 0 for r in T.tolist()), 'stored vector lies in original kernel')
                for j in range(s):
                    require(dot(a, jet(N, j, p, q)) % p ** threshold(N, j, p, q, H) == 0,
                            'stored vector satisfies every preceding jet congruence')
                order, b = strip(a, p, q)
                require(order == row['root_order'] and b == list(map(int, row['peeled'])), 'exact primitive root divisions')
                require(sum(map(abs, a)) == int(row['l1']) and point(b, p, q) == F(row['peeled_point']),
                        'retained norm and rational point')
                padded = b + [0] * (N + 1 - len(b))
                stays = all(dot(padded, list(map(int, r))) == 0 for r in T.tolist())
                good = F(p, q) ** (N + 1) * abs(point(b, p, q)) > sum(map(abs, b))
                require(stays == row['stays_in_kernel'] and good == row['useful'], 'finite kernel and useful-value predicates')
                if stays:
                    z = dot(padded, ys[1:N + 2][::-1])
                    require(z == int(row['source_value']) and z % q ** L == 0, 'unchanged source value and conductor')
                if sum(map(abs, a)) < (p - q) * q ** L:
                    for k in range(N + 1 - order, N + 1 + L):
                        require(sum(c * e[k - i] for i, c in enumerate(b)) == 0, 'every added predecessor equation')
                if order < s and sum(map(abs, a)) <= H:
                    require(stays and good and z != 0, 'conditional useful-row constructor')
            V = fmpz_mat(vectors)
            require(int((V * V.transpose()).det()) == base_gram * index ** 2,
                    'stored vectors form the full congruence lattice by covolume')
            require(min(sum(map(abs, a)) for a in vectors) == int(stage['min_l1']),
                    'minimum among exhibited basis vectors only')
            joint = window(e, N, L) + [jet(N, j, p, q) for j in range(s)]
            if rank_mod(joint, 3) == L + s:
                require(index == p ** sum(threshold(N, j, p, q, H) for j in range(s)), 'full index from unit minor')
            if 2 * s <= d:
                extended = fmpz_mat([[e[N + 1 - s + t - i] for i in range(N - s + 1)] for t in range(L + s)])
                require(extended.rank() == L + s, 'full extended rank at tested rank-escape scales')
                require(H ** (4 * s) <= (N + 1) ** (2 * s) * d ** d * index ** 2 * base_gram,
                        'displayed sufficient rank-escape inequality fails in this case')
        records.append(dict(p=p, q=q, N=N, index=str(index), kernel_gram=str(base_gram)))
    return records


def index_discounts_and_traps():
    data_in = read('index_discounts.json')
    N, L = data_in['N'], data_in['L']
    for rec in data_in['witnesses']:
        e = list(map(int, rec['word']))
        for old in rec['charts']:
            p, q = old['p'], old['q']
            T, B, _ = data(window(e, N, L))
            values = [dot(list(map(int, r)), jet(N, 0, p, q)) for r in B.tolist()]
            G = gcd(*values)
            last = gcd(*(int(B[i, N]) for i in range(B.nrows())))
            require(G == int(old['evaluation_image']) and last == int(old['last_coordinate_image']),
                    'exact jet image and last-coordinate image')
            modulus = p ** old['precision']
            require(modulus // gcd(modulus, G) == int(old['actual_index']), 'actual discounted index')
            require(realize(e, p, q) == old['realizer'], 'all ordinary parities and original affine banks')
            if rec['kind'] == 'full_degree':
                require(G == last == 3 and int(old['discount']) == 3, 'arithmetic saving without degree drop')
                a = [-6, -1, 2, -5, 2, 0, 1, 0, 3]
                require(all(dot(a, r) == 0 for r in window(e, N, L)), 'explicit full-degree integer row')
            else:
                require(last == 0 and int(old['discount']) == p ** 5, 'separate degree-drop saving')
    trap = read('root_trap.json')
    e, b, N, L = list(map(int, trap['word'])), trap['B'], trap['N'], trap['L']
    for p, q, expected in ((9, 8, 272), (3, 2, 80)):
        a = multiply(b, [-q, p])
        require(sum(map(abs, a)) == expected, 'root-trap norm')
        require(all(dot(a, r) == 0 and dot(b + [0], r) == 0 for r in window(e, N, L)), 'root trap in same finite kernel')
        require(point(a, p, q) == 0 and point(b, p, q) != 0, 'exact root followed by nonzero point')
        require(F(p, q) ** (N + 1) * abs(point(b, p, q)) < sum(map(abs, b)), 'single value congruence loses useful-value inequality')
    require(272 < (9 - 8) * 8 ** 18 and 9 ** 27 > 272 * 8 ** 25,
            'root trap meets both exact conductor and precision hypotheses')
    require(point(b, 9, 8) == F(-560495173560457756672, 8862938119652501095929),
            'root trap exact rational value at the native parameter')
    ys = [1]
    for bit in e:
        require(bit == ys[-1] % 2, 'root-trap word is the fixed auxiliary ceiling prefix')
        ys.append((3 * ys[-1] + bit) // 2)
    require(point(b, 3, 2) == F(512, 3 ** 23) and
            dot(b + [0], ys[1:N + 2][::-1]) == 0,
            'auxiliary root trap has the exact tiny point and zero source value')
    return [realize(e, p, q) for p, q in ((9, 8), (243, 128), (2187, 2048))]


def identities_and_weighted():
    rng = random.Random(20261028)
    for p, q in ((3, 2), (9, 8), (243, 128), (2187, 2048)):
        for N in range(4, 13):
            for s in range(min(4, N)):
                b = [rng.randrange(-3, 4) for _ in range(N - s + 1)]
                b[-1] = 1
                if point(b, p, q) == 0:
                    b[0] += 1
                a = b
                for _ in range(s):
                    a = multiply(a, [-q, p])
                require(strip(a, p, q) == (s, b), 'exact root multiplicity')
                require(all(dot(a, jet(N, j, p, q)) == 0 for j in range(s)), 'vanishing lower Hasse jets')
                require(F(dot(a, jet(N, s, p, q))) == (-q) ** s * p ** (N - s) * point(b, p, q), 'first nonzero jet identity')
                require(sum(map(abs, a)) >= p ** s, 'leading-coefficient root cap')
        B = fmpz_mat([[int(i == j) for j in range(8)] for i in range(8)])
        for j, t in enumerate((5, 3, 4, 1)):
            B, index = congruence(B, jet(7, j, p, q), p ** t)
            require(index == p ** t, 'independent ambient jet index')
        beta = F(q, p)
        for degree in range(1, 11):
            b = [rng.randrange(-3, 4) for _ in range(degree + 1)]
            b[-1] = 1
            a = multiply(b, [-q, p])
            bv = [F(0)] + [x * beta ** i for i, x in enumerate(b)] + [F(0)]
            require(weighted(a, beta) == q * sum(abs(y - x) for x, y in zip(bv, bv[1:])), 'weighted total-variation identity')
            for s in range(1, 5):
                a = multiply(a, [-q, p]) if s > 1 else a
                require(weighted(b, beta) <= F(comb(len(a) - 1, s), q ** s) * weighted(a, beta), 'weighted inverse-difference bound')
    cases = []
    for rec in read('jet_lattices.json'):
        if rec['N'] != 24:
            continue
        p, q, N, L = (rec[k] for k in ('p', 'q', 'N', 'L'))
        e = list(map(int, rec['original_word']))
        bounds = [int(F(N * N, N + 1) * F(p, q) ** i) for i in range(N + 1)]
        H = sum(bounds)
        require(weighted(bounds, F(q, p)) <= N * N, 'weighted coefficient box budget')
        cap = 0
        while p ** (cap + 1) <= H:
            cap += 1
        domain = prod(x + 1 for x in bounds)
        image = prod(dot(bounds, r) + 1 for r in window(e, N, L)) * p ** sum(threshold(N, j, p, q, H) for j in range(cap + 1))
        require(domain <= image, 'exact weighted pigeonhole sufficient criterion fails')
        cases.append(dict(p=p, q=q, domain=str(domain), image_bound=str(image)))
    p, q, N, L = 243, 128, 12, 9
    b = [q * q, p * q, p * p]
    a = [-q ** 3, 0, 0, p ** 3]
    require(multiply(b, [-q, p]) == a, 'weighted counterexample factorization')
    require((p - q) * weighted(b, F(q, p)) > weighted(a, F(q, p)), 'old weighted norm saving is false')
    require(sum(map(abs, a)) < (p - q) * q ** L, 'counterexample respects root-removal conductor')
    return dict(boxes=cases, weighted_counterexample=realize([0] * (N + L + 2), p, q))


def affine_controls():
    records = []
    for n0, m, c in ((5, 3, -1), (7, 3, -1), (17, 3, -1), (1, 5, 1), (13, 5, 1)):
        n, bank, odd, clock, word = n0, 0, 0, 0, ''
        while True:
            bit = n % 2
            word += str(bit)
            if bit:
                bank = m * bank + c * 2 ** clock
                odd += 1
                n = (m * n + c) // 2
            else:
                n //= 2
            clock += 1
            require(n > 0 and 2 ** clock * n == m ** odd * n0 + bank, 'actual affine cycle and original bank')
            if n == n0:
                break
            require(clock < 30, 'finite declared cycle bound')
        records.append(dict(source=n0, m=m, c=c, word=word, p=m ** odd, q=2 ** clock, bank=bank))
    require(records[1] == dict(source=7, m=3, c=-1, word='101', p=9, q=8, bank=-7), 'negative-carry phase gives normalized y=1')
    for p, q, R in ((3, 2, 2), (9, 8, 1), (243, 128, 115), (2187, 2048, 139)):
        bits = [1, 0, 1, 1]
        h = len(bits)
        C = sum(e * p ** (h - 1 - i) * q ** i for i, e in enumerate(bits))
        y = F(7)
        y1 = (p ** h * y + R * C) / q ** h
        D = (p ** h - q ** h) * y + R * C
        D1 = (p ** h - q ** h) * y1 + R * C
        require(D > 0 and q ** h * D1 == p ** h * D, 'positive-period numerator identity without coprime carry')
    return records


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        filters()
        results['primitive_lifts'] = primitive_lifts()
        results['finite_skew'] = skew_and_pade()
        results['jets'] = jet_lattices()
        results['root_trap_realizers'] = index_discounts_and_traps()
        results['weighted'] = identities_and_weighted()
        results['controls'] = affine_controls()
    except Exception as exc:
        checker.check('complete declared finite replay', False, f'{type(exc).__name__}: {exc}')
        print(f'{type(exc).__name__}: {exc}', flush=True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'records.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

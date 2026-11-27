"""Exact original-source polynomial and complete-class computations. No finite grid proves an H1 supplier."""
from pathlib import Path
import sys, json, math, time
from fractions import Fraction as F
from math import gcd, comb, isqrt
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
P = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence'
sys.path.insert(0, str(P / 'polynomial_clocks/evidence'))
from util.checks import perturbed_states, polynomial_det
from util.windows import fast_residue
from util.affine import v
from flint import fmpz_mat, fmpq_poly, fmpq
SOURCES = {'base': lambda n: 0, 'pow2': lambda n: int(n > 0 and n & n - 1 == 0), 'tm': lambda n: n.bit_count() % 2}
from tools import Checker
CHECKS = Checker(quiet=True)

def require(condition, message):
    if not CHECKS.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))

def valuation(x, p):
    x = F(x)
    return v(x.numerator, p) - v(x.denominator, p) if x else None

def determinant_polynomial(entries):
    h = len(entries)
    denprod = 1
    rows = []
    for row in entries:
        den = 1
        for pair in row:
            for a in pair:
                den = math.lcm(den, a.denominator)
        denprod *= den
        rows.append([[int(a * den) for a in pair] for pair in row])
    values = [int(fmpz_mat([[row[j][1] + x * row[j][0] for j in range(h)] for row in rows]).det()) for x in range(h + 1)]
    poly = fmpq_poly([])
    basis = fmpq_poly([1])
    diffs = values
    for k in range(h + 1):
        poly += basis * diffs[0]
        diffs = [diffs[j + 1] - diffs[j] for j in range(len(diffs) - 1)]
        basis = basis * fmpq_poly([-k, 1]) / (k + 1)
    require(all((a.denominator == 1 for a in poly)), 'all((a.denominator == 1 for a in poly))')
    coeff = [int(a.numerator) for a in poly]
    content = gcd(*coeff)
    if not content:
        return None
    w = [a // content for a in coeff]
    require(poly(h + 2) == int(fmpz_mat([[row[j][1] + (h + 2) * row[j][0] for j in range(h)] for row in rows]).det()), 'poly(h + 2) == int(fmpz_mat([[row[j][1] + (h + 2) * row[j][0] for j in range(h)] for row in rows]).det())')
    return (w, F(content, denprod))

def price(w, root, bits):
    val = 0
    mod = 1 << bits
    for c in reversed(w):
        val = (val * root + c) % mod
    require(val, 'val')
    vv = (val & -val).bit_length() - 1
    height = sum((abs(c) for c in w))
    return {'degree': len(w) - 1, 'valuation': vv, 'height_bits': height.bit_length(), 'margin': vv - height.bit_length()}

def row_annihilator():
    q = F(243, 64)
    alpha1 = F(512, 6561)
    d = 2
    k = 1
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    bits = 50000
    for name, eps in SOURCES.items():
        st = perturbed_states(40, eps)
        root = fast_residue(bits, eps)
        vs = {n: tuple((x * F(2 ** (13 * (n + 1)), 3 ** (8 * n)) for x in st[n + 1])) for n in range(36)}
        for h in (2, 3, 4, 6, 8):
            modes = ('plain', 'leading_ratio', 'constant_ratio') if a else ('plain', 'leading_ratio')
            for mode in modes:
                entries = []
                for i in range(h):
                    row = []
                    if i:
                        n = d * (a + i)
                        lam = alpha1 ** d * F(8 + eps(n), 8 + eps(n - d))
                        if mode == 'constant_ratio':
                            lam = vs[n][1] / vs[n - d][1]
                    for j in range(h):
                        n = d * (a + i + j)
                        pair = vs[n]
                        if i and mode != 'plain':
                            pair = tuple((x - lam * y for x, y in zip(pair, vs[n - d])))
                        row.append(tuple((x * q ** (-k * i * j) for x in pair)))
                    entries.append(row)
                out = determinant_polynomial(entries)
                if out is None:
                    print(json.dumps(dict(source=name, h=h, mode=mode, zero=True)), flush=True)
                    continue
                w, scale = out
                print(json.dumps(dict(source=name, a=a, h=h, mode=mode, raw_nu3=valuation(scale, 3), raw_nu2=valuation(scale, 2), **price(w, root, bits))), flush=True)

def literal_source(eps, N, depth=lambda i: 4 * i + 8):
    cs = [0] * (N + 1)
    odd = even = 0
    i = 1
    while odd <= N:
        word = 'O' * depth(i) + 'E' + 'OE' * (i - 1) + ('EO' if eps(i) else 'OE')
        for ch in word:
            if odd > N:
                break
            if ch == 'O':
                odd += 1
            else:
                cs[odd] += 1 << even
                even += 1
        i += 1
    return cs

def full_contacts():
    sys.path.insert(0, str(P / 'complete_classes/evidence/util'))
    import joint_common as H
    from value_classes import affine_cvp
    bits = 1024
    choices = [tuple(map(int, p.split(':'))) for p in sys.argv[2:]] or [(79, 154), (82, 154), (134, 264), (137, 264)]
    for name, eps in SOURCES.items():
        cs = literal_source(eps, max((N for _, N in choices)) + 70)
        Cmod = fast_residue(bits, eps)
        check = -sum((c * pow(2, j, 1 << bits) * pow(pow(3, j, 1 << bits), -1, 1 << bits) for j, c in enumerate(cs))) % (1 << bits)
        safe = min((j + valuation(c, 2) for j, c in enumerate(cs) if c and j > max((N for _, N in choices))))
        require((check - Cmod) % (1 << min(safe, bits)) == 0, '(check - Cmod) % (1 << min(safe, bits)) == 0')
        H.C0 = Cmod
        H.F = fmpq_poly(cs)
        for n, N in choices:
            H.G = n
            H.wc = 1 << n
            start = time.monotonic()
            print(json.dumps(dict(event='build', source=name, n=n, N=N)), flush=True)
            S = H.setup(n, N)
            natural = min((j + valuation(c, 2) for j, c in enumerate(cs) if c and j >= N))
            for t in sorted({S['nu'], natural}):
                require(S['nu'] <= t < bits, "S['nu'] <= t < bits")
                basis, target = H.klass(S, t)
                ans, cert = affine_cvp(target, basis, cap=100000)
                dual = H.odd_dual(target, basis)
                coeff = H.decode(ans)
                U = H.pair(coeff, n)
                H.contact(U, H.F, n, N)
                av, bv = H.image(U, n)
                require(H.v2(av * Cmod + bv) == t, 'H.v2(av * Cmod + bv) == t')
                pp = H.price(U, n, Cmod)
                rec = dict(source=name, n=n, N=N, t=t, nu=S['nu'], rank=S['rank'], natural=natural, guaranteed=t - isqrt(2 * int(fmpq(cert['norm2']))).bit_length(), primitive_margin=pp['margin'], exact_primal=cert['exact_minimum'], exact_dual=dual['exact_minimum'], primal_nodes=cert['nodes'], dual_nodes=dual['nodes'], norm2=cert['norm2'], dual_minimum2=dual['minimum2'], coefficients=coeff, seconds=round(time.monotonic() - start, 2))
                print(json.dumps(rec), flush=True)

def derivatives():
    bits = 200000
    for name in ('base', 'pow2', 'tm'):
        eps = SOURCES[name]
        root = fast_residue(bits, eps)
        st = perturbed_states(100, eps)
        for a, h in ((1, 8), (1, 16), (8, 4), (16, 8), (32, 16)):
            w, stats = polynomial_det(a + 1, h, st)
            out = []
            for r in range(h):
                coeff = [comb(j, r) * w[j] for j in range(r, len(w))]
                g = gcd(*coeff)
                coeff = [c // g for c in coeff]
                pp = price(coeff, root, bits)
                pp['derivative'] = r
                pp['per_degree'] = pp['margin'] / pp['degree']
                out.append(pp)
            print(json.dumps(dict(source=name, a=a, h=h, derivatives=out)), flush=True)

def rank_formula():
    import random
    from functools import lru_cache
    rng = random.Random(7301)
    bits = 2000
    mod = 1 << bits
    inv3 = pow(3, -1, mod)

    @lru_cache(None)
    def term(e2, e3):
        return (pow(inv3, e3, mod) << e2) % mod

    def val_at_seed(n, eps):
        total = 0
        for ell in range(1, 50):
            nn = n + ell
            tri = ell * n + ell * (ell + 1) // 2
            b1 = 9 * nn + 6 * tri - 1
            b2 = 7 * nn + 6 * tri
            if min(b1, b2) >= bits:
                break
            total -= (8 + eps(nn)) * term(b1, 8 * nn + 5 * tri)
            total += 3 * term(b2, 7 * nn + 5 * tri)
        else:
            raise ArithmeticError('tail cutoff insufficient')
        return total % mod
    cases = checks = 0
    missed = []
    for case in range(24):
        seq = [rng.randrange(2) for _ in range(100)]
        eps = SOURCES['pow2'] if case == 0 else SOURCES['tm'] if case == 1 else lambda n: seq[n]
        vals = [val_at_seed(n, eps) for n in range(18)]
        for a in range(4):
            for h in range(1, 9):
                minor = int(fmpz_mat([[eps(a + 1 + i + j) for j in range(h - 1)] for i in range(h - 1)]).det()) if h > 1 else 1
                cases += 1
                if minor % 2 == 0:
                    continue
                entries = vals[a:a + 2 * h - 1]
                det = int(fmpz_mat([[entries[i + j] for j in range(h)] for i in range(h)]).det()) % mod
                require(det, 'det')
                measured = (det & -det).bit_length() - 1
                predicted = 15 * h * h + (15 * a - 5) * h - 2 * a + 3
                require(measured == predicted, (case, a, h, measured, predicted))
                checks += 1
    print(json.dumps(dict(cases=cases, odd_cofactor_cases=checks, exact=True)), flush=True)

def kernel_split():
    sys.path.insert(0, str(P / 'complete_classes/evidence/util'))
    import joint_common as H
    from flint import fmpq_mat

    def lg(q):
        return math.log2(abs(int(q.numerator))) - math.log2(int(q.denominator))
    for name, eps in SOURCES.items():
        H.F = fmpq_poly(literal_source(eps, 340))
        H.C0 = fast_residue(1024, eps)
        for n, N, t in ((79, 154, 216), (82, 154, 216), (134, 264, 332), (137, 264, 332)):
            H.G = n
            H.wc = 1 << n
            S = H.setup(n, N)
            basis, target = H.klass(S, t)
            ker, ext, quot = H.split_basis(basis, lambda z: z[-2:])
            ker = H.mrows(fmpz_mat(ker).lll())
            A = fmpq_mat([[H.dot(a, b) for b in ker] for a in ker])
            Ai = A.inv()
            B = fmpq_mat([[H.dot(a, b) for b in ext] for a in ker])
            Km = fmpq_mat(ker)
            EP = fmpq_mat(ext) - B.transpose() * Ai * Km
            TP = fmpq_mat([target]) - fmpq_mat([[H.dot(target, a) for a in ker]]) * Ai * Km
            eb = [[EP[i, j] for j in range(EP.ncols())] for i in range(EP.nrows())]
            im = H.odd_dual([TP[0, j] for j in range(TP.ncols())], eb)
            full = H.odd_dual(target, basis)
            require(im['exact_minimum'] and full['exact_minimum'], "im['exact_minimum'] and full['exact_minimum']")
            iw = [fmpq(x, full['denominator']) for x in full['numerator']]
            restrictions = [H.dot(iw, k) for k in ker]
            require(all((x.denominator == 1 for x in restrictions)), 'all((x.denominator == 1 for x in restrictions))')
            mulow = min(fmpq(im['minimum2']), 1 / max((H.dot(k, k) for k in ker)))
            require(mulow <= fmpq(full['minimum2']) <= fmpq(im['minimum2']), "mulow <= fmpq(full['minimum2']) <= fmpq(im['minimum2'])")
            print(json.dumps(dict(source=name, n=n, N=N, t=t, kernel_rank=len(ker), full_theta_log2=t + 1 + lg(fmpq(full['minimum2'])) / 2, image_theta_log2=t + 1 + lg(fmpq(im['minimum2'])) / 2, basis_theta_lower_log2=t + 1 + lg(mulow) / 2, minimizer_vanishes_on_image_kernel=not any(restrictions), kernel_restriction=[int(x) for x in restrictions], full_mu2=full['minimum2'], image_mu2=im['minimum2'], lower_mu2=str(mulow))), flush=True)

def basis_sweep():
    sys.path.insert(0, str(P / 'complete_classes/evidence/util'))
    import joint_common as H
    bits = 2048
    for name, eps in SOURCES.items():
        cs = literal_source(eps, 600)
        H.F = fmpq_poly(cs)
        H.C0 = fast_residue(bits, eps)
        for i in (4, 6, 8):
            k = 5 * i * (i + 1) // 2 + 8 * i
            first_reset = k + 4 * (i + 1) + 8
            for N in (k + 1, first_reset, first_reset + 1):
                n = (N + 1) // 2 + 5
                H.G = n
                H.wc = 1 << n
                S = H.setup(n, N)
                if not S['rank']:
                    continue
                t = min((j + valuation(c, 2) for j, c in enumerate(cs) if c and j >= N))
                require(S['nu'] <= t < bits, "S['nu'] <= t < bits")
                basis, target = H.klass(S, t)
                B2 = max((H.dot(b, b) for b in basis))
                bound = t + 1 - (int(B2).bit_length() + 1) // 2
                print(json.dumps(dict(source=name, stage=i, n=n, N=N, t=t, nu=S['nu'], rank=S['rank'], whole_basis_theta_bits=bound, basis_max_norm2=str(B2))), flush=True)

def functional_tests():
    from util.functional import run
    kernels = {j: [2 ** (2 ** k - j) for k in range(5) if 0 <= 2 ** k - j <= 16] for j in range(9)}
    require(len({tuple(x) for x in kernels.values()}) == 9, 'len({tuple(x) for x in kernels.values()}) == 9')
    print(json.dumps(dict(retained_identities=run(), first_even_kernels=kernels)), flush=True)

def variable_clock():
    sys.path.insert(0, str(P / 'complete_classes/evidence/util'))
    import joint_common as H
    from util.checks import word_residue
    depth = lambda i: i * i + 12
    for name, eps in SOURCES.items():
        cs = literal_source(eps, 360, depth)
        word = ''.join(('O' * depth(i) + 'E' + 'OE' * (i - 1) + ('EO' if eps(i) else 'OE') for i in range(1, 16)))
        bits = 1024
        require(len(word) > bits, 'len(word) > bits')
        H.C0 = word_residue(word) % (1 << bits)
        H.F = fmpq_poly(cs)
        for i in (4, 6):
            k = sum((depth(j) + j for j in range(1, i + 1)))
            for N in (k + 1, k + depth(i + 1), k + depth(i + 1) + 1):
                n = (N + 1) // 2 + 5
                H.G = n
                H.wc = 1 << n
                S = H.setup(n, N)
                t = min((j + valuation(c, 2) for j, c in enumerate(cs) if c and j >= N))
                require(S['nu'] <= t < bits, "S['nu'] <= t < bits")
                basis, target = H.klass(S, t)
                B2 = max((H.dot(b, b) for b in basis))
                bound = t + 1 - (int(B2).bit_length() + 1) // 2
                print(json.dumps(dict(source=name, clock='i^2+12', stage=i, n=n, N=N, t=t, nu=S['nu'], rank=S['rank'], whole_basis_theta_bits=bound, basis_max_norm2=str(B2))), flush=True)
if __name__ == '__main__':
    {'rows': row_annihilator, 'contacts': full_contacts, 'derivatives': derivatives, 'rank': rank_formula, 'split': kernel_split, 'basis': basis_sweep, 'functional': functional_tests, 'variable_clock': variable_clock}[sys.argv[1]]()

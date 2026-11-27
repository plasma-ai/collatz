"""Exact original-source polynomial and complete-class computations. No finite grid proves an H1 supplier."""
from pathlib import Path
import sys, math, json, time
from fractions import Fraction as F
from flint import fmpq, fmpq_mat, fmpz_mat, fmpq_poly
import experiments as A
sys.path.insert(0, str(A.P / 'complete_classes/evidence/util'))
import joint_common as H
import common
from tools import Checker
CHECKS = Checker(quiet=True)

def require(condition, message):
    if not CHECKS.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))

def rows(M):
    return [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]

def fast_kernel(equations, columns=None):
    """Rational nullspace, then exact congruence saturation in its small rank.

    Every free coordinate is integral. Each pivot coordinate adds one exact
    congruence; its entire preimage is taken by a unimodular gcd transform.
    A final Smith check verifies primitivity independently of construction.
    """
    if not equations:
        return [[int(i == j) for j in range(columns)] for i in range(columns)]
    mat = fmpz_mat(equations)
    rr, rank = fmpq_mat(mat).rref()
    piv = [next((j for j in range(rr.ncols()) if rr[i, j])) for i in range(rank)]
    free = [j for j in range(rr.ncols()) if j not in piv]
    r = len(free)
    if not r:
        return []
    basis = fmpq_mat(r, rr.ncols())
    for i, j in enumerate(free):
        basis[i, j] = 1
        for k, p in enumerate(piv):
            basis[i, p] = -rr[k, j]
    coords = fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])
    for p in piv:
        den = math.lcm(*(int(basis[i, p].denominator) for i in range(r)))
        if den == 1:
            continue
        coeff = fmpz_mat([[int(den * basis[i, p])] for i in range(r)])
        v = coords * coeff
        vv = fmpz_mat([[int(v[i, 0]) % den] for i in range(r)])
        if not any((vv[i, 0] for i in range(r))):
            continue
        hv, tr = vv.hnf(transform=True)
        require(tr * vv == hv, 'tr * vv == hv')
        nz = [i for i in range(r) if hv[i, 0]]
        require(len(nz) == 1, 'len(nz) == 1')
        k = nz[0]
        mult = den // math.gcd(den, int(hv[k, 0]))
        for j in range(r):
            tr[k, j] *= mult
        coords = (tr * coords).hnf()
    answer = fmpq_mat(coords) * basis
    require(all((answer[i, j].denominator == 1 for i in range(r) for j in range(answer.ncols()))), 'all((answer[i, j].denominator == 1 for i in range(r) for j in range(answer.ncols())))')
    ans = fmpz_mat([[int(answer[i, j]) for j in range(answer.ncols())] for i in range(r)])
    require(mat * ans.transpose() == fmpz_mat(mat.nrows(), r), 'mat * ans.transpose() == fmpz_mat(mat.nrows(), r)')
    sf = ans.snf()
    require(all((sf[i, j] == int(i == j) for i in range(r) for j in range(sf.ncols()))), 'all((sf[i, j] == int(i == j) for i in range(r) for j in range(sf.ncols())))')
    return rows(ans)

def check_kernel():
    for name, eps in A.SOURCES.items():
        cs = A.literal_source(eps, 330)
        for n, N in ((47, 83), (79, 154), (82, 154), (134, 264), (137, 264)):
            eq = [[cs[i - j] if i >= j else 0 for j in range(n + 1)] for i in range(n, N)]
            started = time.monotonic()
            ans = fast_kernel(eq)
            old = H.checked_kernel(eq)
            require(fmpz_mat(ans).hnf() == fmpz_mat(old).hnf(), 'fmpz_mat(ans).hnf() == fmpz_mat(old).hnf()')
            print(json.dumps(dict(source=name, n=n, N=N, rank=len(ans), same=True, seconds=round(time.monotonic() - started, 3))), flush=True)

def basis_scale():
    common.kernel = fast_kernel
    name = sys.argv[2] if len(sys.argv) > 2 else 'pow2'
    eps = A.SOURCES[name]
    stages = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [10, 12, 16]
    extras = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [5, 10, 20]
    maxstage = max(stages)
    maxN = 5 * maxstage * (maxstage + 1) // 2 + 8 * maxstage + 4 * (maxstage + 1) + 9
    bits = 4 * maxN + 200
    cs = A.literal_source(eps, maxN + 80)
    H.F = fmpq_poly(cs)
    H.C0 = A.fast_residue(bits, eps)
    for stage in stages:
        k = 5 * stage * (stage + 1) // 2 + 8 * stage
        for N in [k + 1, k + 4 * (stage + 1) + 8, k + 4 * (stage + 1) + 9]:
            t = min((j + A.valuation(c, 2) for j, c in enumerate(cs) if c and j >= N))
            for extra in extras:
                n = (N + 1) // 2 + extra
                H.G = n
                H.wc = 1 << n
                print(json.dumps(dict(event='build', source=name, stage=stage, n=n, N=N, t=t)), flush=True)
                start = time.monotonic()
                S = H.setup(n, N)
                require(S['nu'] <= t < bits, "S['nu'] <= t < bits")
                bs, tau = H.klass(S, t)
                norm2s = [int(H.dot(b, b)) for b in bs]
                gram = fmpz_mat([[int(H.dot(a, b)) for b in bs] for a in bs])
                det = int(gram.det())
                require(det > 0, 'det > 0')
                max2 = max(norm2s)
                bound = t + 1 - (max2.bit_length() + 1) // 2
                necessary = t + 1 - math.log2(det) / (2 * len(bs))
                print(json.dumps(dict(source=name, stage=stage, n=n, N=N, t=t, extra=extra, rank=S['rank'], nu=S['nu'], basis_theta_bits=bound, covolume_ceiling_log2=necessary, basis_norm2_bits=[x.bit_length() for x in norm2s], max_norm2=str(max2), gram_det=str(det), seconds=round(time.monotonic() - start, 3))), flush=True)

def dual_witnesses():
    """One complete odd dual is an upper bound, not a minimum certificate.

    Work intrinsically with the complete Gram matrix. This avoids creating
    its many long ambient rational coordinates just to verify the bound.
    """
    common.kernel = fast_kernel
    eps = A.SOURCES['pow2']
    bits = 10000
    cs = A.literal_source(eps, 2000)
    H.F = fmpq_poly(cs)
    H.C0 = A.fast_residue(bits, eps)
    cases = [tuple(map(int, s.split(':'))) for s in sys.argv[2:]] or [(656, 1302, 1532)]
    for n, N, t in cases:
        H.G = n
        H.wc = 1 << n
        start = time.monotonic()
        S = H.setup(n, N)
        bs, tau = H.klass(S, t)
        gram = fmpq_mat([[H.dot(a, b) for b in bs] for a in bs])
        gi = gram.inv()
        phases = fmpq_mat([[2 * H.dot(tau, b) for b in bs]]) * gi
        require(all((phases[0, i].denominator == 1 for i in range(len(bs)))), 'all((phases[0, i].denominator == 1 for i in range(len(bs))))')
        choices = [i for i in range(len(bs)) if int(phases[0, i]) % 2]
        require(choices, 'choices')
        i = min(choices, key=lambda j: gi[j, j])
        mu2 = gi[i, i]
        theta2 = mu2 * 2 ** (2 * (t + 1))
        require((gi * gram)[i, i] == 1 and all(((gi * gram)[i, j] == int(i == j) for j in range(len(bs)))), '(gi * gram)[i, i] == 1 and all(((gi * gram)[i, j] == int(i == j) for j in range(len(bs))))')
        max2 = max((int(H.dot(b, b)) for b in bs))
        d = int(gram.det())
        r = len(bs)
        require(d > 0, 'd > 0')
        print(json.dumps(dict(source='pow2', n=n, N=N, t=t, rank=r, nu=S['nu'], witness_basis_index=i, twice_phase=str(phases[0, i]), dual_norm2=str(mu2), theta2=str(theta2), theta_upper_log2=(math.log2(int(theta2.numerator)) - math.log2(int(theta2.denominator))) / 2, theta_less_than_one=theta2 < 1, every_basis_B_gt_2_to_tplus1=d > 2 ** (2 * r * (t + 1)), basis_theta_bits=t + 1 - (max2.bit_length() + 1) // 2, seconds=round(time.monotonic() - start, 3))), flush=True)

def weighted_tests():
    """Complete weighted metric; all original image coordinates remain.

    Coefficient degree j has weight 2^G (2/3)^j. The integer embedding
    below multiplies the ENTIRE metric by 3^G, which the bound pays back.
    No unweighted norm bound is inferred from a weighted certificate.
    """
    common.kernel = fast_kernel
    oldembed = H.embed

    def weighted_embed(rr, n):
        U = H.pair(rr, n)
        coeff = H.rows([U], H.G)[0]
        weights = [(1 << H.G + j) * 3 ** (H.G - j) for j in range(H.G + 1)]
        weights += weights[:-1]
        return [x * w for x, w in zip(coeff, weights)] + [3 ** H.G * x for x in H.image(U, H.G)]
    cases = [('pow2', 656, 1302, 1532), ('tm', 447, 884, 1036), ('base', 209, 408, 474)]
    for name, n, N, t in cases:
        eps = A.SOURCES[name]
        H.F = fmpq_poly(A.literal_source(eps, N + 100))
        H.C0 = A.fast_residue(4 * N + 300, eps)
        H.G = n
        H.wc = 1 << n
        start = time.monotonic()
        S = H.setup(n, N)
        H.embed = weighted_embed
        bs, tau = H.klass(S, t)
        max2 = max((int(H.dot(b, b)) for b in bs))
        theta2 = fmpq(2 ** (2 * (t + 1)) * 9 ** n, max2)
        bound = H.floor_log2(theta2) // 2
        require(len(bs[0]) == 2 * n + 3, 'len(bs[0]) == 2 * n + 3')
        candidates = []
        modulus = 1 << 4 * N + 300
        for row_index, row in enumerate(bs):
            require(all((x % 3 ** n == 0 for x in row[-2:])), 'all((x % 3 ** n == 0 for x in row[-2:]))')
            aa, bb = [x // 3 ** n for x in row[-2:]]
            content = math.gcd(aa, bb)
            if not content:
                continue
            pa, pb = (aa // content, bb // content)
            value = (pa * H.C0 + pb) % modulus
            if not value:
                continue
            vv = (value & -value).bit_length() - 1
            margin = vv - (abs(pa) + abs(pb)).bit_length()
            candidates.append((margin, row_index, pa, pb, content, vv))
        require(candidates, 'candidates')
        margin, j, pa, pb, content, vv = max(candidates)
        weights = [(1 << n + k) * 3 ** (n - k) for k in range(n + 1)]
        weights += weights[:-1]
        require(all((x % wt == 0 for x, wt in zip(bs[j][:-2], weights))), 'all((x % wt == 0 for x, wt in zip(bs[j][:-2], weights)))')
        coeff = [x // wt for x, wt in zip(bs[j][:-2], weights)]
        U = H.pair(coeff, n)
        H.contact(U, H.F, n, N)
        require(H.image(U, n) == (pa * content, pb * content), 'H.image(U, n) == (pa * content, pb * content)')
        witness = dict(source=name, n=n, N=N, t=t, rank=S['rank'], row=j, coefficients=coeff, primitive_image=[pa, pb], image_content=content, primitive_value_v2=vv, primitive_margin=margin, original_aux_coefficient_l1_bits=sum((abs(x) for x in coeff)).bit_length())
        witness_path = Path(__file__).resolve().parent.parent / 'output' / f'weighted_witness_{name}_{n}_{N}.json'
        witness_path.write_text(json.dumps(witness) + '\n')
        print(json.dumps(dict(source=name, n=n, N=N, t=t, rank=S['rank'], nu=S['nu'], weighted_basis_theta_bits=bound, scaled_max_norm2=str(max2), whole_metric_denominator=str(3 ** n), selected_primitive_margin=margin, selected_primitive_value_v2=vv, selected_aux_l1_bits=witness['original_aux_coefficient_l1_bits'], witness_file=witness_path.name, seconds=round(time.monotonic() - start, 3))), flush=True)
    H.embed = oldembed

def prefix_tests():
    """Full-prefix weighted norm and binary character, at one integer each."""
    common.kernel = fast_kernel
    w = fmpq(2, 3)

    def norm2(U, n):
        coeff = sum((fmpq(z[j]) ** 2 * w ** (2 * j) for z in U for j in range(len(z))))
        im = H.image(U, n)
        return 4 ** n * coeff + sum((x * x for x in im))
    for name, eps in A.SOURCES.items():
        cs = A.literal_source(eps, 250)
        C = A.fast_residue(1024, eps)
        for a in (20, 83, 154):
            P = fmpq_poly(cs[:a])
            s = sum(cs[:a]) + 1
            require(s & s - 1 == 0, 's & s - 1 == 0')
            E = s.bit_length() - 1
            require(all((c % s == 0 for c in cs[a:])), 'all((c % s == 0 for c in cs[a:]))')
            local = fmpq_poly([c // s for c in cs[a:]])
            Hprefix = int(3 ** a * P(w))
            Clocal_num = 3 ** a * C + Hprefix
            require(Clocal_num % 2 ** (a + E) == 0, 'Clocal_num % 2 ** (a + E) == 0')
            Clocal = Clocal_num // 2 ** (a + E)
            require(Clocal > 0, 'Clocal > 0')
            n, N = (22, 35)
            basis = H.contacts(local, n, N)
            L2 = 9 ** a + Hprefix ** 2 + 4 ** (a + E)
            vals = []
            for U in basis:
                Q, R = U
                lifted = (Q, Q * P + 2 ** E * fmpq_poly([0] * a + [1]) * R)
                H.contact(lifted, fmpq_poly(cs), n + a, N + a)
                A0, B0 = H.image(U, n)
                A1, B1 = H.image(lifted, n + a)
                require(A1 == 3 ** a * A0 and B1 == Hprefix * A0 + 2 ** (a + E) * B0, 'A1 == 3 ** a * A0 and B1 == Hprefix * A0 + 2 ** (a + E) * B0')
                require(norm2(lifted, n + a) <= L2 * norm2(U, n), 'norm2(lifted, n + a) <= L2 * norm2(U, n)')
                v0 = A0 * Clocal + B0
                v1 = A1 * C + B1
                require(v1 == 2 ** (a + E) * v0, 'v1 == 2 ** (a + E) * v0')
                if v0:
                    require(A.valuation(v1, 2) == a + E + A.valuation(v0, 2), 'A.valuation(v1, 2) == a + E + A.valuation(v0, 2)')
                vals.append(dict(image_content=math.gcd(A1, B1), nonzero=bool(v0)))
            print(json.dumps(dict(source=name, a=a, E=E, local_grade=n, local_order=N, rank=len(basis), integer_C_bits=C.bit_length(), full_contact=True, norm_transport=True, value_identity=True, weighted_prefix_price_log2=math.log2(L2) / 2 - (a + E), real_head=str(P(w)), image_contents=vals)), flush=True)

def integer_shape_controls():
    """Large rank/covolume allowance is not a largest-basis estimate."""
    common.kernel = fast_kernel
    cs, _ = H.orbit_data(27, 80)
    H.F = fmpq_poly(cs)
    H.C0 = 28
    for n, N in ((13, 16), (17, 24), (21, 32), (25, 40)):
        H.G = n
        H.wc = 1 << n
        raw = H.contacts(H.F, n, N)
        if not any((a * 28 + b for a, b in (H.image(U, n) for U in raw))):
            print(json.dumps(dict(n=n, N=N, all_values_zero=True)), flush=True)
            continue
        S = H.setup(n, N)
        for offset in (0, 40, 100):
            t = S['nu'] + offset
            bs, tau = H.klass(S, t)
            r = len(bs)
            gram = fmpq_mat([[H.dot(a, b) for b in bs] for a in bs])
            gi = gram.inv()
            h = fmpq_mat([[b[-2] * 28 + b[-1] for b in bs]])
            p2 = (h * gi * h.transpose())[0, 0]
            require(0 < p2 <= 785, '0 < p2 <= 785')
            alpha = fmpq_mat([[H.dot(tau, b) for b in bs]]) * gi
            phase = (h * alpha.transpose())[0, 0] / 2 ** t
            require(phase.denominator == 1 and int(phase) % 2 == 1, 'phase.denominator == 1 and int(phase) % 2 == 1')
            det = int(gram.det())
            max2 = max((int(gram[i, i]) for i in range(r)))
            ceiling = t + 1 - math.log2(det) / (2 * r)
            print(json.dumps(dict(C=28, n=n, N=N, t=t, rank=r, nu=S['nu'], basis_theta_bits=t + 1 - (max2.bit_length() + 1) // 2, covolume_ceiling_log2=ceiling, integer_theta_upper2=str(p2), required_shape_defect_log2=ceiling - (math.log2(int(p2.numerator)) - math.log2(int(p2.denominator))) / 2)), flush=True)

def verify_weighted_witnesses():
    """Direct ordinary parity realization, independent of q-series residues."""
    from util.checks import word_residue
    for path in sorted((Path(__file__).resolve().parent.parent / 'assets').glob('weighted_witness_*.json')):
        d = json.loads(path.read_text())
        eps = A.SOURCES[d['source']]
        word = ''.join(('O' * (4 * i + 8) + 'E' + 'OE' * (i - 1) + ('EO' if eps(i) else 'OE') for i in range(1, 36)))
        C = word_residue(word)
        require(C > 1, 'C > 1')
        x = C - 1
        for letter in word:
            require(x % 2 == int(letter == 'O'), "x % 2 == int(letter == 'O')")
            x = (3 * x + 1) // 2 if letter == 'O' else x // 2
            require(x > 0, 'x > 0')
        n, N = (d['n'], d['N'])
        cs, _ = H.orbit_data(C - 1, N)
        require(cs == A.literal_source(eps, N)[:N], 'cs == A.literal_source(eps, N)[:N]')
        U = H.pair(d['coefficients'], n)
        H.contact(U, fmpq_poly(cs), n, N)
        aa, bb = H.image(U, n)
        g = math.gcd(aa, bb)
        require(g == d['image_content'], "g == d['image_content']")
        require([aa // g, bb // g] == d['primitive_image'], "[aa // g, bb // g] == d['primitive_image']")
        pa, pb = d['primitive_image']
        val = pa * C + pb
        require(val and A.valuation(val, 2) == d['primitive_value_v2'] < len(word), "val and A.valuation(val, 2) == d['primitive_value_v2'] < len(word)")
        margin = A.valuation(val, 2) - (abs(pa) + abs(pb)).bit_length()
        require(margin == d['primitive_margin'] and margin < C.bit_length(), "margin == d['primitive_margin'] and margin < C.bit_length()")
        require(math.gcd(*d['coefficients']) == 1, "math.gcd(*d['coefficients']) == 1")
        print(json.dumps(dict(source=d['source'], n=n, N=N, word_length=len(word), original_C_bits=C.bit_length(), primitive_value_v2=A.valuation(val, 2), primitive_margin=margin, complete_contact=True, positive_single_prefix=True)), flush=True)

def weighted_schur_tests():
    """First test of complete one-row transport in the weighted metric."""
    common.kernel = fast_kernel

    def embed(rr, n):
        U = H.pair(rr, n)
        coeff = H.rows([U], H.G)[0]
        ws = [(1 << H.G + j) * 3 ** (H.G - j) for j in range(H.G + 1)]
        ws += ws[:-1]
        return [x * w for x, w in zip(coeff, ws)] + [3 ** H.G * x for x in H.image(U, H.G)]
    H.embed = embed
    for name, eps in A.SOURCES.items():
        cs = A.literal_source(eps, 250)
        H.F = fmpq_poly(cs)
        H.C0 = A.fast_residue(1200, eps)
        for n, N in ((47, 83), (61, 110), (61, 111)):
            H.G = n
            H.wc = 1 << n
            S = H.setup(n, N)
            Snew = H.setup(n, N + 1)
            t = max(S['nu'], Snew['nu'], min((j + A.valuation(c, 2) for j, c in enumerate(cs) if c and j > N)))
            bs, tau = H.klass(S, t)
            nb, nt = H.klass(Snew, t)
            ws = [(1 << n + j) * 3 ** (n - j) for j in range(n + 1)]

            def border(row):
                require(all((row[j] % ws[j] == 0 for j in range(n + 1))), 'all((row[j] % ws[j] == 0 for j in range(n + 1)))')
                return sum((row[j] // ws[j] * cs[N - j] for j in range(n + 1)))
            rv = [border(b) for b in bs]
            g = math.gcd(*rv)
            require(g and border(tau) % g == 0, 'g and border(tau) % g == 0')
            gram = fmpq_mat([[H.dot(a, b) for b in bs] for a in bs])
            row = fmpq_mat([rv])
            h2 = (row * gram.inv() * row.transpose())[0, 0]
            quotient_schur = fmpq(g * g) / h2
            dual = H.odd_dual(tau, bs)
            newdual = H.odd_dual(nt, nb)
            oldmu = fmpq(dual['minimum2'])
            newmu = fmpq(newdual['minimum2'])
            debit = 1 / (4 * quotient_schur)
            if dual['exact_minimum'] and newdual['exact_minimum']:
                require(max(fmpq(0), oldmu - debit) <= newmu <= oldmu, 'max(fmpq(0), oldmu - debit) <= newmu <= oldmu')
            print(json.dumps(dict(source=name, n=n, N=N, t=t, old_rank=len(bs), new_rank=len(nb), old_exact=dual['exact_minimum'], new_exact=newdual['exact_minimum'], row_gcd_bits=g.bit_length(), survives=True, uniform_debit_vacuous=oldmu <= debit, debit_over_old_mu2_log2=math.log2(int((debit / oldmu).numerator)) - math.log2(int((debit / oldmu).denominator)), old_theta_lower_bits=H.floor_log2(oldmu * 9 ** n * 2 ** (2 * (t + 1))) // 2 if dual['exact_minimum'] else None, new_theta_lower_bits=H.floor_log2(newmu * 9 ** n * 2 ** (2 * (t + 1))) // 2 if newdual['exact_minimum'] else None, old_mu2=str(oldmu), new_mu2=str(newmu), schur=str(quotient_schur))), flush=True)
if __name__ == '__main__':
    {'kernel': check_kernel, 'scale': basis_scale, 'dual': dual_witnesses, 'weighted': weighted_tests, 'prefix': prefix_tests, 'shape': integer_shape_controls, 'verify': verify_weighted_witnesses, 'schur': weighted_schur_tests}[sys.argv[1]]()

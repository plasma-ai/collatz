"""Exact full-prefix pricing comparisons; no asymptotic inference from tables."""
import json
import math
import random
from fractions import Fraction as F
from contact import c, extended, check
from tails import paired_word, alternating_word

def lg(x):
    x = abs(F(x))
    return math.log2(x.numerator) - math.log2(x.denominator) if x else None

def emit(x):
    print(json.dumps(x, default=str), flush=True)

def data(f, cl, n, a=3):
    if not c.hankel(f, n):
        return None
    ker, im, M, sat = c.lattice(f, n, a)
    red = c.gauss([[sat[0], sat[1]], [0, sat[2]]], M)
    q = [c.quadratic(v, v, M) for v in red]
    base = n * math.log2(a) + cl[n - 1]
    return dict(ker=ker, im=im, M=M, sat=sat, red=red, q=q, r1=lg(q[0]) / (2 * n) - base / n, r2=lg(q[1]) / (2 * n) - base / n)

def pin():
    for a, eta, seed in [(3, 1, 27), (3, 1, 6171), (3, -1, 17), (5, 1, 7)]:
        f, cl, st = c.orbit_source(seed, 61, a, eta)
        for n in (8, 13, 20, 30):
            d = data(f, cl, n, a)
            if d is None:
                emit(dict(test='pin', a=a, eta=eta, seed=seed, n=n, normal=False))
                continue
            M, ker, im = (d['M'], d['ker'], d['im'])
            weighted = c.qm([[int(ker[i, l]) * 2 ** l * a ** (n - l) for l in range(n + 1)] for i in range(2)])
            proj = weighted.transpose() * (weighted * weighted.transpose()).inv() * weighted
            ones = c.qm([[1] for _ in range(n + 1)])
            Ft = c.qm([[sum((F(f[k]) * F(2, a) ** k for k in range(n - i + 1)))] for i in range(n + 1)])
            Y = (a - 2) * seed + eta
            ys = ones * Y + Ft
            a2 = c.fq((ones.transpose() * proj * ones)[0, 0])
            ab = c.fq((ones.transpose() * proj * Ft)[0, 0])
            b2 = c.fq((Ft.transpose() * proj * Ft)[0, 0])
            ystar = -ab / a2
            d2 = b2 - ab * ab / a2
            p2 = c.fq((ys.transpose() * proj * ys)[0, 0])
            check(a2 > 0 and d2 > 0, 'a2 > 0 and d2 > 0')
            check(ystar == c.fq(M[0, 1] / M[1, 1]), 'ystar == c.fq(M[0, 1] / M[1, 1])')
            check(1 / a2 == c.fq(M.det() / M[1, 1]), '1 / a2 == c.fq(M.det() / M[1, 1])')
            check(d2 == 1 / c.fq(M[1, 1]), 'd2 == 1 / c.fq(M[1, 1])')
            check(p2 == a2 * (Y - ystar) ** 2 + d2, 'p2 == a2 * (Y - ystar) ** 2 + d2')
            check(p2 == c.quadratic([Y, 1], [Y, 1], M.inv()), 'p2 == c.quadratic([Y, 1], [Y, 1], M.inv())')
            selected = d['red'][0] if Y * d['red'][0][0] + d['red'][0][1] else d['red'][1]
            nu2 = c.quadratic(selected, selected, M)
            check(nu2 <= d['q'][1], "nu2 <= d['q'][1]")
            ynorm2 = c.fq((ys.transpose() * ys)[0, 0])
            al, be, ga = d['sat']
            g = math.gcd(al * Y + be, ga)
            E = 2 * n + cl[n - 1]
            check(g % (1 << E) == 0, 'g % (1 << E) == 0')
            check(g * g / p2 <= nu2, 'g * g / p2 <= nu2')
            check(p2 <= ynorm2, 'p2 <= ynorm2')
            emit(dict(test='pin', a=a, eta=eta, seed=seed, n=n, normal=True, r2=d['r2'], Ystar=ystar, price2=ynorm2, proj2=p2))
    M = c.qm([[10000, F(10000, 3)], [F(10000, 3), F(10000, 9) + 1]])
    R = c.qm([[1, 0], [1, 1]])
    M = R.transpose() * M * R
    red = c.gauss([[1, 0], [0, 1]], M)
    selected = red[0] if sum(red[0]) else red[1]
    check(c.quadratic(selected, selected, M) == 9, 'c.quadratic(selected, selected, M) == 9')
    check(c.fq(M.det()) == 10000, 'c.fq(M.det()) == 10000')
    emit(dict(test='shear', rho=100, area=100, h=1, threshold=2, nu=3, bank=1, Z=True, NU=False))

def critical_word(seed, count=180):
    rng = random.Random(seed)
    w = []
    J = 0
    for m in range(count):
        w.append(1)
        e = 0
        while rng.random() < (math.log2(3) - 1) / math.log2(3):
            e += 1
        cap = (4 * 3 ** (m + 1)).bit_length() - 1 - (m + 1) - J
        e = min(e, max(0, cap))
        w += [0] * e
        J += e
    return w

def covariance():
    alternating = alternating_word(40)[0]
    f0, cl0 = c.word_source(alternating, 100)
    f1, cl1 = c.word_source(alternating[1:], 100)
    m0 = data(f0, cl0, 20)['M']
    m1 = data(f1, cl1, 20)['M']
    y0 = c.fq(m0[0, 1] / m0[1, 1])
    y1 = c.fq(m1[0, 1] / m1[1, 1])
    check(y1 != F(3, 2) * y0, 'finite odd-shift covariance counterexample')
    for name, w in [('paired', paired_word(40)[0]), ('alternating', alternating_word(40)[0]), ('critical0', critical_word(0)), ('critical1', critical_word(1))]:
        for shift in (0, 1, 2, 8):
            f, cl = c.word_source(w[shift:], 100)
            for n in (20, 30, 40):
                d = data(f, cl, n)
                if d is None:
                    continue
                M = d['M']
                y = c.fq(M[0, 1] / M[1, 1])
                S = sum((F(f[k]) * F(2, 3) ** k for k in range(100)))
                y0 = y
                for bit in reversed(w[:shift]):
                    y0 = F(2, 3) * y0 if bit else 2 * y0 - 1
                emit(dict(test='covariance', name=name, shift=shift, n=n, ystar=y, ystar_float=float(y), pulled=float(y0), S99=float(S), y_plus_S=float(y + S)))
    w = [0] + paired_word(40)[0]
    f, cl = c.word_source(w, 100)
    fs, cs = c.word_source(w[1:], 100)
    for n in (10, 30):
        d = data(f, cl, n)
        ds = data(fs, cs, n)
        y = c.fq(d['M'][0, 1] / d['M'][1, 1])
        yy = c.fq(ds['M'][0, 1] / ds['M'][1, 1])
        check(yy == (y + 1) / 2, 'yy == (y + 1) / 2')
        emit(dict(test='even_covariance', n=n, exact=True))

def block_word(gaps, count=40):
    w = []
    J = 0
    m = 0
    for j in range(1, count + 1):
        depth = 4 + (j.bit_length() - 1)
        w += [1] * depth
        m += depth
        cap = (4 * 3 ** m).bit_length() - 1 - m - J
        e = min(gaps[j - 1] if j <= len(gaps) else 2, depth, max(1, cap))
        if cap < 1:
            raise AssertionError('empty admissible gap')
        w += [0] * e
        J += e
    return w

def objective(gaps, cuts):
    w = block_word(gaps)
    f, cl = c.word_source(w, 2 * max(cuts) + 2)
    rows = []
    for n in cuts:
        d = data(f, cl, n)
        if d:
            below = d['q'][1] ** 5 < 3 ** (10 * n) * 2 ** (10 * cl[n - 1] + 4 * n)
            rows.append((n, d['r1'], d['r2'], below))
    return (min((r[2] for r in rows), default=-1000), rows)

def ray_multiplier(w, sat):
    al, be, ga = sat
    u, v = w
    m1 = al // math.gcd(al, u)
    return m1 * ga // math.gcd(ga, m1 * v - m1 * u // al * be)

def weighted():
    bank = 162657483236542321863490658886224282742037
    Ns = [0, 44, 89, 135]
    Ss = [0, 29, 59, 90]
    Bs = [0, 531441, 118768198075142842665, 73688902321806947242163157824562147]
    A = 6287460002233878942647
    forms = []
    for s, b in zip(Ss, Bs):
        g = math.gcd(3 ** s, b)
        forms.append((3 ** s // g, b // g))
    U, V = forms[2:]
    raw = [A * U[1] ** 2 + V[1] ** 2, 2 * (A * U[0] * U[1] + V[0] * V[1]), A * U[0] ** 2 + V[0] ** 2]
    t = math.gcd(*raw)
    G = [x // t for x in raw]
    check(t == 16 * 3 ** 47, 't == 16 * 3 ** 47')
    check(c.v2(sum((x * bank ** i for i, x in enumerate(G)))) == 174, 'c.v2(sum((x * bank ** i for i, x in enumerate(G)))) == 174')
    poles = [F(b, 3 ** s) for b, s in zip(Bs, Ss)]
    rawres = [sum((F(x) * (-q) ** j for j, x in enumerate(G))) / math.prod((qq - q for i, qq in enumerate(poles) if i != k)) for k, q in enumerate(poles)]
    clear = math.lcm(*(x.denominator for x in rawres))
    ints = [int(clear * x) for x in rawres]
    common = math.gcd(*ints)
    residues = [x // common for x in ints]
    kappa = F(clear, common)
    image = sum((F(v) / (bank + q) for v, q in zip(residues, poles)))
    check(image == kappa * sum((x * bank ** j for j, x in enumerate(G))) / math.prod((bank + q for q in poles)), 'image == kappa * sum((x * bank ** j for j, x in enumerate(G))) / math.prod((bank + q for q in poles))')
    emit(dict(test='weighted_base', content=t, G=G, eta=(174 - lg(sum(G))) / 2, raw_residues=rawres, kappa=kappa, residues=residues, max_residue_bits=max((abs(x).bit_length() for x in residues)), image=image, log_image=lg(image)))
    d0 = 24
    Y = 2 ** d0 * bank
    f, cl, states = c.orbit_source(Y - 1, 145)
    for i in range(4):
        partial = sum((F(f[k]) * F(2, 3) ** k for k in range(Ss[i] + 1)))
        check(partial == 2 ** d0 * poles[i], 'partial == 2 ** d0 * poles[i]')
        mi = F(3 ** Ss[i] * bank + Bs[i], 2 ** Ns[i])
        check(mi.denominator == 1 and mi > 0 and (mi.numerator % 2 == 1), 'mi.denominator == 1 and mi > 0 and (mi.numerator % 2 == 1)')
    lw = [(a, 2 ** d0 * b) for a, b in (U, V)]
    H = [G[0] * 2 ** (2 * d0), G[1] * 2 ** d0, G[2]]
    check(math.gcd(*H) == 1, 'math.gcd(*H) == 1')
    check(c.v2(sum((x * Y ** j for j, x in enumerate(H)))) == 222, 'c.v2(sum((x * Y ** j for j, x in enumerate(H)))) == 222')
    normals = 0
    normal_cuts = []
    for n in range(46, 71):
        if not c.hankel(f, n):
            continue
        d = data(f, cl, n)
        metric = d['M']
        E = 2 * n + cl[n - 1]
        mult = [ray_multiplier(w, d['sat']) for w in lw]
        inner = [[c.quadratic(w, v, metric) for v in lw] for w in lw]
        tensor2 = (A * A * inner[0][0] ** 2 + 2 * A * inner[0][1] ** 2 + inner[1][1] ** 2) / (t * t)
        cost2 = [mult[i] ** 2 * inner[i][i] for i in range(2)]
        contracted = [2 * H[2] * Y + H[1], H[1] * Y + 2 * H[0]]
        cg = math.gcd(*contracted)
        contracted = [v // cg for v in contracted]
        cm = ray_multiplier(contracted, d['sat'])
        cnorm2 = cm * cm * c.quadratic(contracted, contracted, metric)
        cval = contracted[0] * Y + contracted[1]
        check(cval > 0 and c.v2(cval) == 223 - c.v2(cg), 'cval > 0 and c.v2(cval) == 223 - c.v2(cg)')
        check(cm * cval % (1 << E) == 0, 'cm * cval % (1 << E) == 0')
        check(all((mult[i] * (lw[i][0] * Y + lw[i][1]) % (1 << E) == 0 for i in range(2))), 'all((mult[i] * (lw[i][0] * Y + lw[i][1]) % (1 << E) == 0 for i in range(2)))')
        conservative = 2 * E - 2 * max((c.v2(m) for m in mult)) - c.v2(t)
        al, be, ga = d['sat']
        qa = F(H[2], al * al)
        qb = (H[1] - 2 * qa * al * be) / (al * ga)
        qc = (H[0] - qa * be * be - qb * be * ga) / (ga * ga)
        tensor_den = math.lcm(qa.denominator, qb.denominator, qc.denominator)
        check(c.odd(tensor_den) == 1, 'c.odd(tensor_den) == 1')
        symmetric_precision = 2 * E - c.v2(tensor_den)
        check(conservative <= symmetric_precision <= 222, 'conservative <= symmetric_precision <= 222')
        check(conservative <= 222, 'conservative <= 222')
        normals += 1
        normal_cuts.append(n)
        expected = {54: (122, 50), 55: (126, 54), 56: (130, 126), 57: (132, 134)}
        check((E, c.v2(tensor_den)) == expected[n], 'complete binary tensor price')
        check(cg == 2**110 and c.v2(cval) == 113, 'complete affine contraction price')
        check(cnorm2**5 > 3**(10*n)*2**(10*cl[n-1]+4*n), 'affine lift exceeds contact target')
        emit(dict(test='weighted_contact', n=n, E=E, J=cl[n - 1], ray_multipliers=mult, ray_v2=[c.v2(m) for m in mult], conservative=conservative, exact_primitive_v2=222, log_tensor_norm=lg(tensor2) / 2, tensor_lattice_den_v2=c.v2(tensor_den), symmetric_precision=symmetric_precision, log_primitive_H_norm=lg(sum(H)), log_ray_lift_norms=[lg(x) / 2 for x in cost2], contraction_content=cg, contraction=contracted, contraction_v2=c.v2(cval), contraction_ray_v2=c.v2(cm), log_contraction_poly_norm=lg(sum(contracted)), log_contraction_lift_norm=lg(cnorm2) / 2, contraction_rate=(lg(cnorm2) / 2 - n * math.log2(3) - cl[n - 1]) / n, r1=d['r1'], r2=d['r2']))
        if normals >= 4:
            break
    check(normal_cuts == [54, 55, 56, 57], 'all four original-source normal cuts')

def pivot():
    w = [1, 1, 0, 1, 1, 1, 0] + [1, 0] * 10
    f, cl = c.word_source(w, 7)
    n = 3
    T = c.qm([[f[n + i - j] for j in range(n)] for i in range(n)])
    I = c.qm([[int(i == j) for j in range(n)] for i in range(n)])
    check(not f[n] and c.hankel(f, n) != 0, 'not f[n] and c.hankel(f, n) != 0')
    check(T * T * T == I * 2 and T.inv() == T * T / 2, 'T * T * T == I * 2 and T.inv() == T * T / 2')
    for t in [0, 1, 2, 3, F(1, 2)]:
        t = c.fmpq(F(t).numerator, F(t).denominator)
        U = T + I * t
        check(U.det() == t ** 3 + 2, 'U.det() == t ** 3 + 2')
        check(U.inv() == (I * t * t - T * t + T * T) / (t ** 3 + 2), 'U.inv() == (I * t * t - T * t + T * T) / (t ** 3 + 2)')
    emit(dict(test='zero_pivot', source=f[:6], n=3, det=c.fq(T.det()), identity='(T+tI)^-1=(t^2 I-tT+T^2)/(t^3+2)'))

def cone_scan():
    bank = 162657483236542321863490658886224282742037
    Y = 2 ** 24 * bank
    Ss = [59, 90]
    Bs = [118768198075142842665, 73688902321806947242163157824562147]
    forms = []
    for s, b in zip(Ss, Bs):
        g = math.gcd(3 ** s, b)
        forms.append((3 ** s // g, 2 ** 24 * b // g))
    U, V = forms
    f, cl, st = c.orbit_source(Y - 1, 120)
    for n in (54, 55, 56, 57):
        d = data(f, cl, n)
        best = None
        best_quad = None
        inner = [[c.quadratic(w, v, d['M']) for v in forms] for w in forms]
        al, be, ga = d['sat']
        for L in range(48):
            mod = 3 ** L
            x = -V[1] ** 2 * pow(U[1] ** 2, -1, mod) % mod if L else 0
            for B in range(1, 33):
                A = x * B % mod or mod
                if math.gcd(A, B) != 1:
                    continue
                raw = [A * U[1] ** 2 + B * V[1] ** 2, 2 * (A * U[0] * U[1] + B * V[0] * V[1]), A * U[0] ** 2 + B * V[0] ** 2]
                t = math.gcd(*raw)
                H = [x // t for x in raw]
                qa = F(H[2], al * al)
                qb = (H[1] - 2 * qa * al * be) / (al * ga)
                qc = (H[0] - qa * be * be - qb * be * ga) / (ga * ga)
                td = math.lcm(qa.denominator, qb.denominator, qc.denominator)
                check(c.odd(td) == 1, 'c.odd(td) == 1')
                tq2 = F(td * td, t * t) * (A * A * inner[0][0] ** 2 + 2 * A * B * inner[0][1] ** 2 + B * B * inner[1][1] ** 2)
                if best_quad is None or tq2 < best_quad[0]:
                    best_quad = (tq2, dict(L=L, A=A, B=B, content=t, tensor_den_v2=c.v2(td), norm_rate=(lg(tq2) / 4 - n * math.log2(3) - cl[n - 1]) / n))
                r = [2 * H[2] * Y + H[1], H[1] * Y + 2 * H[0]]
                cg = math.gcd(*r)
                r = [x // cg for x in r]
                m = ray_multiplier(r, d['sat'])
                q = m * m * c.quadratic(r, r, d['M'])
                if best is None or q < best[0]:
                    best = (q, dict(L=L, A=A, B=B, content=t, contraction_content=cg, ray_v2=c.v2(m), primitive_value_v2=c.v2(r[0] * Y + r[1]), norm_rate=(lg(q) / 2 - n * math.log2(3) - cl[n - 1]) / n))
        check(best[1]['A'] == 4243544486961185663216 and best[1]['B'] == 19,
              'specified finite affine optimum')
        check(best_quad[1]['A'] == 4848485652211891425448 and best_quad[1]['B'] == 5,
              'specified finite tensor optimum')
        check(best[0]**5 > 3**(10*n)*2**(10*cl[n-1]+4*n),
              'bounded affine repair remains above target')
        check(best_quad[0]**5 > 3**(20*n)*2**(20*cl[n-1]+8*n),
              'bounded tensor repair remains above target')
        emit(dict(test='cone_scan', n=n, gauss_second_rate=d['r2'], best=best[1], best_quadratic=best_quad[1]))

def saturated_squares():
    cases = 0
    for a, eta, seed in [(3, 1, 27), (3, 1, 6171), (3, -1, 17), (5, 1, 7)]:
        Y = (a - 2) * seed + eta
        f, cl, st = c.orbit_source(seed, 50, a, eta)
        for n in (8, 13, 20):
            d = data(f, cl, n, a)
            if d is None:
                continue
            al, be, ga = d['sat']
            g, i, j = extended(al * Y + be, ga)
            root = [al * ga // g, -Y * al * ga // g]
            trans = [i * al, i * be + j * ga]
            for form in (root, trans):
                content = math.gcd(*form)
                check(c.odd(content) == 1, 'c.odd(content) == 1')
                form[:] = [x // content for x in form]
            check(sum([root[0] * Y, root[1]]) == 0, 'sum([root[0] * Y, root[1]]) == 0')
            delta = root[0] * trans[1] - trans[0] * root[1]
            check(c.odd(delta) == 1, 'c.odd(delta) == 1')
            vv = trans[0] * Y + trans[1]
            check(vv, 'vv')
            for A, B in [(1, 1), (2, 1), (1, 2), (7, 8), (11, 3), (27, 32)]:
                raw = [A * root[1] ** 2 + B * trans[1] ** 2, 2 * (A * root[0] * root[1] + B * trans[0] * trans[1]), A * root[0] ** 2 + B * trans[0] ** 2]
                t = math.gcd(*raw)
                check(c.odd(t) == 1 and 2 * delta % t == 0, 'c.odd(t) == 1 and 2 * delta % t == 0')
                G = [x // t for x in raw]
                val = sum((x * Y ** k for k, x in enumerate(G)))
                check(val > 0, 'val > 0')
                check((1 << c.v2(val)) * sum((abs(x) for x in trans)) ** 2 <= (1 << 2 * c.v2(vv) + 1) * sum((abs(x) for x in G)), '(1 << c.v2(val)) * sum((abs(x) for x in trans)) ** 2 <= (1 << 2 * c.v2(vv) + 1) * sum((abs(x) for x in G))')
                cases += 1
    check(cases == 54, '54 companion cases')
    emit(dict(test='saturated_squares', exact_cases=cases, passed=True))

def symmetric_powers():
    rng = random.Random(20261028)
    cases = 0
    roots = 0
    for a, eta, seed in [(3, 1, 27), (3, 1, 6171), (3, -1, 17), (5, 1, 7)]:
        Y = (a - 2) * seed + eta
        f, cl, st = c.orbit_source(seed, 81, a, eta)
        for n in (8, 13, 20, 30, 40):
            d = data(f, cl, n, a)
            if d is None:
                continue
            r, z = d['red']
            if Y * r[0] + r[1]:
                continue
            roots += 1
            g11 = c.quadratic(r, r, d['M'])
            g12 = c.quadratic(r, z, d['M'])
            g22 = c.quadratic(z, z, d['M'])
            h2 = g22 - g12 * g12 / g11
            check(F(3, 4) * g22 <= h2, 'F(3, 4) * g22 <= h2')
            determinant = r[0] * z[1] - z[0] * r[1]
            check(c.odd(determinant) == 1, 'c.odd(determinant) == 1')
            for e in range(1, 6):
                gram = []
                for i in range(e + 1):
                    row = []
                    for j in range(e + 1):
                        s = F(0)
                        for k in range(max(0, i + j - e), min(i, j) + 1):
                            s += F(math.comb(i, k) * math.comb(e - i, j - k), math.comb(e, j)) * g22 ** k * g12 ** (i + j - 2 * k) * g11 ** (e - i - j + k)
                        row.append(s)
                    gram.append(row)
                check(gram[e][e] == g22 ** e, 'gram[e][e] == g22 ** e')
                check(all((gram[i][j] == gram[j][i] for i in range(e + 1) for j in range(e + 1))), 'all((gram[i][j] == gram[j][i] for i in range(e + 1) for j in range(e + 1)))')
                for _ in range(8):
                    coeff = [rng.randrange(-3, 4) for _ in range(e)] + [rng.choice([-3, -2, -1, 1, 2, 3])]
                    norm2 = sum((coeff[i] * coeff[j] * gram[i][j] for i in range(e + 1) for j in range(e + 1)))
                    check(norm2 >= coeff[e] ** 2 * h2 ** e, 'norm2 >= coeff[e] ** 2 * h2 ** e')
                    cases += 1
    check(roots == 13 and cases == 520, 'thirteen cuts and 520 tensor cases')
    emit(dict(test='symmetric_powers', root_first_cuts=roots, exact_tensor_checks=cases, max_degree=5, passed=True))

def word_tests():
    # Retained formal-H1 witness; its discovery mutations are not replayed.
    score, rows = objective([1]+[2]*14, list(range(20,61)))
    check([r[0] for r in rows] == list(range(29,40)), 'complete finite normal window')
    check(all(r[3] for r in rows), 'exact second-minimum rate at every normal cut')
    emit(dict(test='formal_word', gaps=[1]+[2]*14, rows=rows))
    for seed in range(20):
        f, cl = c.word_source(critical_word(seed), 62)
        d = data(f, cl, 30)
        if d:
            check(d['q'][1]**5 < 3**300*2**(10*cl[29]+120),
                  'finite ensemble second minimum')
            emit(dict(test='finite_ensemble', seed=seed, n=30, r1=d['r1'], r2=d['r2']))

def run_pricing():
    pin()
    weighted()
    pivot()
    cone_scan()
    covariance()
    word_tests()

def run_powers():
    saturated_squares()
    symmetric_powers()

"""Even-flow image helpers and explicitly bounded discovery comparisons.

For each declared source/window: complete root class r+QZ, paid interval
[lo,hi], adjacent class points m_- < lo <= hi < m_+ (or class points inside).
For each odd-pair path, the even-flow image Lambda = f_base + L in the
coordinates f=(F(m_-),F(m_+)) and the odd vector o=(O(m_-),O(m_+)) are exact.
The discovery routines search bounded families of native divisors a,b with
   a | f, 2b | f+2o, |f(t)|<a, |f(t)+2o(t)|<2b at t in {t_l,t_H}.
Any hit is replayed on the actual polynomial forms with complete native
divisors computed from the class (independent of the lattice algebra).
The radius-capped find_point and bounded run routine are not negative
decision procedures. divisor_geometry.solve_box supplies the complete box
test; shift_saturation supplies the complete homogeneous decision.
"""

from evidence_support import OUT, ASSETS, require
import sys, json, math, itertools
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve()
while not (ROOT / 'pyproject.toml').is_file():
    ROOT = ROOT.parent
UTIL = ROOT / 'wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence/util'
sys.path.insert(0, str(UTIL))
import nonvanishing_paths  # noqa: sets support path
from interval_covers import (ASSET, source, shortcut, mass_bins, affine_rows,
                             context_residues, root_class, form)
from parity_basis import parity_basis, add, native_part


def natives(limit):
    out = []
    p = 1
    while p <= limit:
        q = p
        while q <= limit:
            out.append(q)
            q *= 3
        p *= 2
    return sorted(out)


def egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def hnf2(vecs):
    """Lower-triangular HNF basis of the Z-span of 2-vectors, with
    coefficient vectors over the generators.  Returns list of (vec, coeffs)."""
    n = len(vecs)
    rows = [(list(v), [1 if k == i else 0 for k in range(n)]) for i, v in enumerate(vecs)]
    # eliminate first coordinate
    rows = [r for r in rows if r[0][0] or r[0][1]]
    piv = None
    rest = []
    for v, c in rows:
        if piv is None:
            piv = (v, c)
            continue
        if v[0] == 0:
            rest.append((v, c))
            continue
        g, x, y = egcd(piv[0][0], v[0])
        a1, a2 = piv[0][0] // g, v[0] // g
        nv = [x * piv[0][k] + y * v[k] for k in (0, 1)]
        nc = [x * piv[1][k] + y * c[k] for k in range(n)]
        ov = [a1 * v[k] - a2 * piv[0][k] for k in (0, 1)]
        oc = [a1 * c[k] - a2 * piv[1][k] for k in range(n)]
        piv = (nv, nc)
        rest.append((ov, oc))
    basis = []
    if piv is not None and piv[0][0] != 0:
        basis.append(piv)
    elif piv is not None:
        rest.append(piv)
    # second coordinate gcd among rest (all have first coord 0)
    sec = None
    for v, c in rest:
        if v[1] == 0:
            continue
        if sec is None:
            sec = (v, c)
            continue
        g, x, y = egcd(sec[0][1], v[1])
        sec = ([0, g], [x * sec[1][k] + y * c[k] for k in range(n)])
    if sec is not None:
        if sec[0][1] < 0:
            sec = ([0, -sec[0][1]], [-z for z in sec[1]])
        basis.append(sec)
    return basis


def phi(f, t):
    return f[0] * (1 - t) + f[1] * t


def box_for(a, b, o, tl, th):
    lo_l = max(Fr(-a), -2 * phi(o, tl) - 2 * b)
    hi_l = min(Fr(a), -2 * phi(o, tl) + 2 * b)
    lo_h = max(Fr(-a), -2 * phi(o, th) - 2 * b)
    hi_h = min(Fr(a), -2 * phi(o, th) + 2 * b)
    if lo_l >= hi_l or lo_h >= hi_h:
        return None
    return (lo_l, hi_l, lo_h, hi_h)


def inside(f, box, tl, th):
    x, y = phi(f, tl), phi(f, th)
    return box[0] < x < box[1] and box[2] < y < box[3]


def solve_cong(a, m):
    """All y with a*y == r mod m: returns function r -> (y0, step) or None."""
    g = math.gcd(a, m)
    def sol(r):
        if r % g:
            return None
        mm = m // g
        if mm == 1:
            return (0, 1)
        y0 = (r // g) * pow((a // g) % mm, -1, mm) % mm
        return (y0, mm)
    return sol


def coset_basis(fbase, basis, c, m):
    """Affine lattice {f in fbase+L : f == c mod m} as (f0, w1, w2) or None.
    basis is HNF: [(alpha,beta)], [(0,gamma)] possibly missing."""
    if len(basis) == 2:
        (al, be), (_, ga) = basis[0], basis[1]
        r1 = (c[0] - fbase[0]) % m
        s1 = solve_cong(al, m)(r1)
        if s1 is None:
            return None
        y10, m1 = s1
        # beta*(y10+m1*s) + ga*y2 == c1 - fb1 mod m
        R = (c[1] - fbase[1] - be * y10) % m
        bp = be * m1 % m
        g1 = math.gcd(ga, m)
        # need bp*s == R mod g1
        ss = solve_cong(bp, g1)(R % g1) if g1 > 1 else (0, 1)
        if ss is None:
            return None
        s0, p1 = ss
        mg = m // g1
        gp = (ga // g1) % mg if mg > 1 else 0
        inv = pow(gp, -1, mg) if mg > 1 else 0
        def y2of(s):
            val = (R - bp * s)
            require((val % g1 == 0), 'exact obligation at line 149')
            return (val // g1) * inv % mg if mg > 1 else 0
        y20 = y2of(s0)
        dlt = (y2of(s0 + p1) - y20) % mg if mg > 1 else 0
        y1 = y10 + m1 * s0
        f0 = (fbase[0] + al * y1, fbase[1] + be * y1 + ga * y20)
        w1 = (al * m1 * p1, be * m1 * p1 + ga * dlt)
        w2 = (0, ga * mg)
        return f0, w1, w2
    return None


def gauss_reduce(u, v, Qf):
    def dot(x, y):
        return Qf(x, y)
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        mu = dot(u, v) / dot(u, u)
        k = round(mu)
        if k == 0:
            return u, v
        v = (v[0] - k * u[0], v[1] - k * u[1])


def find_point(f0, w1, w2, box, tl, th, limit=6):
    """Exact search for integers (j,i) with f0+j*w1+i*w2 in the box."""
    cl = (box[0] + box[1]) / 2
    ch = (box[2] + box[3]) / 2
    rl = (box[1] - box[0]) / 2
    rh = (box[3] - box[2]) / 2
    def coords(f):
        return ((phi(f, tl)) / rl, (phi(f, th)) / rh)
    def Qf(x, y):
        cx, cy = coords(x), coords(y)
        return cx[0] * cy[0] + cx[1] * cy[1]
    u, v = gauss_reduce(w1, w2, Qf)
    # express target: f0 + y1 u + y2 v ~ center
    cu, cv = coords(u), coords(v)
    c0 = coords(f0)
    tx, ty = cl / rl - c0[0], ch / rh - c0[1]
    det = cu[0] * cv[1] - cu[1] * cv[0]
    if det == 0:
        return None
    al = (tx * cv[1] - ty * cv[0]) / det
    be = (cu[0] * ty - cu[1] * tx) / det
    # enumeration radius from reduced basis (square circumradius sqrt2)
    nu = Qf(u, u)
    gs = Qf(v, v) - Qf(u, v) ** 2 / nu
    R2 = 2
    rad2 = math.isqrt(int(R2 / gs) + 1) + 1 if gs > 0 else 0
    if rad2 > limit:
        rad2 = limit
    b0 = math.floor(be)
    for y2 in sorted(range(b0 - rad2, b0 + rad2 + 2), key=lambda z: abs(z - be)):
        # center along u
        rem = (tx - y2 * cv[0], ty - y2 * cv[1])
        a0 = (rem[0] * cu[0] + rem[1] * cu[1]) / nu
        rad1 = math.isqrt(int(R2 / nu) + 1) + 1
        rad1 = min(rad1, limit)
        a00 = math.floor(a0)
        for y1 in sorted(range(a00 - rad1, a00 + rad1 + 2), key=lambda z: abs(z - a0)):
            f = (f0[0] + y1 * u[0] + y2 * v[0], f0[1] + y1 * u[1] + y2 * v[1])
            if inside(f, box, tl, th):
                return f
    return None


def find_rank1(fbase, e, a, b, o, tl, th):
    """f = fbase + k e exact."""
    box = box_for(a, b, o, tl, th)
    if box is None:
        return None
    # congruences on k
    m = math.lcm(a, 2 * b)
    c = crt_target(a, b, o)
    if c is None:
        return None
    k0, step = 0, 1
    for s in (0, 1):
        sol = solve_cong(e[s] % m, m)((c[s] - fbase[s]) % m)
        if sol is None:
            return None
        y0, mm = sol
        # combine k == k0 mod step with k == y0 mod mm
        g = math.gcd(step, mm)
        if (y0 - k0) % g:
            return None
        l = step // g * mm
        t = ((y0 - k0) // g) * pow(step // g, -1, mm // g) % (mm // g) if mm // g > 1 else 0
        k0 = (k0 + step * t) % l
        step = l
    # interval in k from both linear forms
    lo, hi = -10 ** 400, 10 ** 400
    lo_r, hi_r = Fr(-10 ** 400), Fr(10 ** 400)
    for t, bl, bh in ((tl, box[0], box[1]), (th, box[2], box[3])):
        p0, pe = phi(fbase, t), phi(e, t)
        if pe == 0:
            if not (bl < p0 < bh):
                return None
            continue
        x1, x2 = (bl - p0) / pe, (bh - p0) / pe
        lo_r, hi_r = max(lo_r, min(x1, x2)), min(hi_r, max(x1, x2))
    if lo_r >= hi_r:
        return None
    kk = k0 + step * math.ceil((lo_r - k0) / step)
    while kk <= hi_r:
        f = (fbase[0] + kk * e[0], fbase[1] + kk * e[1])
        if inside(f, box, tl, th):
            return kk, f
        kk += step
    return None


def crt_target(a, b, o):
    """f == 0 mod a and f == -2o mod 2b, per coordinate; return c mod lcm."""
    m2 = 2 * b
    g = math.gcd(a, m2)
    out = []
    for s in (0, 1):
        r2 = (-2 * o[s]) % m2
        if r2 % g:
            return None
        l = a // g * m2
        # x == 0 mod a, x == r2 mod m2
        t = (r2 // g) * pow((a // g) % (m2 // g), -1, m2 // g) % (m2 // g) if m2 // g > 1 else 0
        out.append(a * t % l)
    return tuple(out)


def replay(c, rows, r, Q, lo, hi, z, mu=3):
    """Independent check on the actual polynomial forms."""
    p = form(c, rows)
    sh = form({k + 1: v for k, v in c.items()}, rows)
    res = []
    for pol in (p, sh):
        a, b = pol
        lift, slope = a * r + b, a * Q
        require((lift.denominator == 1 and slope.denominator == 1), 'exact obligation at line 287')
        g = native_part(math.gcd(int(lift), int(slope)))
        bound = max(abs(a * lo + b), abs(a * hi + b))
        res.append((g, bound, a * z + b))
    strict = all(g and bound < g for g, bound, _ in res)
    nonzero = any(v != 0 for _, _, v in res)
    return strict, nonzero, res


def run(name, w, left, right, h, t, amax_bits=12, pair_limit=None):
    D, odd = source(w)
    cut = min(range(len(w)), key=odd.__getitem__)
    wr = w[cut:] + w[:cut]
    D, odd = source(wr)
    bits = shortcut(wr)
    lo, hi = mass_bins(wr, 16)
    z = Fr(odd[0], D)
    indices = list(range(left, right + 1))
    rows = affine_rows(bits, list(range(left, right + 2)))
    residues = {i: context_residues(bits, i, h, t) for i in indices}
    ends = {i: tuple(a * x + b for x in (lo, hi)) for i, (a, b) in rows.items()}
    scale = math.lcm(*(x.denominator for es in ends.values() for x in es))
    weights = {i: sum(int(scale * x) for x in ends[i]) for i in indices}
    cycles, evens = parity_basis(indices, bits, residues, weights)
    L = min([0] + [residues[i][2][0] for i in indices])
    R = max([0] + [residues[i][2][1] for i in indices])
    r, Q = root_class(bits, L, R)
    # class points relative to the paid interval
    zlo = math.floor((lo - r) / Q)
    mminus = r + Q * zlo
    inside_pts = []
    m = mminus + Q
    while m <= hi:
        inside_pts.append(m)
        m += Q
    if mminus == lo:
        inside_pts.insert(0, mminus)
    mplus = m
    tl, th = (lo - mminus) / Q, (hi - mminus) / Q
    val = {i: (int(a * mminus + b), int(a * mplus + b)) for i, (a, b) in rows.items()
           if (a * mminus + b).denominator == 1 and (a * mplus + b).denominator == 1}
    require((all(i in val for i in rows)), 'exact obligation at line 328')
    def P(c):
        return tuple(sum(k * val[i][s] for i, k in c.items()) for s in (0, 1))
    evP = [P(e) for e in evens]
    basis = hnf2(evP) if evP else []
    out = {'name': name, 'window': [left, right], 'h': h, 't': t,
           'complete_window': [L, R], 'Q_bits': Q.bit_length(),
           'class_points_in_interval': len(inside_pts),
           'interval': [str(lo), str(hi)], 'interval_width_bits': float(math_log2(hi - lo)),
           'tl_th': [float(tl), float(th)], 'eps_log2': float(math_log2(th - tl)),
           'even_cycles': len(evens), 'image_rank': len(basis),
           'image_index': (abs(basis[0][0][0] * basis[1][0][1]) if len(basis) == 2 else None),
           'odd_pair_paths': len(cycles), 'pairs': []}
    if inside_pts:
        out['note'] = 'class meets paid interval; joint strict impossible except coincidence'
        return out
    pairs = cycles if pair_limit is None else cycles[:pair_limit]
    nat = natives(1 << 400)
    hits = 0
    for (i, j, base) in pairs:
        fb = P(base)
        o = (val[i][0] - val[j][0], val[i][1] - val[j][1])
        Omax = max(abs(phi(o, tl)), abs(phi(o, th)))
        go = native_part(math.gcd(o[0], o[1]))
        rec = {'odd_pair': [i, j], 'o': [str(o[0]), str(o[1])], 'Omax_log2': float(math_log2(Omax)),
               'o_native_gcd': go, 'hit': None, 'tried': 0}
        # candidate divisors: a/2+b > Omax, within 2^amax_bits * Omax
        cand_a = [a for a in nat if a <= (Omax + 1) * (1 << amax_bits) * 4]
        cand_b = [b for b in nat if b <= (Omax + 1) * (1 << amax_bits) * 2]
        combos = [(a, b) for a in cand_a for b in cand_b if Fr(a, 2) + b > Omax]
        combos.sort(key=lambda ab: max(ab[0], 2 * ab[1]))
        combos = combos[:int(__import__('os').environ.get('COMBOS','400'))]
        if len(basis) <= 1:
            # Exact complete decision.  Every joint-strict k has a=native gcd(f);
            # a | f implies a | f_b ^ e.  For each such a list the k with a | f and
            # |f(t)|<a, then test the shift with its own native gcd.
            e = tuple(basis[0][0]) if basis else (0, 0)
            X = fb[0] * e[1] - fb[1] * e[0] if basis else math.gcd(fb[0], fb[1])
            nx = native_part(X)
            v2 = (nx & -nx).bit_length() - 1 if nx else 0
            v3 = 0
            while nx and nx % 3 ** (v3 + 1) == 0:
                v3 += 1
            cands = set()
            for al in range(v2 + 1):
                for be in range(v3 + 1):
                    a = (1 << al) * 3 ** be
                    if not basis:
                        if fb[0] % a == 0 and fb[1] % a == 0:
                            cands.add(0)
                        continue
                    k0, step = 0, 1
                    okc = True
                    for sidx in (0, 1):
                        sol = solve_cong(e[sidx] % a, a)((-fb[sidx]) % a)
                        if sol is None:
                            okc = False
                            break
                        y0, mm = sol
                        g = math.gcd(step, mm)
                        if (y0 - k0) % g:
                            okc = False
                            break
                        l = step // g * mm
                        tt = ((y0 - k0) // g) * pow(step // g, -1, mm // g) % (mm // g) if mm // g > 1 else 0
                        k0 = (k0 + step * tt) % l
                        step = l
                    if not okc:
                        continue
                    lo_r, hi_r = None, None
                    for tq in (tl, th):
                        p0, pe = phi(fb, tq), phi(e, tq)
                        if pe == 0:
                            continue
                        x1, x2 = (-a - p0) / pe, (a - p0) / pe
                        lo_r = min(x1, x2) if lo_r is None else max(lo_r, min(x1, x2))
                        hi_r = max(x1, x2) if hi_r is None else min(hi_r, max(x1, x2))
                    if lo_r is None or lo_r >= hi_r:
                        continue
                    kk = k0 + step * math.ceil((lo_r - k0) / step)
                    n = 0
                    while kk <= hi_r and n < 100000:
                        cands.add(kk)
                        kk += step
                        n += 1
            rec['exact_rank_le1'] = {'native_cross': [v2, v3], 'candidate_k': len(cands)}
            for kk in sorted(cands, key=abs):
                f = (fb[0] + kk * e[0], fb[1] + kk * e[1])
                a = native_part(math.gcd(f[0], f[1]))
                g2 = (f[0] + 2 * o[0], f[1] + 2 * o[1])
                require((g2[0] % 2 == 0 and g2[1] % 2 == 0), 'exact obligation at line 418')
                b = native_part(math.gcd(g2[0] // 2, g2[1] // 2))
                if not a or not b:
                    continue
                okF = all(abs(phi(f, tq)) < a for tq in (tl, th))
                okG = all(abs(phi(g2, tq)) < 2 * b for tq in (tl, th))
                rec.setdefault('F_strict_k', 0)
                rec['F_strict_k'] += okF
                if okF and okG:
                    rec['hit'] = {'k': kk, 'a': a, 'b': b}
                    hits += 1
                    break
            out['pairs'].append(rec)
            continue
        for a, b in combos:
            rec['tried'] += 1
            box = box_for(a, b, o, tl, th)
            if box is None:
                continue
            if len(basis) == 0:
                f = fb
                ok = (f[0] % a == 0 and f[1] % a == 0 and (f[0] + 2 * o[0]) % (2 * b) == 0
                      and (f[1] + 2 * o[1]) % (2 * b) == 0 and inside(f, box, tl, th))
                if ok:
                    rec['hit'] = {'a': a, 'b': b, 'k': []}
                    break
                continue
            if len(basis) == 1:
                e = tuple(basis[0][0])
                sol = find_rank1(fb, e, a, b, o, tl, th)
                if sol is None:
                    continue
                kk, f = sol
                coeffs = [kk * x for x in basis[0][1]]
            else:
                c = crt_target(a, b, o)
                if c is None:
                    continue
                cb = coset_basis(fb, [tuple(basis[0][0]), tuple(basis[1][0])], c, math.lcm(a, 2 * b))
                if cb is None:
                    continue
                f0, w1, w2 = cb
                f = find_point(f0, w1, w2, box, tl, th)
                if f is None:
                    continue
                # recover coefficients over HNF basis: f - fb = y1*b1 + y2*b2
                (al, be), (_, ga) = basis[0][0], basis[1][0]
                d0, d1 = f[0] - fb[0], f[1] - fb[1]
                require((d0 % al == 0), 'exact obligation at line 466')
                y1 = d0 // al
                require(((d1 - be * y1) % ga == 0), 'exact obligation at line 468')
                y2 = (d1 - be * y1) // ga
                coeffs = [y1 * p + y2 * q for p, q in zip(basis[0][1], basis[1][1])]
            cc = dict(base)
            for kidx, kv in enumerate(coeffs):
                if kv:
                    cc = add(cc, evens[kidx], kv)
            strict, nonzero, res = replay(cc, rows, r, Q, lo, hi, z)
            rec['hit'] = {'a': a, 'b': b, 'replay_strict': strict, 'replay_nonzero_at_source': nonzero,
                          'coeff_l1': sum(map(abs, coeffs)), 'coeff_max_log2': float(math_log2(max(map(abs, coeffs)) or 1)),
                          'divisors': [res[0][0], res[1][0]],
                          'bounds_over_div': [float(res[0][1] / res[0][0]), float(res[1][1] / res[1][0])]}
            hits += 1
            break
        out['pairs'].append(rec)
    out['pairs_with_joint_strict'] = hits
    return out


def math_log2(x):
    x = Fr(x)
    if x <= 0:
        return float('-inf')
    return math.log2(x.numerator) - math.log2(x.denominator)


def main():
    data = json.loads(ASSET.read_text())
    words = {name: w for name, w, mu, c in data['sources']}
    words.update({'long trial ' + str(r['trial']): r['word'] for r in data['long']})
    specs = [('original 306', 0, 24, 8, 6), ('modified 306', -208, 59, 6, 8),
             ('third 306', -168, 96, 10, 6), ('long trial 1', -610, 20, 4, 8),
             ('long trial 3', -46, 22, 8, 6)]
    sel = sys.argv[1:] or [s[0] for s in specs]
    res = []
    for s in specs:
        if s[0] not in sel:
            continue
        o = run(s[0], words[s[0]], *s[1:], pair_limit=int(__import__("os").environ.get("PAIRS","0")) or None)
        print(json.dumps({k: v for k, v in o.items() if k != 'pairs'}), flush=True)
        print(' pairs hit', sum(1 for p in o['pairs'] if p['hit']), 'of', len(o['pairs']), flush=True)
        res.append(o)
    (OUT / 'even_image.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()

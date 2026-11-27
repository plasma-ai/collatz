from .checks import need, emit

"""Exact author tests of the proposed repairs; finite scopes only."""
from fractions import Fraction as F
from math import gcd, lcm, log2, comb
from flint import fmpz_mat, fmpq_mat, fmpq, ctx
from .calibration import kernel, realize, least_survivor_words, word_of, P, Q, R
ctx.threads = 1

def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def native_pair(ys, w):
    need(ys[0] % 115 == 106, 'ys[0] % 115 == 106')
    x, rem = divmod(36 * ys[0] - 251, 115)
    need(rem == 0 and x > 0 and x % 2, 'rem == 0 and x > 0 and x % 2')
    original = x
    for j, bit in enumerate(w):
        for k in (2, 3) if bit else (3, 2):
            need(v2(x + 1) == k, 'v2(x + 1) == k')
            a = 3 ** k * (x + 1 >> k) - 1
            need(v2(a) == 1, 'v2(a) == 1')
            x = a // 2
        need(115 * x + 251 == 36 * ys[j + 1], '115 * x + 251 == 36 * ys[j + 1]')
    return original

def ikernel(a):
    """Full integral kernel, with exact unimodular HNF transform."""
    mat = fmpz_mat(a).transpose()
    h, u = mat.hnf(transform=True)
    need(h == u * mat, 'h == u * mat')
    need(abs(int(u.det())) == 1, 'abs(int(u.det())) == 1')
    bs = [[int(u[i, j]) for j in range(u.ncols())] for i in range(h.nrows()) if all((h[i, j] == 0 for j in range(h.ncols())))]
    if not bs:
        return []
    out = [[int(x) for x in row] for row in fmpz_mat(bs).lll().tolist()]
    need(fmpz_mat(out).hnf() == fmpz_mat(bs).hnf(), 'fmpz_mat(out).hnf() == fmpz_mat(bs).hnf()')
    need(all((all((sum((x * y for x, y in zip(c, row))) == 0 for row in a)) for c in out)), 'all((all((sum((x * y for x, y in zip(c, row))) == 0 for row in a)) for c in out))')
    return out

def slab_values(c, t):
    phi = sum((F(ci) * F(P, Q) ** i for i, ci in enumerate(c)))
    pm = max(sum((max(x, 0) for x in c)), sum((max(-x, 0) for x in c)))
    err = F(Q, P) ** t * pm
    return (phi, pm, err)

def checks():
    w = [0, 0]
    ys = realize(w, 106)
    original = native_pair(ys, w)
    rows = [[2, -1], [3, -2]]
    need(abs(int(fmpz_mat(rows).det())) == 1, 'abs(int(fmpz_mat(rows).det())) == 1')
    for c in rows:
        phi, pm, err = slab_values(c, 1)
        E = sum((x * y for x, y in zip(c, ys)))
        need(0 < abs(phi) <= err and E != 0 and (E % Q == 0), '0 < abs(phi) <= err and E != 0 and (E % Q == 0)')
        emit(test='near_nonzero', word=w, c=c, y0=str(ys[0]), original=str(original), phi=str(phi), error=str(err), E=str(E))
    c = [rows[1][i] - 2 * rows[0][i] for i in range(2)]
    phi, pm, err = slab_values(c, 1)
    need(abs(phi) > err, 'abs(phi) > err')
    emit(test='near_set_not_subspace', c=c, phi=str(phi), error=str(err))
    cheap = [[P, -Q], [-112, 59]]
    need(abs(int(fmpz_mat(cheap).det())) == 1, 'abs(int(fmpz_mat(cheap).det())) == 1')
    for c in cheap:
        phi, pm, err = slab_values(c, 1)
        need(abs(phi) < F(1, 2) and abs(phi) <= err, 'abs(phi) < F(1, 2) and abs(phi) <= err')
    emit(test='cheap_near_rank_claim_false', word=[0, 0], t=1, n=1, G=8, cutoff='1/2', basis=cheap, phis=[str(slab_values(c, 1)[0]) for c in cheap])
    w = [0, 1, 0]
    t = 1
    n = 2
    c = [1, 0, 0]
    phi, pm, err = slab_values(c, t)
    need(abs(phi) > err and Q ** t - err > 1, 'abs(phi) > err and Q ** t - err > 1')
    dist = abs(F(4) - F(P, Q) ** 2)
    need(dist < F(Q, P) and gcd(1, 4) == 1, 'dist < F(Q, P) and gcd(1, 4) == 1')
    emit(test='pseudo_source_and_escape_coexist', word=w, x=[1, 0, 4], alpha=1, distance=str(dist), lam=str(F(Q, P)), dominant_c=c, certificate=lg((Q ** t - err) / abs(phi)))
    for t in (2, 8, 64):
        x = [Q, P]
        alpha = Q
        need(x[0] == alpha and F(x[1]) == alpha * F(P, Q), 'x[0] == alpha and F(x[1]) == alpha * F(P, Q)')
        phi, pm, err = slab_values([1, 0], t)
        need(abs(phi) > err, 'abs(phi) > err')
        emit(test='unscaled_dual_failure', word_kind='all_zero', t=t, n=1, x=x, alpha=alpha, distance=0, dominant_c=[1, 0], certificate=lg((F(Q ** t) - err) / abs(phi)))
    c = [comb(5, i) * 2 ** (5 - i) * (-1) ** i for i in range(6)]
    phi, pm, err = slab_values(c, 5)
    need(max((abs(x) for x in c)) < Q and 0 < abs(phi) < err, 'max((abs(x) for x in c)) < Q and 0 < abs(phi) < err')
    ys = realize([0] * 10, 106)
    original = native_pair(ys, [0] * 10)
    E = sum((ci * yi for ci, yi in zip(c, ys)))
    need(E != 0 and E % Q ** 5 == 0, 'E != 0 and E % Q ** 5 == 0')
    emit(test='small_coefficients_do_not_force_dominance', c=c, t=5, n=5, phi=str(phi), error=str(err), log2_dominance=lg(abs(phi) / err), original=str(original))
    for J in (8, 12, 14):
        mod = Q ** J
        y = min((r + mod * ((106 - r) * pow(mod, -1, 115) % 115) for r in least_survivor_words(J)))
        w = word_of(y, J)
        ys = [y]
        for e in w:
            ys.append((P * ys[-1] + R * e) // Q)
        original = native_pair(ys, w)
        t = J // 3
        n = J - t
        bs = kernel(w, t, n)
        ev = [sum((ci * yi for ci, yi in zip(c, ys))) for c in bs]
        j = next((i for i, e in enumerate(ev) if e))
        zeros = []
        for i in range(len(bs)):
            if i == j:
                continue
            g = gcd(ev[i], ev[j])
            c = [(ev[j] * a - ev[i] * b) // g for a, b in zip(bs[i], bs[j])]
            phi, pm, err = slab_values(c, t)
            need(all((sum((c[i] * w[h + i] for i in range(n + 1))) == 0 for h in range(t))), 'all((sum((c[i] * w[h + i] for i in range(n + 1))) == 0 for h in range(t)))')
            need(sum((ci * yi for ci, yi in zip(c, ys))) == 0, 'sum((ci * yi for ci, yi in zip(c, ys))) == 0')
            need(abs(phi) * ys[0] <= err, 'abs(phi) * ys[0] <= err')
            C = F(ys[J]) * F(Q, P) ** J
            uu = [C * F(P, Q) ** i - ys[i] for i in range(n + 1)]
            need(C * phi == sum((ci * ui for ci, ui in zip(c, uu))), 'C * phi == sum((ci * ui for ci, ui in zip(c, uu)))')
            zeros.append((c, phi, pm))
        emit(test='source_zero_rows', J=J, word=w, y0=str(y), original=str(original), count=len(zeros), min_height_bits=min((log2(max((abs(x) for x in c))) for c, _, _ in zeros)), rows=[dict(c=c, phi=str(ph)) for c, ph, _ in zeros[:2]])
        full = ikernel([[w[h + i] for i in range(n + 1)] for h in range(t)])
        B = fmpq_mat(full)
        G = B * B.transpose()
        projector = B.transpose() * G.inv() * B
        ycol = fmpq_mat([[yi] for yi in ys[:n + 1]])
        phcol = fmpq_mat([[str(F(P, Q) ** i)] for i in range(n + 1)])
        ww = projector * ycol / Q ** t
        ff = projector * phcol
        rr = ww - ff * fmpq(str(C / F(Q ** t)))
        err2 = sum((F(str(rr[i, 0])) ** 2 for i in range(n + 1)))
        need(err2 <= F(n + 1, P ** (2 * t)), 'err2 <= F(n + 1, P ** (2 * t))')
        need(all((sum((ci * yi for ci, yi in zip(c, ys))) % Q ** t == 0 for c in full)), 'all((sum((ci * yi for ci, yi in zip(c, ys))) % Q ** t == 0 for c in full))')
        emit(test='scaled_dual', J=J, t=t, n=n, alpha=str(C / Q ** t), error_squared=str(err2), bound_squared=str(F(n + 1, P ** (2 * t))))

def v2(x):
    need(x > 0, 'x > 0')
    return (x & -x).bit_length() - 1

def path(x, limit=64, stop_drop=True):
    z = [x + 1]
    ks = []
    es = []
    seen = set()
    for _ in range(limit):
        if x in seen:
            break
        seen.add(x)
        k = v2(x + 1)
        u = x + 1 >> k
        a = 3 ** k * u - 1
        e = v2(a)
        x1 = a >> e
        if stop_drop and x1 + 1 < z[0]:
            break
        ks.append(k)
        es.append(e)
        z.append(x1 + 1)
        x = x1
    return (z, ks, es)

def twisted(z, ks, es, t, n, reduce_l1=False):
    J = n + t
    pp = [3 ** k for k in ks]
    qq = [2 ** (k + e) for k, e in zip(ks, es)]
    bb = [2 ** k * (2 ** e - 1) for k, e in zip(ks, es)]
    pi = [F(1)]
    D = [F(0)]
    for p, q, b in zip(pp, qq, bb):
        pi.append(pi[-1] * F(p, q))
        D.append(D[-1] + F(b, q) / pi[-1])
    C = F(z[0]) + D[J]
    u = [pi[i] * (D[J] - D[i]) for i in range(J + 1)]
    need(all((F(z[i]) == C * pi[i] - u[i] for i in range(J + 1))), 'all((F(z[i]) == C * pi[i] - u[i] for i in range(J + 1)))')
    ff = [[F(bb[i + h], pp[i + h]) * prod((F(qq[j], pp[j]) for j in range(i, i + h))) for i in range(n + 1)] for h in range(t)]
    need(all((ff[h][i] == pi[i] * (D[i + h + 1] - D[i + h]) for h in range(t) for i in range(n + 1))), 'all((ff[h][i] == pi[i] * (D[i + h + 1] - D[i + h]) for h in range(t) for i in range(n + 1)))')
    aa = []
    for row in ff:
        den = lcm(*(x.denominator for x in row))
        aa.append([int(x * den) for x in row])
    bs = ikernel(aa)
    out = []
    ternary_toll = 0
    if es[0] == 1 and n >= 1:
        ternary_toll = max(0, ks[0] - max(ks[1:n + 1]))
        need(all((c[0] % 3 ** ternary_toll == 0 for c in bs)), 'all((c[0] % 3 ** ternary_toll == 0 for c in bs))')
    S = [sum(ks[i:i + t]) + sum(es[i:i + t]) for i in range(n + 1)]
    common_clear = lcm(*(x.denominator for x in pi[:n + 1]), *((pi[i] * D[i]).denominator for i in range(n + 1)))
    image_rows = []
    for c in bs:
        E = sum((ci * zi for ci, zi in zip(c, z)))
        phi = sum((ci * pii for ci, pii in zip(c, pi)))
        delta = sum((ci * ui for ci, ui in zip(c, u)))
        s = min((S[i] + v2(abs(ci)) + v2(z[i + t]) for i, ci in enumerate(c) if ci))
        need(E % 2 ** s == 0, 'E % 2 ** s == 0')
        need(F(E) == C * phi - delta, 'F(E) == C * phi - delta')
        tail = sum((abs(c[i]) * pi[i] / pi[i + t] * u[i + t] for i in range(n + 1)))
        need(abs(delta) <= tail, 'abs(delta) <= tail')
        for h in range(t + 1):
            val = sum((F(c[i]) * prod((F(qq[j], pp[j]) for j in range(i, i + h))) * z[i + h] for i in range(n + 1)))
            need(val == E, 'val == E')
        clear = lcm(*(x.denominator for x in pi[:n + 1]), *((pi[i] * D[i]).denominator for i in range(n + 1)))
        a = int(clear * phi)
        b = int(clear * sum((c[i] * pi[i] * D[i] for i in range(n + 1))))
        need(a * z[0] + b == clear * E, 'a * z[0] + b == clear * E')
        image_rows.append([int(common_clear * phi), int(common_clear * sum((c[i] * pi[i] * D[i] for i in range(n + 1))))])
        content = gcd(abs(a), abs(b))
        full_gain = None
        if E and content:
            primitive = (a * z[0] + b) // content
            full_gain = v2(abs(primitive)) - log2((abs(a) + abs(b)) // content)
            need(2**v2(abs(primitive)) <= abs(primitive) <= z[0]*((abs(a)+abs(b))//content),
                 'exact primitive source ceiling')
        if phi and tail < z[0] * abs(phi):
            need(E != 0, 'E != 0')
            if 2 ** s > tail:
                cert = (F(2 ** s) - tail) / abs(phi)
                need(C >= cert, 'C >= cert')
                out.append(dict(cert=lg(cert), full_gain=full_gain, s=s, height_bits=log2(max((abs(x) for x in c))), c=c))
    best = max(out, key=lambda a: a['cert']) if out else None
    repeats = []
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            if all((ks[i + h] == ks[j + h] and es[i + h] == es[j + h] for h in range(t))):
                E = z[j] - z[i]
                s = sum(ks[i:i + t]) + sum(es[i:i + t])
                need(E % 2 ** s == 0, 'E % 2 ** s == 0')
                if not E:
                    continue
                ph = pi[j] - pi[i]
                ta = abs(u[j] - u[i])
                if ph and 2 ** s > ta:
                    cert = (F(2 ** s) - ta) / abs(ph)
                    need(C >= cert, 'C >= cert')
                    repeats.append(lg(cert))
    im = fmpz_mat(image_rows)
    hh, uu = im.hnf(transform=True)
    need(hh == uu * im and abs(int(uu.det())) == 1, 'hh == uu * im and abs(int(uu.det())) == 1')
    inds = [i for i in range(hh.nrows()) if any((hh[i, j] for j in range(2)))]
    imbase = fmpz_mat([[hh[i, j] for j in range(2)] for i in inds])
    lift = fmpz_mat([[uu[i, j] for j in range(len(bs))] for i in inds]) * fmpz_mat(bs)
    red, tran = imbase.lll(transform=True)
    need(red == tran*imbase and abs(int(tran.det())) == 1,
         'full unimodular affine-image reduction')
    lift = tran * lift
    image_out = []
    l1_out = []
    eh, eu = fmpz_mat([[a * z[0] + b, a] for a, b in image_rows]).hnf(transform=True)
    need(eh == eu*fmpz_mat([[a*z[0]+b, a] for a, b in image_rows]) and abs(int(eu.det())) == 1,
         'full unimodular evaluation-coordinate image')
    erows = [i for i in range(eh.nrows()) if any((eh[i, j] for j in range(2)))]
    normal = None
    if len(erows) == 2:
        j0, j1 = erows
        d, r = (int(eh[j0, 0]), int(eh[j0, 1]))
        h = int(eh[j1, 1])
        need(eh[j1, 0] == 0 and d > 0 and (h > 0), 'eh[j1, 0] == 0 and d > 0 and (h > 0)')
        zero_lift = [sum((int(eu[j1, j]) * bs[j][i] for j in range(len(bs)))) for i in range(n + 1)]
        need(sum((ci * zi for ci, zi in zip(zero_lift, z))) == 0, 'sum((ci * zi for ci, zi in zip(zero_lift, z))) == 0')
        need(common_clear*sum(zero_lift[i]*pi[i] for i in range(n+1)) == h and
             common_clear*sum(zero_lift[i]*pi[i]*D[i] for i in range(n+1)) == -h*z[0],
             'both coefficients of the source-zero integer lift')
        normal = dict(d=str(d), r=str(r), h=str(h), zero_lift_bits=log2(max((abs(x) for x in zero_lift))))
    for j in range(red.nrows()):
        a, b = [int(red[j, h]) for h in range(2)]
        cc = [int(lift[j, h]) for h in range(n + 1)]
        need(common_clear*sum(cc[i]*pi[i] for i in range(n+1)) == a and
             common_clear*sum(cc[i]*pi[i]*D[i] for i in range(n+1)) == b,
             'both coefficients of every reduced image lift')
        E = sum((ci * zi for ci, zi in zip(cc, z)))
        need(a * z[0] + b == common_clear * E, 'a * z[0] + b == common_clear * E')
        if not E:
            continue
        s = min((S[i] + v2(abs(ci)) + v2(z[i + t]) for i, ci in enumerate(cc) if ci))
        gg = gcd(abs(a), abs(b))
        lowgain = v2(common_clear) + s - v2(gg) - log2((abs(a) + abs(b)) // gg)
        actualgain = v2(abs((a * z[0] + b) // gg)) - log2((abs(a) + abs(b)) // gg)
        primitive_value = (a*z[0]+b)//gg
        need(F(2)**(v2(common_clear)+s-v2(gg)) <= 2**v2(abs(primitive_value)) <= abs(primitive_value) <= z[0]*((abs(a)+abs(b))//gg),
             'exact guaranteed precision and primitive source ceiling')
        image_out.append(dict(guaranteed_gain=lowgain, actual_gain=actualgain, lift_bits=log2(max((abs(x) for x in cc))), a=str(a), b=str(b), value=str(a * z[0] + b), content=str(gg)))
        if normal is not None and reduce_l1:
            qs = {-a // h, -a // h + 1, b // (h * z[0]), b // (h * z[0]) + 1}
            m = min(qs, key=lambda m: abs(a + m * h) + abs(b - m * h * z[0]))
            a1, b1 = (a + m * h, b - m * h * z[0])
            c1 = [ci + m * wi for ci, wi in zip(cc, zero_lift)]
            need(common_clear*sum(c1[i]*pi[i] for i in range(n+1)) == a1 and
                 common_clear*sum(c1[i]*pi[i]*D[i] for i in range(n+1)) == b1,
                 'both coefficients after exact l1 coset reduction')
            need(sum((ci * zi for ci, zi in zip(c1, z))) == E, 'sum((ci * zi for ci, zi in zip(c1, z))) == E')
            need(a1 * z[0] + b1 == common_clear * E, 'a1 * z[0] + b1 == common_clear * E')
            need(all((sum((ai * ci for ai, ci in zip(ar, c1))) == 0 for ar in aa)), 'all((sum((ai * ci for ai, ci in zip(ar, c1))) == 0 for ar in aa))')
            g1 = gcd(abs(a1), abs(b1))
            height = (abs(a1) + abs(b1)) // g1
            s1 = min((S[i] + v2(abs(ci)) + v2(z[i + t]) for i, ci in enumerate(c1) if ci))
            primitive = (a1 * z[0] + b1) // g1
            precision = 2 ** v2(abs(primitive))
            need(F(2)**(v2(common_clear)+s1-v2(g1)) <= precision,
                 'exact guaranteed valuation after l1 coset reduction')
            need(precision <= abs(primitive) <= z[0] * height, 'precision <= abs(primitive) <= z[0] * height')
            l1_out.append(dict(guaranteed_gain=v2(common_clear) + s1 - v2(g1) - log2(height), actual_gain=v2(abs(primitive)) - log2(height), lift_bits=log2(max((abs(x) for x in c1))), exact_ceiling_ratio=str(F(z[0] * height, precision)), a=str(a1), b=str(b1), multiple=str(m)))
    if normal is not None:
        normal['first_reduced_source_zero'] = int(red[0, 0]) * z[0] + int(red[0, 1]) == 0
    return dict(J=J, t=t, n=n, rank=len(bs), source_bits=log2(z[0]), anchor_bits=lg(C), dominant=len(out), best=best, best_repeat=max(repeats) if repeats else None, image_rows=image_out, first_coordinate_v3_toll=ternary_toll, normal=normal, l1_rows=l1_out)

def prod(xs):
    y = F(1)
    for x in xs:
        y *= x
    return y

def variable():
    for seed in (27, 703, 2 ** 61 - 1, 2 ** 127 - 1):
        z, k, e = path(seed)
        for J in (8, 12, 20, 32):
            if J > len(k):
                continue
            for t in (J // 3, J // 2):
                emit(test='twisted', seed=str(seed), conductors=list(zip(k[:J], e[:J])), **twisted(z[:J + 1], k[:J], e[:J], t, J - t))
    for r in (4, 8, 32):
        source, boundary = short_chain(r)
        z, k, e = path(source, limit=64)
        for J in (8, 12, 20):
            if J <= len(k):
                emit(test='short_chain_twisted', r=r, original=str(source), boundary=str(boundary), **twisted(z[:J + 1], k[:J], e[:J], J // 3, J - J // 3))
    z, k, e = path(27, limit=8)
    pi = F(1)
    D = F(0)
    for kk, ee in zip(k, e):
        pi *= F(3 ** kk, 2 ** (kk + ee))
        D += F(2 ** ee - 1, 2 ** ee) / pi
    need(D > 1, 'D > 1')
    emit(test='variable_anchor_not_unit', seed=27, bursts=len(k), D=str(D), C=str(F(28) + D))
    for q, c, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = seed
        p = 1
        B = 0
        den = 1
        seq = []
        for s in range(100):
            odd = x % 2
            seq.append(x)
            if odd:
                B = q * B + c * den
                p *= q
            den *= 2
            x = (q * x + c) // 2 if odd else x // 2
            if x == seed:
                break
        need(x == seed and p * seed + B == den * seed, 'x == seed and p * seed + B == den * seed')
        need((p - den) * seed + B == 0, '(p - den) * seed + B == 0')
        emit(test='control', q=q, c=c, seed=seed, orbit=seq, p=p, Q=den, B=B, fixed_defect=(p - den) * seed + B)

def short_chain(r):
    B = 3 ** 7 * (3 ** 8 * 699598486275416597 + 11185 * 2 ** 53) + 8479 * 2 ** 67
    M = 3 ** 54
    v0 = (9 * (5 * 2 ** 78 + B) - 2 ** 83) * pow(2, -85, M) % M
    if not v0 % 2:
        v0 += M
    mm = 9 * M
    residue = (9 * v0 + 1) * pow(2, -(3 * r + 1), mm) % mm
    t = residue + mm * ((7 - residue) * pow(mm, -1, 8) % 8)
    while gcd(18 * 8 ** (r - 1) * t - 1, 9 ** (r - 1) - 8 ** (r - 1)) != 1:
        t += 8 * mm
    v, rem = divmod(2 ** (3 * r + 1) * t - 1, 9)
    u, rem2 = divmod(1 + 4 * v, 9)
    source, rem3 = divmod(2 ** 78 * (32 * u - 5) - B, 3 ** 51)
    need(rem == rem2 == rem3 == 0 and source > 0 and source % 2, 'rem == rem2 == rem3 == 0 and source > 0 and source % 2')
    companion = (3 * source + 11) // 4
    need(4 * companion == 3 * source + 11, '4 * companion == 3 * source + 11')
    x = source
    for _ in range(86):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    boundary = 9 * 8 ** r * t - 5
    need(x == boundary, 'x == boundary')
    x = companion
    for _ in range(78):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    need(x == 24 * u + 1, 'x == 24 * u + 1')
    zz, kk, ee = path(boundary, limit=r, stop_drop=False)
    need(kk == [2] * r and ee == [1] * (r - 1) + [2], 'kk == [2] * r and ee == [1] * (r - 1) + [2]')
    return (source, boundary)

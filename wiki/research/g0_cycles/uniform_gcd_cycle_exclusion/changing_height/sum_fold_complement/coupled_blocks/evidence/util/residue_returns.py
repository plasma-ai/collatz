"""Residue-return controls and exact height-37 prime-order constraints."""
from common import require

def run():
    from fractions import Fraction as Q
    from math import gcd, lcm
    from common import source, rho, primitive, v2

    def build(e, limit=20000):
        d = 2 ** e - 3
        word = [e]
        W = 1
        seen = set()
        while W != -1 and W not in seen and (len(word) < limit) and (abs(W).bit_length() < 2048):
            seen.add(W)
            alpha = v2(3 * W - d)
            W = (3 * W - d) // 2 ** alpha
            word.append(alpha)
        return word if W == -1 else None

    def join(e, Qword, bits):
        al = []
        rev = set()
        for bit in bits:
            if bit:
                rev.add(len(al))
                al.extend(Qword)
            else:
                al.append(e)
        return (al, rev)

    def oriented(al, rev, H):
        word, sgn, xs, ys, D, M = source(al, rev, H)
        forcing = lcm(*(Q(n, D * M).denominator for n in xs + ys))
        B = 2 ** H
        ls = []
        zs = []
        ws = []
        for i, s in enumerate(sgn):
            x, y = (Q(forcing * xs[i], D * M), Q(forcing * ys[i], D * M))
            ll, ss = (x, y) if s > 0 else (y, x)
            require(ll.denominator == ss.denominator == 1 and ll > 0 and (ss > 0), 'll.denominator == ss.denominator == 1 and ll > 0 and (ss > 0)')
            ls.append(ll)
            zs.append((ll + B * ss) / (B + 1))
            ws.append((ll - B * ss) / (B - 1))
        return (word, forcing, ls, zs, ws, D, M)
    hits = []
    for e in range(3, 25):
        qw = build(e)
        if qw is None:
            print('no return in stated bounded probe:', e)
            continue
        print('normal/odd-loop pair:', e, 'Q_length', len(qw), 'Q_total', sum(qw), 'Q_word', qw if len(qw) < 25 else 'long')
        if len(qw) > 100:
            continue
        for H in range(2, e):
            C = 2 ** H + 1
            c = 2 ** H - 1
            for np in range(1, 8):
                for nq in (1, 3, 5, 7):
                    bits = (0,) * np + (1,) * nq
                    al, rev = join(e, qw, bits)
                    word, k, ll, zz, ww, D, M = oriented(al, rev, H)
                    delta = zz[0].denominator
                    if delta == 1:
                        continue
                    require(ww[0] == ww[1], 'ww[0] == ww[1]')
                    kept = al[1:]
                    DC = 2 ** sum(kept) - 3 ** len(kept)
                    gap = ll[1] - ll[0]
                    Z0 = C * zz[0]
                    Z1 = C * zz[1]
                    require(Z0.denominator == Z1.denominator == 1, 'Z0.denominator == Z1.denominator == 1')
                    require(k * C * rho(kept) == DC * Z0 - 3 ** len(kept) * (Z1 - Z0), 'k * C * rho(kept) == DC * Z0 - 3 ** len(kept) * (Z1 - Z0)')
                    returned = (zz[1] - zz[0]).denominator == 1
                    require(returned == (int(gap) % C == 0), 'returned == (int(gap) % C == 0)')
                    if returned:
                        require((2 ** e - 3) % delta == 0 and DC % delta == 0, '(2 ** e - 3) % delta == 0 and DC % delta == 0')
                    new_den = Q(k * C * rho(kept), DC).denominator
                    require((new_den == 1) == (int(gap) % DC == 0), '(new_den == 1) == (int(gap) % DC == 0)')
                    hits.append({'e': e, 'H': H, 'P_count': np, 'Q_count': nq, 'Q_word': qw, 'force': k, 'sum_den': delta, 'difference_den': ww[0].denominator, 'gD': gcd(C, D), 'gM': gcd(c, M), 'l_gap': int(gap), 'sum_residue_returns': returned, 'new_sum_scaled_den': new_den, 'kept_gD': gcd(C, DC), 'primitive': primitive(word)})
                    if len(hits) >= 4:
                        break
                if len(hits) >= 4:
                    break
            if len(hits) >= 4:
                break
        if len(hits) >= 4:
            break
    print('nontrivial sum-denominator cut controls:', hits)
    e = 4
    H = 2
    qw = build(e)
    al, rev = join(e, qw, (0,) * 5 + (1,))
    word, k, ll, zz, ww, D, M = oriented(al, rev, H)
    cut = 4
    kept = al[cut:]
    DC = 2 ** sum(kept) - 3 ** len(kept)
    C = 2 ** H + 1
    gap = int(ll[cut] - ll[0])
    require(ww[cut] == ww[0] and zz[0].denominator == 5, 'ww[cut] == ww[0] and zz[0].denominator == 5')
    require((zz[cut] - zz[0]).denominator == 1 and gap % C == 0, '(zz[cut] - zz[0]).denominator == 1 and gap % C == 0')
    require(gcd(C, D) == gcd(C, DC) == 5, 'gcd(C, D) == gcd(C, DC) == 5')
    newden = Q(k * C * rho(kept), DC).denominator
    require(newden == 52283 and gap % DC != 0, 'newden == 52283 and gap % DC != 0')
    require((k, gap, DC) == (44667506351, -1357274880, 261415), 'accepted residue-return parameters')
    print('sum-residue return is insufficient:', {'H': H, 'forcing': k, 'sum_den': zz[0].denominator, 'deleted_length': cut, 'l_gap': gap, 'kept_D': DC, 'old_gD': gcd(C, D), 'kept_gD': gcd(C, DC), 'new_sum_scaled_den': newden})

    def factors(n):
        ans = {}
        p = 2
        while p * p <= n:
            while n % p == 0:
                ans[p] = ans.get(p, 0) + 1
                n //= p
            p = 3 if p == 2 else p + 2
        if n > 1:
            ans[n] = ans.get(n, 0) + 1
        return ans

    def order(g, p):
        out = p - 1
        for q in factors(p - 1):
            while out % q == 0 and pow(g, out // q, p) == 1:
                out //= q
        require(pow(g, out, p) == 1, 'pow(g, out, p) == 1')
        return out

    def log_two(x, p, ord2):
        y = 1
        for a in range(ord2):
            if y == x:
                return a
            y = 2 * y % p
        raise ValueError((x, p))
    gD = 45812984491
    pM = 616318177
    require(factors(gD) == {1777: 1, 25781083: 1}, 'factors(gD) == {1777: 1, 25781083: 1}')
    require(factors(pM) == {pM: 1}, 'factors(pM) == {pM: 1}')
    rows = {}
    for p in (1777, 25781083, pM):
        oo = order(2, p)
        ss = order(3, p)
        nn = ss // gcd(ss, oo)
        rr = log_two(pow(3, nn, p), p, oo)
        rows[p] = (oo, ss, nn, rr)
    require(rows[pM][0] == 37 and v2(rows[pM][2] // 2) == 3, 'rows[pM][0] == 37 and v2(rows[pM][2] // 2) == 3')
    L0 = 17893411524264
    for ps in ((1777, pM), (25781083, pM), (1777, 25781083, pM)):
        q0 = lcm(*(rows[p][2] for p in ps))
        mult = 1
        for i, p in enumerate(ps):
            op, sp, np, rp = rows[p]
            for pp in ps[i + 1:]:
                oq, sq, nq, rq = rows[pp]
                mod = gcd(op, oq)
                diff = (rp * (q0 // np) - rq * (q0 // nq)) % mod
                mult = lcm(mult, mod // gcd(mod, diff))
        qeven = q0 * mult
        residues = [(log_two((-1 if p == pM else 1) * pow(3, L0, p) % p, p, rows[p][0]), rows[p][0]) for p in ps]
        for r0, o0 in residues:
            for r1, o1 in residues:
                require((r0 - r1) % gcd(o0, o1) == 0, '(r0 - r1) % gcd(o0, o1) == 0')
        print('H37 joint-return modulus:', {'sum_factors': [p for p in ps if p != pM], 'minimum_even_return_length': qeven, 'L0_odd_a_residues': residues})
    require(rows == {1777: (74,888,12,29), 25781083: (74,8593694,116131,49), 616318177: (37,308159088,8328624,3)}, 'exact prime-order table')
    print('H37 prime orders (ord2,ord3,relative_q,a_residue):', rows)

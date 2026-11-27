"""Exact finite checks; author code, with optimization-safe obligations."""
from .arithmetic import require
from fractions import Fraction

def T(z):
    return (3 * z + 1) // 2 if z & 1 else z // 2

def ud(z):
    v = z + 1
    d = (v & -v).bit_length() - 1
    return (v >> d, d)

def native_order(z, q, c):
    v = (q - 2) * z + c
    if v <= 0:
        return None
    d = (v & -v).bit_length() - 1
    return (v >> d, d)

def cylinder_controls():
    word = '11011011000'
    rows = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        r, z, A = (0, 0, 1)
        for t, ee in enumerate(word):
            e = int(ee)
            digit = (e - z) % 2
            r += digit * (1 << t)
            z = (q ** e * (z + A * digit) + c * e) // 2
            A *= q ** e
        checks = []
        for k in range(8):
            n = r + (1 << len(word)) * k
            if n <= 1:
                continue
            x = n
            native = native_order(n, q, c)
            loss = None
            for t in range(13):
                if t and native_order(x, q, c) is not None:
                    if native_order(x, q, c) < native and loss is None:
                        loss = t
                if t < len(word):
                    require(x & 1 == int(word[t]), 'exact obligation: x & 1 == int(word[t])')
                if t == 11:
                    require(x == z + q ** 6 * k, 'exact obligation: x == z + q ** 6 * k')
                x = (q * x + c) // 2 if x & 1 else x // 2
            checks.append(dict(n=n, minimum_loss_by_12=loss))
        rows.append(dict(q=q, c=c, source_residue=r, endpoint=z, word=word, checks=checks))
    return rows

def cylinders(depth, q, c):
    states = [(1, (q + c) // 2, q, Fraction(1, q), Fraction(-(q + c), 2 * q), '', False)]
    merged = []
    for t in range(1, depth + 1):
        nxt = []
        for r, x, A, a, b, word, touched in states:
            for e in (0, 1):
                bit = (e - x) % 2
                rr = r + bit * (1 << t)
                xx = (q ** e * (x + A * bit) + c * e) // 2
                AA = A * q ** e
                delta = (e + b.numerator) % 2
                aa = a * Fraction(q) ** (delta - e)
                bb = (q ** delta * b + c * delta - c * e * aa) / 2
                ww = word + str(e)
                hit = touched or aa == 1
                if aa == 1 and bb == 0:
                    for lift in (1, 2):
                        nn = rr + lift * (1 << t + 1)
                        xx_check, yy_check = (nn, nn // 2)
                        for letter in '1' + ww:
                            require(xx_check & 1 == int(letter), 'exact obligation: xx_check & 1 == int(letter)')
                            xx_check = (q * xx_check + c) // 2 if xx_check & 1 else xx_check // 2
                        for _ in range(t):
                            yy_check = (q * yy_check + c) // 2 if yy_check & 1 else yy_check // 2
                        require(xx_check == yy_check, 'exact obligation: xx_check == yy_check')
                    merged.append(dict(source_residue=rr, bits=t + 1, word='1' + ww, ones=ww.count('1'), zeros=ww.count('0')))
                else:
                    nxt.append((rr, xx, AA, aa, bb, ww, hit))
        states = nxt
    masses = {}
    for p in (Fraction(1, 2), Fraction(631, 1000), Fraction(3, 4)):
        mass = sum((p ** row['ones'] * (1 - p) ** row['zeros'] for row in merged), Fraction(0))
        masses[str(p)] = dict(exact=str(mass), decimal=float(mass))
    zero_slope_leaf = sum((1 for st in states if st[-1]))
    return dict(depth=depth, q=q, c=c, merger_prefixes=len(merged), unmerged_leaves=len(states), merger_mass=masses, first_prefixes=merged[:10], unmerged_leaves_with_slope_one_seen=zero_slope_leaf)

def reset_scan(count, base=2555, stride=4096):
    rows = []
    eligible = 0
    direct_shared = 0
    cylinder_shared = 0
    for k in range(count):
        n = base + stride * k
        m = n // 2
        B = n.bit_length()
        x, X = (n, [])
        for t in range(4000):
            if t and ud(x) < ud(n):
                break
            X.append(x)
            x = T(x)
        else:
            raise RuntimeError('minimum window scan truncated')
        if len(X) <= B:
            continue
        eligible += 1
        Y = {}
        y = m
        for s in range(20000):
            if y in Y:
                break
            Y[y] = s
            y = T(y)
        else:
            raise RuntimeError('output scan truncated')
        shared, hits = ([], [])
        for t in range(B, len(X)):
            z = X[t]
            if z in Y:
                shared.append([t, Y[z], z])
            if z % 768 == 181 and (z + 2) // 3 in Y:
                hits.append([t, Y[(z + 2) // 3], z])
        direct_shared += bool(shared)
        cylinder_shared += bool(hits)
        if len(rows) < 12 or shared or hits:
            rows.append(dict(n=n, bits=B, minimum_loss=len(X), direct_shared=shared[:1], cylinder_hits=hits[:1]))
    return dict(count=count, base=base, stride=stride, post_bit_minimum_survivors=eligible, with_direct_merger=direct_shared, with_cylinder=cylinder_shared, examples=rows)

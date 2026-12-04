"""Full native inverse components; safeguards never certify exhaustion."""
from fractions import Fraction as F
from .common import N0,DN,D,need
ALPHA=F(2**36,D)
BETA=F(17*2**30,D)-4

def sign_affine(a, b, Nmin=N0):
    if not a:
        return (b > 0) - (b < 0)
    need('Nmin > abs(b).bit_length()', Nmin > abs(b).bit_length())
    return (a > 0) - (a < 0)

def original_cut_root(t):
    need('0 <= t <= 30', 0 <= t <= 30)
    c, o = (5, 0)
    for _ in range(t):
        if c % 2:
            c = (3 * c - 1) // 2
            o += 1
        else:
            c //= 2
    p = 23 - o
    need('p >= 0', p >= 0)
    return (2 ** (36 - t), 17 * 2 ** (30 - t) + (1 - c) * 3 ** p, p, '')

def component(j, peak, odd_safeguard=256, node_safeguard=100000, original_cut=None):
    N = N0 + DN * j
    mod = 3 ** (odd_safeguard + 3)
    z = pow(2, N, mod)
    root = (4, -4, 0, '') if original_cut is None else original_cut_root(original_cut)
    stack = [root]
    nodes = []
    cuts = []
    canonical = []
    paid = []
    maxp = 0
    while stack:
        if len(nodes) >= node_safeguard:
            return dict(status='incomplete_node_safeguard', nodes=len(nodes))
        a, b, p, w = stack.pop()
        if p >= odd_safeguard:
            return dict(status='incomplete_odd_safeguard', nodes=len(nodes))
        maxp = max(maxp, p)
        need('(a * z + b) % 3 ** p == 0', (a * z + b) % 3 ** p == 0)
        need('sign_affine(a, b - 3 ** p) > 0', sign_affine(a, b - 3 ** p) > 0)
        u = (a * z + b) // 3 ** p % 3
        row = dict(a=a, b=b, p=p, w=w, u=u)
        nodes.append(row)
        if b % 2 == 0 and u:
            price = sign_affine(a * D - 2 ** 36 * 3 ** p, b * D - (17 * 2 ** 30 - 4 * D) * 3 ** p)
            cr = dict(row, price_sign=price)
            canonical.append(cr)
            if price < 0:
                paid.append(cr)
        if u == 1:
            row['stop'] = 'dead_ternary_unit'
            continue
        for bit in (0, 1):
            if bit:
                if u:
                    continue
                an, bn, pn = (2 * a, 2 * b, p + 1)
            else:
                an, bn, pn = (2 * a, 2 * b - 3 ** p, p)
            s = sign_affine(an * D - peak * 2 ** 36 * 3 ** pn, bn * D - peak * (17 * 2 ** 30 - 4 * D) * 3 ** pn)
            wn = w + str(bit)
            if s > 0:
                cuts.append(dict(a=an, b=bn, p=pn, w=wn))
            else:
                stack.append((an, bn, pn, wn))
    guard_power = max(0, maxp - 23)
    return dict(status='closed', j=j, peak=peak, original_cut=original_cut, root=list(root), nodes=len(nodes), max_odd=maxp, guard_residue=j % 3 ** guard_power, guard_modulus=3 ** guard_power, guard_power=guard_power, canonical_count=len(canonical), paid=paid, node_records=nodes, cut_records=cuts, canonical_records=canonical)

def verify(cert):
    need("cert['status'] == 'closed'", cert['status'] == 'closed')
    j, peak = (cert['j'], cert['peak'])
    g = cert['guard_power']
    need("24 + g > cert['max_odd']", 24 + g > cert['max_odd'])
    prec = cert['max_odd'] + 2
    z = pow(2, N0 + DN * j, 3 ** prec)
    byword = {r['w']: r for r in cert['node_records']}
    cuts = {r['w']: r for r in cert['cut_records']}
    need('nonnegative original and positive peak', j >= 0 and peak >= 1)
    need('unique node and cut words', len(byword) == len(cert['node_records'])
         and len(cuts) == len(cert['cut_records']))
    need('nodes and cuts disjoint', not set(byword).intersection(cuts))
    need('actual maximum denominator', cert['max_odd'] == max(r['p'] for r in byword.values()))
    need('exact guard', g == max(0, cert['max_odd'] - 23)
         and cert['guard_modulus'] == 3 ** g
         and cert['guard_residue'] == j % 3 ** g)
    need("len(byword) == cert['nodes']", len(byword) == cert['nodes'])
    rr = byword['']
    need("[rr['a'], rr['b'], rr['p'], ''] == cert['root']", [rr['a'], rr['b'], rr['p'], ''] == cert['root'])
    seen = set()
    seen_cuts = set()
    stack = ['']
    while stack:
        w = stack.pop()
        r = byword[w]
        seen.add(w)
        a, b, p = (r['a'], r['b'], r['p'])
        need('power of two coefficient and integral denominator',
             a > 0 and a & (a - 1) == 0 and p >= 0)
        need('retained node within peak',
             sign_affine(a * D - peak * 2 ** 36 * 3 ** p,
                         b * D - peak * (17 * 2 ** 30 - 4 * D) * 3 ** p) <= 0)
        need('(a * z + b) % 3 ** p == 0', (a * z + b) % 3 ** p == 0)
        u = (a * z + b) // 3 ** p % 3
        need("r['u'] == u", r['u'] == u)
        need('sign_affine(a, b - 3 ** p) > 0', sign_affine(a, b - 3 ** p) > 0)
        if u == 1:
            need("r['stop'] == 'dead_ternary_unit'", r['stop'] == 'dead_ternary_unit')
            continue
        for bit in (0, 1):
            if bit:
                if u:
                    continue
                nxt = (2 * a, 2 * b, p + 1)
            else:
                nxt = (2 * a, 2 * b - 3 ** p, p)
            wn = w + str(bit)
            an, bn, pn = nxt
            q = byword.get(wn) or cuts.get(wn)
            need('q is not None', q is not None)
            need("(q['a'], q['b'], q['p']) == nxt", (q['a'], q['b'], q['p']) == nxt)
            ss = sign_affine(an * D - peak * 2 ** 36 * 3 ** pn, bn * D - peak * (17 * 2 ** 30 - 4 * D) * 3 ** pn)
            if wn in cuts:
                need('ss > 0', ss > 0)
                seen_cuts.add(wn)
            else:
                need('ss <= 0', ss <= 0)
                stack.append(wn)
    need('seen == set(byword)', seen == set(byword))
    need('every cut is reached', seen_cuts == set(cuts))
    need('complete canonical count', len(cert['canonical_records']) == cert['canonical_count'])
    need('unique canonical words', len({r['w'] for r in cert['canonical_records']})
         == len(cert['canonical_records']))
    need("{r['w'] for r in cert['canonical_records']} == {w for w, r in byword.items() if not r['b'] % 2 and r['u']}", {r['w'] for r in cert['canonical_records']} == {w for w, r in byword.items() if not r['b'] % 2 and r['u']})
    for r in cert['canonical_records']:
        a, b, p = (r['a'], r['b'], r['p'])
        need('canonical row matches its native node',
             all(r[key] == byword[r['w']][key] for key in ('a', 'b', 'p', 'u')))
        need("not b % 2 and r['u']", not b % 2 and r['u'])
        need("r['price_sign'] == sign_affine(a * D - 2 ** 36 * 3 ** p, b * D - (17 * 2 ** 30 - 4 * D) * 3 ** p)", r['price_sign'] == sign_affine(a * D - 2 ** 36 * 3 ** p, b * D - (17 * 2 ** 30 - 4 * D) * 3 ** p))
    need("cert['paid'] == [r for r in cert['canonical_records'] if r['price_sign'] < 0]", cert['paid'] == [r for r in cert['canonical_records'] if r['price_sign'] < 0])

def ordinary_repair():
    R, root = (32, 168)
    stack = [(root, '')]
    seen = {}
    paid = []
    while stack:
        W, w = stack.pop()
        if W in seen:
            continue
        seen[W] = w
        if W % 2 == 0 and W % 3 and (W < R):
            paid.append((W, w))
        if W % 3 == 1:
            continue
        if 2 * W - 1 <= 32 * R:
            stack.append((2 * W - 1, w + '0'))
        if W % 3 == 0 and W > 3:
            stack.append((2 * W // 3, w + '1'))
    need('(28, seen[28]) in paid and len(seen[28]) == 26', (28, seen[28]) in paid and len(seen[28]) == 26)
    need('len(seen[32]) == 23', len(seen[32]) == 23)
    return dict(R=R, target=root - 1, peak=32 * R, nodes=len(seen), donor_price=28, inverse_word=seen[28], source_clock=23, donor_clock=26, paid_prices=sorted((W for W, _ in paid)))

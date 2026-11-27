"""Exact native controls, conductor charges and finite U-word tests.

Author evidence; all input domains are finite and specified in this module."""

from audit import need, OUT
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import json


def carry(w, m=3):
    c, power = (0, 1)
    for a in w:
        c = m * c + power
        power *= 2**a
    return c


def conductor(w, m=3):
    return 2 ** sum(w) - m ** len(w)


def states(w, m=3, d=1):
    D = conductor(w, m)
    ns = tuple((Q(d * carry(w[i:] + w[:i], m), D) for i in range(len(w))))
    need(
        all(
            (
                m * n + d == 2**a * ns[(i + 1) % len(w)]
                for i, (n, a) in enumerate(zip(ns, w))
            )
        ),
        'all((m * n + d == 2 ** a * ns[(i + 1) % len(w)] for i, (n, a) in enumerate(zip(ns, w))))',
    )
    return ns


def step(x, m=3, d=1):
    z = m * x + d
    a = 0
    while z and z % 2 == 0:
        z //= 2
        a += 1
    return (z, a)


def factor(n):
    n = abs(int(n))
    need(n > 0, 'n > 0')
    ans = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        ans[n] = ans.get(n, 0) + 1
    return ans


def support(ns, m=3):
    return set((2, m)).union(*(factor(n) for n in ns))


def prefix_affines(w, m=3):
    out, alpha, beta = ([], Q(1), Q(0))
    for a in w:
        out.append((alpha, beta))
        alpha, beta = (m * alpha / 2**a, (m * beta + 1) / 2**a)
    return out


def Ctile(b):
    return (1, 1, 3, 1, 1, b)


def Ctarg(b):
    return (1, 1, 1, 1, 1, b + 2)


def joins(bs, constructor=Ctile):
    return tuple((a for b in bs for a in constructor(b)))


def prim(w):
    for p in range(1, len(w) + 1):
        if len(w) % p == 0 and w == w[:p] * (len(w) // p):
            return w[:p]
    raise AssertionError(w)


def canonical(w):
    w = prim(w)
    return min((w[i:] + w[:i] for i in range(len(w))))


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, set):
        return sorted(value)
    raise TypeError(type(value))


def main():
    out = {}
    controls = {
        'T1': (3, 1, (2,)),
        'M5': (3, -1, (1, 2)),
        'M17': (3, -1, (1, 1, 1, 2, 1, 1, 4)),
        'negative_plus5': (3, 1, (1, 2)),
        'negative_plus17': (3, 1, (1, 1, 1, 2, 1, 1, 4)),
        'F13': (5, 1, (1, 1, 5)),
        'F17': (5, 1, (1, 3, 3)),
        'O47': (3, 47, (1, 1, 1, 4)),
    }
    out['native_controls'] = {
        name: dict(m=m, d=d, word=w, D=conductor(w, m), states=states(w, m, d))
        for name, (m, d, w) in controls.items()
    }
    need(
        out['native_controls']['M17']['states'][0] == 17,
        "out['native_controls']['M17']['states'][0] == 17",
    )
    need(
        out['native_controls']['negative_plus17']['states'][0] == -17,
        "out['native_controls']['negative_plus17']['states'][0] == -17",
    )
    charges = []
    for m, d, n, v, z in [
        (3, -1, 17, (1,), (2,)),
        (5, 1, 13, (1,), (3, 3)),
        (3, 47, 65, (1, 1, 1, 1), (4,)),
        (5, 1, 13, (1,), (4,)),
    ]:
        Xv, Xz = (2 ** sum(v), 2 ** sum(z))
        Yv, Yz = (m ** len(v), m ** len(z))
        Rv = d * carry(v, m) - (Xv - Yv) * n
        Rz = d * carry(z, m) - (Xz - Yz) * n
        Dp = Xv * Xz - Yv * Yz
        K = Yz * Rv + Xv * Rz
        need(K == d * carry(v + z, m) - Dp * n, 'K == d * carry(v + z, m) - Dp * n')
        target = states(v + z, m, d)
        need(target[0] == n + Q(K, Dp), 'target[0] == n + Q(K, Dp)')
        charges.append(dict(m=m, d=d, base=n, v=v, z=z, K=K, Dp=Dp, target=target))
    need(
        [(z['K'], z['Dp']) for z in charges]
        == [(12, -1), (12, 3), (9072, 13), (-84, 7)],
        "[(z['K'], z['Dp']) for z in charges] == [(12, -1), (12, 3), (9072, 13), (-84, 7)]",
    )
    need(states((1, 4), 5, 1) == (1, 3), 'states((1, 4), 5, 1) == (1, 3)')
    need(gcd(7, 1) == 1, 'gcd(7, 1) == 1')
    out['residual_charges'] = charges
    conjugacy_checks = 0
    for name, (m, d, w) in controls.items():
        p = states(w, m, d)[0]
        lam = Q(m ** len(w), 2 ** sum(w))
        for r in range(1, 5):
            pp = Q(7, 3)
            for x in (Q(-2), Q(0), Q(11, 7), p):
                lhs = pp + (lam * x + (1 - lam) * p - p) ** r
                rhs = lam**r * (pp + (x - p) ** r) + (1 - lam**r) * pp
                need(lhs == rhs, 'lhs == rhs')
                conjugacy_checks += 1
        for x in (p + 1, p + 2):
            need(
                1 / (lam * x + (1 - lam) * p - p) == 1 / lam / (x - p),
                '1 / (lam * x + (1 - lam) * p - p) == 1 / lam / (x - p)',
            )
    out['rational_conjugacy_checks'] = conjugacy_checks
    scaling_checks = 0
    for name, (m, d, w) in controls.items():
        ns = states(w, m, d)
        for scale in (3, 5, 7):
            scaled = states(w, m, d * scale)
            need(
                scaled == tuple((scale * n for n in ns)),
                'scaled == tuple((scale * n for n in ns))',
            )
            need(
                tuple((n / scale for n in scaled)) == ns,
                'tuple((n / scale for n in scaled)) == ns',
            )
            scaling_checks += 1
    out['offset_roundtrip_checks'] = scaling_checks
    u, v = ((1, 1, 3), (1, 3, 1))
    w = u + v
    need(
        (carry(u), carry(v), conductor(u), conductor(w)) == (19, 31, 5, 295),
        '(carry(u), carry(v), conductor(u), conductor(w)) == (19, 31, 5, 295)',
    )
    need(
        states(w, 3, 59) == (301, 481, 751, 289, 463, 181),
        'states(w, 3, 59) == (301, 481, 751, 289, 463, 181)',
    )
    need(
        all((n.denominator == 1 for n in states(w, 3, 59))),
        'all((n.denominator == 1 for n in states(w, 3, 59)))',
    )
    need(
        all((states(z, 3, 59)[0].denominator == 5 for z in (u, v))),
        'all((states(z, 3, 59)[0].denominator == 5 for z in (u, v)))',
    )
    need(
        (carry(u) + carry(v)) % conductor(u) == 0,
        '(carry(u) + carry(v)) % conductor(u) == 0',
    )
    out['dividing_clock_failure'] = dict(
        source_word=w,
        offset=59,
        source=states(w, 3, 59),
        half_starts=[states(z, 3, 59)[0] for z in (u, v)],
        carries=(carry(u), carry(v)),
        Dhalf=5,
        Dfull=295,
    )
    need(carry(Ctile(1)) == 1121 == 19 * 59, 'carry(Ctile(1)) == 1121 == 19 * 59')
    need(carry(Ctarg(1)) == 665 == 19 * 35, 'carry(Ctarg(1)) == 665 == 19 * 35')
    lam = Q(35, 59)
    need(
        Q(carry(Ctarg(1), 5), carry(Ctile(1), 5)) == Q(1729, 2041) != lam,
        'Q(carry(Ctarg(1), 5), carry(Ctile(1), 5)) == Q(1729, 2041) != lam',
    )
    tile_checks = 0
    for b in range(1, 33):
        s, t = (Ctile(b), Ctarg(b))
        need(
            (len(s), sum(s)) == (len(t), sum(t)), '(len(s), sum(s)) == (len(t), sum(t))'
        )
        need(Q(carry(t), carry(s)) == lam, 'Q(carry(t), carry(s)) == lam')
        for alpha, beta in prefix_affines(s):
            need(alpha > lam and beta >= 0, 'alpha > lam and beta >= 0')
        for x in (Q(1), Q(19, 5), Q(59), Q(1000001)):
            old = [a * x + c for a, c in prefix_affines(s)]
            new = [a * lam * x + c for a, c in prefix_affines(t)]
            need(min(new) < min(old), 'min(new) < min(old)')
            need(max(new) > max(old), 'max(new) > max(old)')
            tile_checks += 1
    need(pow(2, 29, 59) == 58, 'pow(2, 29, 59) == 58')
    need(
        next((i for i in range(1, 59) if pow(2, i, 59) == 1)) == 58,
        'next((i for i in range(1, 59) if pow(2, i, 59) == 1)) == 58',
    )
    need(pow(3, 6, 59) == pow(2, 10, 59), 'pow(3, 6, 59) == pow(2, 10, 59)')
    out['new_tile'] = dict(
        source=Ctile(1),
        target=Ctarg(1),
        scale=lam,
        source_prefix=prefix_affines(Ctile(1)),
        finite_comparison_checks=tile_checks,
        normalizer_order=58,
    )
    tile_census = dict(
        presentations=0,
        positive=0,
        ordinary_sector=0,
        shared59=0,
        integral_at_primitive_offset=0,
        failed_gate=0,
        supported_small=0,
    )
    sector_without5 = None
    for r in range(1, 6):
        for bs in product(range(1, 6), repeat=r):
            w, t = (joins(bs), joins(bs, Ctarg))
            D = conductor(w)
            tile_census['presentations'] += 1
            need(Q(carry(t), carry(w)) == lam, 'Q(carry(t), carry(w)) == lam')
            need(
                (D % 59 == 0) == ((sum(bs) - 3 * r) % 58 == 0),
                '(D % 59 == 0) == ((sum(bs) - 3 * r) % 58 == 0)',
            )
            if D <= 0:
                continue
            tile_census['positive'] += 1
            c = D // gcd(D, carry(w))
            ns, ys = (states(w, 3, c), states(t, 3, c))
            need(
                all((n.denominator == 1 and n > 0 and int(n) % 2 for n in ns)),
                'all((n.denominator == 1 and n > 0 and int(n) % 2 for n in ns))',
            )
            need(min(ys) < min(ns), 'min(ys) < min(ns)')
            gate = int(ns[0]) % 59 == 0
            need(
                all((y.denominator == 1 for y in ys)) == gate,
                'all((y.denominator == 1 for y in ys)) == gate',
            )
            if D % 59 == 0:
                tile_census['shared59'] += 1
            if gate:
                tile_census['integral_at_primitive_offset'] += 1
            else:
                tile_census['failed_gate'] += 1
            sector = 2 ** sum(w) * 3 ** len(w) <= 10 ** len(w)
            if sector:
                tile_census['ordinary_sector'] += 1
                if not any((int(n) % 5 == 0 for n in ns)) and sector_without5 is None:
                    sector_without5 = dict(
                        bs=bs, word=w, D=D, offset=c, source=ns, target=ys, gate=gate
                    )
            if r <= 2 and gate:
                S = support(ns)
                if support(ys) <= S:
                    tile_census['supported_small'] += 1
    out['new_tile_census'] = tile_census
    out['sector_without_five'] = sector_without5
    need(
        states(Ctile(3), 3, 5) == (19, 31, 49, 19, 31, 49),
        'states(Ctile(3), 3, 5) == (19, 31, 49, 19, 31, 49)',
    )
    need(
        states(Ctarg(3), 3, 5)[0] == Q(665, 59),
        'states(Ctarg(3), 3, 5)[0] == Q(665, 59)',
    )
    old = states(Ctile(4), 3, 1319)
    new = states(Ctarg(4), 3, 1319)
    need(
        old == (1121, 2341, 4171, 1729, 3253, 5539),
        'old == (1121, 2341, 4171, 1729, 3253, 5539)',
    )
    need(
        all((n.denominator == 1 for n in new)), 'all((n.denominator == 1 for n in new))'
    )
    need(
        5 not in support(old) and 5 in support(new),
        '5 not in support(old) and 5 in support(new)',
    )
    out['new_tile_gate_failure'] = dict(
        offset=5, source=states(Ctile(3), 3, 5), target=states(Ctarg(3), 3, 5)
    )
    out['new_tile_support_failure'] = dict(
        offset=1319,
        source=old,
        target=new,
        source_support=support(old),
        target_support=support(new),
    )
    hits = {}
    for name, (m, d, w) in controls.items():
        ww = w * (2 + 6 // len(w))
        hits[name] = [i for i in range(len(w)) if ww[i : i + 5] == (1, 1, 3, 1, 1)]
    need(not any(hits.values()), 'not any(hits.values())')
    out['native_control_C_prefix_hits'] = hits
    path_hits = []
    for n in range(59, 2000000, 118):
        x, w, src = (n, [], [n])
        for _ in range(6):
            x, a = step(x)
            w.append(a)
            src.append(x)
        if tuple(w[:5]) != (1, 1, 3, 1, 1):
            continue
        b = w[-1]
        y = 35 * n // 59
        targ = [y]
        for a in Ctarg(b):
            yy, aa = step(y)
            need(aa == a, 'aa == a')
            y = yy
            targ.append(y)
        need(59 * y == 35 * x, '59 * y == 35 * x')
        need(min(targ[:-1]) < min(src[:-1]), 'min(targ[:-1]) < min(src[:-1])')
        context = list(src)
        z = x
        for _ in range(90):
            if z == 1:
                break
            z, _ = step(z)
            context.append(z)
        S = support(context)
        missing = support(targ) - S
        path_hits.append(
            dict(
                start=n,
                word=w,
                source=src,
                target=targ,
                context=context,
                source_support=S,
                missing=missing,
            )
        )
        if not missing:
            break
    out['new_tile_positive_path_search'] = dict(
        limit=2000000,
        prefix_hits=len(path_hits),
        first=path_hits[0] if path_hits else None,
        supported=next((a for a in path_hits if not a['missing']), None),
    )
    dest = OUT / 'native_controls.json'
    dest.write_text(json.dumps(out, default=encode, indent=2) + '\n')
    print(
        json.dumps(
            {
                'file': str(dest),
                'charge_pairs': [(z['K'], z['Dp']) for z in charges],
                'tile_census': tile_census,
                'sector_without5_bs': None
                if sector_without5 is None
                else sector_without5['bs'],
                'path_hits': len(path_hits),
                'supported_path_start': None
                if not path_hits or path_hits[-1]['missing']
                else path_hits[-1]['start'],
            },
            default=encode,
            indent=2,
        )
    )

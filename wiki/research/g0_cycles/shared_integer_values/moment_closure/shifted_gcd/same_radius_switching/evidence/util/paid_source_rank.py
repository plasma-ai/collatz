"""Full adjacent-swap payment, finite source ranks and normalization controls.

All arithmetic is exact. The rank is restricted to one fixed block family."""
from util.checks import require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
OWNER = Path(__file__).resolve().parents[2]
from util import source_contexts as ctx
from util.contexts import N_SOURCE
a, b = (3 ** 266, 2 ** 422)
C, K = (ctx.C, ctx.K)

def data(w):
    p = q = 1
    s = 0
    for x in w:
        aa, bb = (a * 3 ** x, b * 2 ** x)
        p, q, s = (aa * p, bb * q, aa * s + bb * q)
    return (p, q, s)

def v2(z):
    require(z, 'exact obligation: z')
    z = abs(z)
    return (z & -z).bit_length() - 1

def path(w, d, z):
    zs = [z]
    for x in w:
        require(z > 0 and v2(z) == 422 + x, 'exact obligation: z > 0 and v2(z) == 422 + x')
        z = a * 3 ** x * (z >> 422 + x) + d
        zs.append(z)
    return zs

def complete_context(window, position, z):
    """Reconstruct both sides of this one ordinary source, including its past."""
    rho, modulus = ctx.rho(window, position)
    require((z-rho) % modulus == 0, 'complete context belongs to this source')
    previous = z
    for x in reversed(window[:position]):
        numerator = (b*2**x)*(previous-C)
        previous, remainder = divmod(numerator, a*3**x)
        require(remainder == 0 and previous > 0, 'positive integral original predecessor')
        require(v2(previous) == 422+x, 'original predecessor valuation')
    require(previous % a == C % a, 'initial ternary class before the full past')
    path(window[position:], C, z)
    return rho, modulus

def rank(y, d):
    return max(-y, 0, y - d)

def family(prefix, suffix):
    u, v = (prefix + (0, 1) + suffix, prefix + (1, 0) + suffix)
    p, q, su = data(u)
    pp, qq, sv = data(v)
    require((p, q) == (pp, qq), 'exact obligation: (p, q) == (pp, qq)')
    smooth = a * b * data(suffix)[0] * data(prefix)[1]
    require(su - sv == smooth, 'exact obligation: su - sv == smooth')
    require(C < p + q, 'exact obligation: C < p + q')
    return (u, v, p, q, su, sv, smooth)

def two_run_gcd():
    checked = selector_checks = 0
    for n in range(2, 7):
        for cut in range(n - 1):
            for rest in product((0, 1), repeat=n - 2):
                pre, suf = (rest[:cut], rest[cut:])
                u, v, p, q, su, sv, smooth = family(pre, suf)
                if q <= p:
                    continue
                D0 = q - p
                primitive_d = D0 // gcd(D0, su)
                for scale in (1, 5, 7):
                    d = primitive_d * scale
                    require(d * su % D0 == 0, 'exact obligation: d * su % D0 == 0')
                    require(gcd(D0, d * sv) == gcd(D0, d), 'exact obligation: gcd(D0, d * sv) == gcd(D0, d)')
                    reference = F(d * sv, D0)
                    original = d * su // D0
                    paid = reference.denominator * original - reference.numerator
                    require(paid == d * smooth // gcd(D0, d), 'exact obligation: paid == d * smooth // gcd(D0, d)')
                    require(paid >= smooth, 'exact obligation: paid >= smooth')
                    selector_checks += 1
                for g in range(2, 7):
                    for ell in range(1, g):
                        w = u * ell + v * (g - ell)
                        pp, qq, ss = data(w)
                        D = qq - pp
                        h = gcd(g, ell)
                        bound = q ** h - p ** h
                        require(gcd(D, smooth) == 1, 'exact obligation: gcd(D, smooth) == 1')
                        require((q - p) * ss == sv * D + smooth * p ** (g - ell) * (q ** ell - p ** ell), 'exact obligation: (q - p) * ss == sv * D + smooth * p ** (g - ell) * (q ** ell - p ** ell)')
                        G = gcd(D, ss)
                        require(bound % G == 0, 'exact obligation: bound % G == 0')
                        d = D // G
                        require(d >= q ** (g - h) > C, 'exact obligation: d >= q ** (g - h) > C')
                        require(d >= p + q, 'exact obligation: d >= p + q')
                        checked += 1
    print('Two-run full gcd and clearing-offset bounds:', checked, 'exact cases', flush=True)
    print('Whole-word adjacent-reference price saturation:', selector_checks, 'exact ordinary changed-offset tests', flush=True)

def cycle_controls():
    checked = 0
    smallest_slack = None
    for pre, suf in [((), ()), ((0,), ()), ((), (0,)), ((0,), (1,))]:
        u, v, p, q, su, sv, smooth = family(pre, suf)
        if q <= p:
            continue
        D0 = q - p
        for g in range(2, 7):
            for mask in product((0, 1), repeat=g):
                if min(mask) == max(mask):
                    continue
                w = tuple((x for e in mask for x in (u if e else v)))
                pp, qq, ss = data(w)
                D = qq - pp
                d = D // gcd(D, ss)
                zs = path(w, d, d * ss // D)
                require(zs[-1] == zs[0], 'exact obligation: zs[-1] == zs[0]')
                boundaries = zs[::len(u)]
                ys = []
                for z in boundaries:
                    num = D0 * z - d * sv
                    require(num % smooth == 0, 'exact obligation: num % smooth == 0')
                    y = num // smooth
                    require(0 <= y <= d, 'exact obligation: 0 <= y <= d')
                    ys.append(y)
                ks = []
                for i, e in enumerate(mask):
                    require((d * e - ys[i]) % q == 0, 'exact obligation: (d * e - ys[i]) % q == 0')
                    kk = (d * e - ys[i]) // q
                    require(ys[i + 1] == ys[i] + D0 * kk, 'exact obligation: ys[i + 1] == ys[i] + D0 * kk')
                    ks.append(kk)
                require(len(set(ys[:-1])) > 1, 'exact obligation: len(set(ys[:-1])) > 1')
                require(d >= p + q, 'exact obligation: d >= p + q')
                require(all((3 * 5 * z < 2 * pp * qq for z in zs[:-1])), 'exact obligation: all((3 * 5 * z < 2 * pp * qq for z in zs[:-1]))')
                slack = F(d, p + q)
                smallest_slack = slack if smallest_slack is None else min(smallest_slack, slack)
                checked += 1
    print('Mixed periodic controls survive at changed offsets:', checked, 'all d >= p+q > C; bits of minimum floor(d/(p+q))=', (smallest_slack.numerator // smallest_slack.denominator).bit_length(), flush=True)
    require(F(3 * 4 + 8, 4) == 5 and F(3 * 5 + 1, 4) == 4, 'exact obligation: F(3 * 4 + 8, 4) == 5 and F(3 * 5 + 1, 4) == 4')
    require(8 - 1 == 3 + 4, 'exact obligation: 8 - 1 == 3 + 4')
    print('Sharp common-multiplier control at normalized range P+Q: PASS', flush=True)

def check_boundary_rank(zs, block_start, count, prefix=(), suffix=(), d=C):
    u, v, p, q, su, sv, smooth = family(prefix, suffix)
    require(q > p and d < q, 'exact obligation: q > p and d < q')
    D0 = q - p
    selected = zs[block_start:block_start + (count + 1) * len(u):len(u)]
    require(len(selected) == count + 1, 'exact obligation: len(selected) == count + 1')
    ys = []
    for z in selected:
        num = D0 * z - d * sv
        require(num % smooth == 0, 'exact obligation: num % smooth == 0')
        ys.append(num // smooth)
    for i in range(count):
        c_num = q * ys[i + 1] - p * ys[i]
        require(c_num in (0, D0 * d), 'exact obligation: c_num in (0, D0 * d)')
        cc = c_num // D0
        require((cc - ys[i]) % q == 0, 'exact obligation: (cc - ys[i]) % q == 0')
        kk = (cc - ys[i]) // q
        require(ys[i + 1] == ys[i] + D0 * kk, 'exact obligation: ys[i + 1] == ys[i] + D0 * kk')
        if ys[i] < 0 or ys[i] > d:
            require(rank(ys[i + 1], d) < rank(ys[i], d), 'exact obligation: rank(ys[i + 1], d) < rank(ys[i], d)')
        else:
            require(ys[i + 1] == ys[i] == cc, 'exact obligation: ys[i + 1] == ys[i] == cc')
    return ys

def physical_fixture():
    raw = json.loads((OWNER / 'evidence/assets/induced_return_source.json').read_text())
    w = tuple(map(int, raw['future']))
    zs = path(w, C, int(raw['source']) // 5)
    require(w[4:8] == (0, 1, 1, 0), 'exact obligation: w[4:8] == (0, 1, 1, 0)')
    ys = check_boundary_rank(zs, 4, 2)
    require(all((y > C for y in ys)), 'exact obligation: all((y > C for y in ys))')
    window = (0,) + w
    lattice_tests = 0
    for i in range(len(w)):
        for l in range(min(3, len(w) - i - 1) + 1):
            for h in range(min(3, i + 1) + 1):
                pre = w[i:i + l]
                suf = window[1 + i - h:1 + i]
                _, _, pp, qq, suu, svv, content = family(pre, suf)
                require(((qq - pp) * zs[i] - C * svv) % content == 0, 'exact obligation: ((qq - pp) * zs[i] - C * svv) % content == 0')
                lattice_tests += 1
    print('Finite-source smooth lattice from both common contexts:', lattice_tests, 'exact checks (no cyclic closing assumption)', flush=True)
    qualified = []
    same_least = []
    for i in (4, 6, 8):
        rho, mod = complete_context(window, 1 + i, zs[i])
        require((zs[i] - rho) % mod == 0, 'exact obligation: (zs[i] - rho) % mod == 0')
        qualified.append(5 * zs[i] < mod)
        same_least.append(zs[i] == rho)
    print('7603-bit source, blocks 01|10 at positions 4..8: strict paid rank; full-context fifth bounds=', qualified, 'least=', same_least, flush=True)
    _, _, p, q, su, sv, smooth = family((), ())
    y8 = ((q - p) * zs[8] - C * sv) // smooth
    num10 = (q - p) * zs[10] - C * sv
    require(num10 % smooth == 0, 'exact obligation: num10 % smooth == 0')
    y10 = num10 // smooth
    require(y10 > y8 > C, 'exact obligation: y10 > y8 > C')
    for i in (8, 10):
        rho, mod = complete_context(window, 1 + i, zs[i])
        require(zs[i] == rho and 5 * zs[i] < mod, 'exact obligation: zs[i] == rho and 5 * zs[i] < mod')
    print('Same actual source, complete qualified contexts at 8 and 10: the outside-family 11 block strictly INCREASES this rank', flush=True)
    returns = ((1,) * 4 + (0,), (1,) * 2 + (0,), (1,) * 5 + (0, 0))
    multipliers = [F(data(v)[0], data(v)[1]) for v in returns]
    require(len(set(multipliers)) == 3, 'exact obligation: len(set(multipliers)) == 3')
    print('Full low-return multipliers remain distinct: B^4 A, B^2 A, B^5 A^2', flush=True)

def actual_finite_mixed_source():
    core = (1, 0) + (0, 1) + (1, 0) + (0, 1)
    found = None
    for pad in product((0, 1), repeat=4):
        window = core + pad
        z, M = ctx.rho(window, 2)
        if not 0 < 5 * z < M:
            continue
        zs = path(window[2:], C, z)
        rows = []
        for step in (0, 2, 4, 6):
            rho, mod = complete_context(window, 2 + step, zs[step])
            require((zs[step] - rho) % mod == 0, 'exact obligation: (zs[step] - rho) % mod == 0')
            rows.append((zs[step] == rho, 5 * zs[step] < mod))
        if not all((r == (True, True) for r in rows)):
            continue
        ys = check_boundary_rank(zs, 0, 3)
        physical_u, rem = divmod((5 * z >> 17) - N_SOURCE, 3 ** 82)
        require(rem == 0 and physical_u > 0 and (physical_u % 243 == 2) and (physical_u % 5 == 0), 'exact obligation: rem == 0 and physical_u > 0 and (physical_u % 243 == 2) and (physical_u % 5 == 0)')
        primitive = C // gcd(C, z)
        require(C % primitive == 0, 'exact obligation: C % primitive == 0')
        require(z % (C // primitive) == 0, 'exact obligation: z % (C // primitive) == 0')
        found = dict(window=''.join(map(str, window)), start=2, source=str(z), primitive_offset=str(primitive), scale=str(C // primitive), source_bits=z.bit_length(), rank_bits=[rank(y, C).bit_length() for y in ys], endpoint_bounds=rows)
        require(window[6:9] == (0, 1, 0), 'exact obligation: window[6:9] == (0, 1, 0)')
        current = zs[4]
        _, _, p2, q2, su2, sv2, M2 = family((), ())
        _, _, p3, q3, su3, sv3, M3 = family((0,), ())
        old_num = (q2 - p2) * current - C * sv2
        new_num = (q3 - p3) * current - C * sv3
        require(old_num % M2 == new_num % M3 == 0, 'exact obligation: old_num % M2 == new_num % M3 == 0')
        old_y, new_y = (old_num // M2, new_num // M3)
        require(new_y > old_y > C, 'exact obligation: new_y > old_y > C')
        require(M2 * M3 * (new_y - old_y) == ((q3 - p3) * M2 - (q2 - p2) * M3) * current - C * (sv3 * M2 - sv2 * M3), 'exact obligation: M2 * M3 * (new_y - old_y) == ((q3 - p3) * M2 - (q2 - p2) * M3) * current - C * (sv3 * M2 - sv2 * M3)')
        check_boundary_rank(zs, 4, 1, prefix=(0,))
        end_rho, end_mod = complete_context(window, 9, zs[7])
        require(zs[7] == end_rho and 5 * zs[7] < end_mod, 'exact obligation: zs[7] == end_rho and 5 * zs[7] < end_mod')
        found['normalization_switch_increases_rank'] = True
        break
    require(found is not None, 'exact obligation: found is not None')
    require(found['primitive_offset'] == str(C) and found['scale'] == '1', "exact obligation: found['primitive_offset'] == str(C) and found['scale'] == '1'")
    retained = json.loads((OWNER / 'evidence/assets/paid_finite_source.json').read_text())
    require(json.loads(json.dumps(found)) == retained, 'exact obligation: json.loads(json.dumps(found)) == retained')
    print('Actual-C finite mixed source:', {k: v for k, v in found.items() if k != 'source'}, flush=True)

def retained_rays():
    from util.source_lifetimes import check_all
    try:
        replay = check_all()
    finally:
        ctx.C = C
    rays = checks = 0
    for row in replay['finite_primitive_lifetimes']:
        j = row['radius']
        for ray in row['examples']:
            if 'period' in ray:
                continue
            rays += 1
            d, z = (int(ray['primitive_offset']), int(ray['primitive_source']))
            require(C < d < b - a, 'exact obligation: C < d < b - a')
            w = tuple(map(int, ray['word']))[j:]
            zs = path(w, d, z)
            for i in range(len(w) - 2):
                if w[i:i + 2] in ((0, 1), (1, 0)):
                    check_boundary_rank(zs, i, 1, d=d)
                    checks += 1
    require(rays == 24, 'exact obligation: rays == 24')
    print('Retained transient rays:', rays, '; eligible local rank checks:', checks, '; native persistent checks:', sum((r['ray_checks'] for r in replay['native_controls'])), flush=True)

def check_all():
    two_run_gcd()
    cycle_controls()
    physical_fixture()
    actual_finite_mixed_source()
    retained_rays()

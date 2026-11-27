"""Exact complete source checks. Run from root, one job under the 4 GiB wrapper.

No finite row family is an infinite H1 realization. Float logs display only;
integer inequalities and Fractions decide the assertions and selected optima.
"""
import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
E = ROOT / Path('wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence')
sys.path.insert(0, str(E))
sys.path.insert(0, str(E / 'util'))
import main as M
from support import pc, require
from norm_lifts import outside, norm
from subset_consumer import norm_ratio
import all_paths

sys.set_int_max_str_digits(0)
ALPHA = math.log2(3)
DELTA = 1 - 3*ALPHA/5


def lg(x):
    if isinstance(x, F):
        return math.log2(x.numerator) - math.log2(x.denominator)
    return math.log2(int(x))


def data(rows, q=3, sign=1):
    p = sum(r['D'] for r in rows)
    P = p
    source = q**p * int(rows[0]['u'])
    K = 0
    ts, bs, ps = [], [], []
    for r in rows:
        require(q**r['D']*int(r['u'])+sign*int(r['C']) == int(r['v']) << r['k'], 'complete row')
        if q == 5:
            require((int(r['u']) << r['depth']) % 3 == 1, 'five source chart')
            require((int(r['v']) << r['next_depth']) % 3 == 1, 'five endpoint chart')
        p -= r['D']
        bs.append(K)
        ps.append(p)
        ts.append(int(r['C']) * (1 << K) * q**p)
        K += r['k']
    end = int(rows[-1]['v']) << K
    require(source+sign*sum(ts) == end, 'one original source')
    return source, ts, bs, ps, end, K, P


def group_checks(rows, q, sign):
    source, ts, bs, ps, end, K, P = data(rows, q, sign)
    n = len(rows)
    sums = [0] * (1 << n)
    min_slack = None
    uncorrected_failures = []
    for mask in range(1, 1 << n):
        bit = mask & -mask
        first = bit.bit_length()-1
        last = mask.bit_length()-1
        sums[mask] = sums[mask ^ bit] + ts[first]
        CG = outside(sums[mask], q)
        aq = vq(sums[mask], q)
        last_phase = ps[last]+vq(int(rows[last]['C']), q)
        require(sums[mask] == (CG << bs[first]) * q**aq, 'exact end valuations')
        floor = outside(int(rows[last]['C']), q) << (bs[last]-bs[first])
        refund = max(0, aq-last_phase)
        require(CG*q**refund >= floor, 'PPLB with charged q-valuation')
        if CG < floor:
            uncorrected_failures.append(dict(mask=mask, CG=str(CG), uncorrected_floor=str(floor),
                                             q_refund=refund))
        if first != last:
            slack = F(CG, floor)
            min_slack = slack if min_slack is None else min(min_slack, slack)
    # This local certificate implies the PPLB along every ordered partition;
    # the optimizer separately visits all edges, not all full ordered paths.
    return {'groups': (1 << n)-1, 'min_nonsingleton_slack_bits': lg(min_slack) if min_slack else None,
            'uncorrected_failures': uncorrected_failures}


def path_summary(rows, blocks, q=3, sign=1):
    source, ts, bs, ps, end, K, P = data(rows, q, sign)
    s = source
    exact_ratio = F(1)
    hp = 1
    Fpath = 1
    lower = F(1)
    bank_term = F(1)
    refund = 1
    row_floor = F(1)
    edge_valuation_refund = 0
    group_valuation_refund = 0
    require(outside(math.gcd(source, *ts), q) == 1, 'primitive outside original row')
    original_valuation = vq(end, q)-min(vq(source, q), *(vq(t, q) for t in ts))
    for e, block in enumerate(blocks):
        t = sum(ts[i] for i in block)
        z = s+sign*t
        require(z > 0, 'positive source subtotal')
        g = math.gcd(outside(s, q), outside(t, q))
        edge_valuation_refund += vq(z, q)-min(vq(s, q), vq(t, q))
        last = max(block)
        group_valuation_refund += max(0, vq(t, q)-ps[last]-vq(int(rows[last]['C']), q))
        U = outside(s if sign == 1 else z, q)
        CG = outside(t, q)
        Fpath *= (U//g)*(CG//g)
        edge = norm([s, sign*t, -z], q)
        hp *= max(abs(int(x)) for x in edge['coordinates'])
        exact_ratio *= norm_ratio([s, sign*t, -z], q)
        refund *= g*g
        if e:
            bank_term *= outside(s, q)
        for i in block:
            if i != max(block):
                row_floor *= F(1 << rows[i]['k'], outside(int(rows[i]['C']), q))
        s = z
    base = outside(int(rows[0]['u']) if sign == 1 else int(rows[-1]['v']), q)
    Cproduct = math.prod(outside(int(r['C']), q) for r in rows)
    correction = original_valuation-edge_valuation_refund
    D = F(Fpath, base*Cproduct)*F(q)**correction
    lower = bank_term*row_floor/refund*F(q)**(correction-group_valuation_refund)
    require(D >= lower, 'full PPLB with every refund retained')
    numerator = ((1 << K)*q**edge_valuation_refund) if sign == 1 else q**(vq(source, q)-vq(end, q)+edge_valuation_refund)
    require(exact_ratio == F(numerator, Fpath), 'signed complete norm cost telescope')
    require(D == norm_ratio([source]+[sign*t for t in ts]+[-end], q)/exact_ratio,
            'original versus selected full norm')
    if sign == 1:
        require(hp >= 1 << K, 'positive height lower bound')
    return dict(D=lg(D), lower=lg(lower), slack=lg(D/lower), S=lg(hp),
                refund=lg(refund), height_product=str(hp), D_factor=str(D))


def strict_normalization(rows, q):
    ans = []
    for r in rows:
        a, b = vq(int(r['u']), q), vq(int(r['v']), q)
        require(vq(int(r['C']), q) == b and r['D']+a-b > 0,
                'strict normalization requires a proved phase condition')
        ans.append(dict(r, u=int(r['u'])//q**a, v=int(r['v'])//q**b,
                        C=int(r['C'])//q**b, D=r['D']+a-b))
    return ans


def vq(x, q):
    ans = 0
    while x % q == 0:
        x //= q
        ans += 1
    return ans


def route_summary(rows, q=3, sign=1):
    n = len(rows)
    K = sum(r['k'] for r in rows)
    # Refunds for every CONTIGUOUS anchor block, including nonlocal ends.
    refunds = []
    for a in range(n):
        cc = 0
        clock = 0
        for b in range(a, n):
            r = rows[b]
            cc = q**r['D']*cc+int(r['C'])*(1 << clock)
            clock += r['k']
            g = math.gcd(outside(int(rows[a]['u']), q), outside(cc, q))
            require(outside(int(rows[b]['v']), q) % g == 0, 'refund divides both banks')
            refunds.append((g, a, b))
    largest = max(refunds)
    banks = sum(lg(outside(int(r['u']), q)) for r in rows[1:])
    return dict(K=K, delta_K=DELTA*K, interior_bank_sum=banks,
                bank_sum_per_K=banks/K, max_interval_refund_bits=lg(largest[0]),
                max_interval_refund_block=largest[1:], last_clock_fraction=rows[-1]['k']/K,
                prefix_last_fractions=[rows[j]['k']/sum(r['k'] for r in rows[:j+1]) for j in range(n)])


def paths():
    fixtures = {f['name']: f['path'] for f in pc.original_fixtures()}
    cases = [('deep12', fixtures['deep'][:12], 3, 1), ('stair14', M.stairs(14), 3, 1),
             ('crt', fixtures['crt'], 3, 1)]
    for q, sign in ((3, -1), (5, 1)):
        cases.append((f'control_stair_{q}_{sign}', M.stairs(8, q=q, sign=sign), q, sign))
    for q, sign, d, g in ((3, -1, 2, 1), (5, 1, 2, 3)):
        cases.append((f'cycle_{q}_{sign}', M.cycle_rows(q, sign, d, g, 8), q, sign))
    out = []
    for name, rows, q, sign in cases:
        groups = group_checks(rows, q, sign)
        normalized = rows if all(math.gcd(int(r['C']), 2*q) == 1 for r in rows) else strict_normalization(rows, q)
        opt = all_paths.optimize(name, normalized, q, sign)
        selected = path_summary(rows, opt['blocks'], q, sign)
        seq = path_summary(rows, [[i] for i in range(len(rows))], q, sign)
        gs = [math.gcd(outside(int(r['u']), q), outside(int(r['C']), q)) for r in rows]
        source, ts, bs, ps, end, K, P = data(rows, q, sign)
        orig_q = vq(end, q)-min(vq(source, q), *(vq(t, q) for t in ts))
        e_q = sum(vq(int(r['v']), q)-min(r['D']+vq(int(r['u']), q), vq(int(r['C']), q)) for r in rows)
        exact_seq = F(math.prod(outside(int(r['u']), q) for r in rows[1:]), math.prod(g*g for g in gs))*F(q)**(orig_q-e_q)
        require(F(seq['D_factor']) == exact_seq, 'exact S8 sequential identity')
        rec = dict(name=name, q=q, sign=sign, groups=groups, selected=selected,
                   seq=seq, blocks=opt['blocks'], routes=route_summary(rows, q, sign),
                   edges=opt['exact_comparisons']+opt['exact_rejections'])
        out.append(rec)
        (HERE/'ledger_paths_partial.json').write_text(json.dumps(out, indent=2))
        print(name, 'D', selected['D'], 'PPLB', selected['lower'], 'refund', selected['refund'], flush=True)
    for name, rows in [('deep19', fixtures['deep']), ('stair16', M.stairs(16))]:
        # Exact full direct/sequential and every contiguous block; no claim of
        # a newly enumerated all-partition optimum on these larger domains.
        out.append(dict(name=name, direct=path_summary(rows, [list(range(len(rows)))]),
                        seq=path_summary(rows, [[i] for i in range(len(rows))]),
                        routes=route_summary(rows)))
    collision = pc.rows_for_depths([2, 2, 5], [1, 6])
    out.append(dict(name='actual_phase_collision', rows=collision,
                    groups=group_checks(collision, 3, 1),
                    direct=path_summary(collision, [[0, 1]]),
                    seq=path_summary(collision, [[0], [1]])))
    return out


def smooth_counterexamples():
    ans = []
    for m in (4, 12, 40, 100):
        modulus = 1 << (m+3)
        u = pow(207, -1, modulus)
        v = (9*u+1)//8
        x, z = 9*u, 8*v
        residual = z-24*x
        require(v % 2 and 9*u+1 == 8*v, 'actual two-odd one-even row')
        gain = pc.v2(residual)-pc.v2(z)
        require(gain >= m, 'fixed smooth multiplier, arbitrary binary gain')
        require(v != u and outside(v, 3) != outside(u, 3), 'distinct nonsmooth bank ratio')
        # Complete four-term repair retains original toll and opposite source correction.
        full = norm([24*x, 1, -23*x, -z], 3)
        old = norm([x, 1, -z], 3)
        ans.append(dict(m=m, u=str(u), v=str(v), x=str(x), z=str(z), residual=str(residual),
                        binary_gain=gain, old=old, fully_charged=full))
    return ans


def source_split(rows, q=3, sign=1, weighted=False):
    """Split the source of the primitive direct relation, retaining both pieces.

    A=q^p U, B, -C is primitive. Replace A by q^p*s and q^p*(U-s),
    s=w*2^a*q^b. Enumerate a+log2(q)*b<=40 exactly as 2^a*q^b<=2^40.
    The global gcd stays one since gcd(B,C)=1. Every output is checked by
    full coordinates for the best witness. w is signed; w=0 is omitted.
    """
    source, ts, bs, ps, end, K, P = data(rows, q, sign)
    coords = [source, sign*sum(ts), -end]
    g = math.gcd(*coords)
    x, y, nz = [a//g for a in coords]
    U = outside(x, q)
    smooth = x//U
    require(math.gcd(y, nz) == 1, 'primitive complementary coordinates')
    oldH = max(abs(x), abs(y), abs(nz))
    best_ratio = F(0)
    best = None
    count = 0
    wlimit = 4096 if weighted else 1
    # Source odd, with no outside factors in smooth. All signs and clocks kept.
    bases = []
    for b in range(1 + int(40/math.log2(q))):
        qb = q**b
        a = 0
        while qb << a <= 1 << 40:
            bases.append((a, b, qb << a))
            a += 1
    for a, b, base in bases:
        # Enumerate the whole declared box; no floating bound prunes it.
        for w in range(-wlimit, wlimit+1):
            if not w:
                continue
            s = w*base
            if s == U or smooth*s in (-y, -nz):
                continue
            count += 1
            urem = U-s
            W = outside(s, q)*outside(urem, q)
            H = max(abs(smooth*s), abs(smooth*urem), abs(y), abs(nz))
            ratio = F(H*U, oldH*W)
            if ratio > best_ratio:
                best_ratio = ratio
                best = dict(a=a, b=b, w=w, s=str(s), U=str(U), remainder=str(urem),
                            outside_w=str(outside(w, q)), outside_remainder=str(outside(urem, q)),
                            gain=lg(ratio), height=lg(H), ratio=str(ratio),
                            coords=[str(smooth*s), str(smooth*urem), str(y), str(nz)])
    require(best is not None, 'nonempty signed split domain')
    new = norm(list(map(int, best['coords'])), q)
    old = norm(coords, q)
    retained = list(map(int, best['coords']))
    require(all(retained[i]+retained[j] for i in range(4) for j in range(i+1, 4)),
            'no zero proper subsum in the retained four-term relation')
    require(new['gcd'] == '1', 'complete gcd paid')
    require(norm_ratio(list(map(int, best['coords'])), q)/norm_ratio(coords, q) == best_ratio,
            'same complete norm, exact selected optimum')
    return dict(K=K, candidates=count, smooth_bases=len(bases), old=old, best=best,
                new=new, new_D=old['Phi']-new['Phi'])


def signed():
    fixtures = {f['name']: f['path'] for f in pc.original_fixtures()}
    out = {'counterexamples': smooth_counterexamples(), 'tests': []}
    for name, rows, q, sign in [('deep_one', fixtures['deep'][:1], 3, 1),
                               ('crt_one', fixtures['crt'][:1], 3, 1),
                               ('stair_one', M.stairs(8)[:1], 3, 1),
                               ('negative_one', M.stairs(8, q=3, sign=-1)[:1], 3, -1),
                               ('five_one', M.stairs(8, q=5)[:1], 5, 1)]:
        smooth = source_split(rows, q, sign)
        # Full w-domain on the small hard stair checkpoint and its controls;
        # large deep/CRT start with the smooth first test.
        wide = source_split(rows, q, sign, weighted=True) if 'deep' not in name and 'crt' not in name else None
        out['tests'].append(dict(name=name, q=q, sign=sign, smooth=smooth, wide=wide))
        print(name, 'smooth gain', smooth['best']['gain'], 'wide gain', wide['best']['gain'] if wide else None, flush=True)
    return out


def repairs():
    fixtures = {f['name']: f['path'] for f in pc.original_fixtures()}
    full = []
    for name, rows in [('deep12', fixtures['deep'][:12]), ('crt', fixtures['crt']),
                       ('stair14', M.stairs(14))]:
        split = source_split(rows, weighted=name == 'stair14')
        source, ts, bs, ps, end, K, P = data(rows)
        original = norm([source]+ts+[-end], 3)
        defect = original['Phi']-split['new']['Phi']
        exact_defect = norm_ratio([source]+ts+[-end], 3)/norm_ratio(list(map(int, split['best']['coords'])), 3)
        # delta<1/20 follows from 3^12>2^19. All three failures are exact.
        require(3**12 > 1 << 19, 'delta below 1/20')
        require(exact_defect.numerator**20 > (exact_defect.denominator**20) << K,
                'tested full source split misses even the larger K/20 allowance')
        full.append(dict(name=name, split=split, full_D=defect, delta_K=DELTA*K,
                         full_D_factor=str(exact_defect)))
        print('full split', name, 'gain', split['best']['gain'], 'full D', defect, flush=True)
    collisions = []
    for d in (2, 4, 6, 8):
        gap = 2*3**(d-1)
        end_depth = 2*gap//3+d
        rows = pc.rows_for_depths([d, d, end_depth], [1, gap])
        groups = group_checks(rows, 3, 1)
        require(groups['uncorrected_failures'], 'phase collision at arbitrarily high prescribed depth')
        # The local clearances grow with d; finite samples are not one H1 seed.
        require(3*end_depth-2*gap == 3*d, 'growing exit clearance')
        require(3*end_depth <= 5*d+2*gap, 'pd score order')
        rec = dict(d=d, gap=gap, end_depth=end_depth, rows=rows, groups=groups,
                   direct=path_summary(rows, [[0, 1]]), seq=path_summary(rows, [[0], [1]]))
        if d <= 4:
            x = (int(rows[0]['u']) << d)-1
            seed = x
            scores = []
            while x != 1 and len(scores) < 100000:
                scores.append(3*pc.v2(x+1)-2*len(scores))
                x = (3*x+1)//2 if x%2 else x//2
            require(x == 1, 'control actually terminates')
            scores.append(3-2*len(scores))
            anchors = [0, d+1, 2*d+1+gap]
            pd = [scores[c] >= max(scores[c:]) for c in anchors]
            require(all(pd), 'global pd through the full terminating tail')
            rec.update(seed=seed, steps=len(scores)-1, anchors=anchors, globally_pd=pd)
        collisions.append(rec)
    # A later unit toll erases the terminal valuation refund. The intermediate
    # refund therefore survives in D_seq, contradicting the unrestricted S8.
    rows = pc.rows_for_depths([2, 2, 5, 5], [1, 6, 1])
    seq = path_summary(rows, [[0], [1], [2]])
    naive = F(math.prod(outside(int(r['u']), 3) for r in rows[1:]),
              math.prod(math.gcd(outside(int(r['u']), 3), outside(int(r['C']), 3))**2 for r in rows))
    require(F(seq['D_factor']) == naive/3, 'omitted ternary refund in the unrestricted S8 identity')
    audits = []
    for q, sign, ds, gs in [(3, 1, [2,2,5,5], [1,6,1]),
                            (3, -1, [2,2,5,5], [1,6,1]),
                            (5, 1, [2,2,14,14], [1,20,1])]:
        audit_rows = pc.rows_for_depths(ds, gs, q=q, sign=sign)
        count = 0
        def visit(left, blocks):
            nonlocal count
            if not left:
                path_summary(audit_rows, blocks, q, sign)
                count += 1
                return
            block = left
            while block:
                visit(left ^ block, blocks+[[i for i in range(3) if block >> i & 1]])
                block = (block-1) & left
        visit(7, [])
        require(count == 13, 'all ordered partitions of three tolls')
        audits.append(dict(q=q, sign=sign, rows=audit_rows, paths=count))
    return dict(full_splits=full, collisions=collisions, full_norm_audits=audits,
                sequential_counterexample=dict(rows=rows, actual=seq, uncorrected_factor=str(naive)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('section', choices=['paths', 'signed', 'repairs'])
    args = parser.parse_args()
    start = time.monotonic()
    result = globals()[args.section]()
    require(F(9*(7-7), 4096) == 0, 'Delta(7)=0')
    target = HERE / ('ledger_'+args.section+'.json')
    target.write_text(json.dumps(result, indent=2))
    print('PASS', args.section, 'seconds', time.monotonic()-start, flush=True)

"""Re-run exact packet, source-lattice and actual-word counterexamples.

These finite controls do not certify an infinite-history supplier. The
universal height account and the asymptotic consumer are written proofs.
"""
from __future__ import annotations

import json
import math
import sys
import traceback
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import accounts as ac
import common as co
import endpoints as ep
import packets as dp


def root_checks(edges, ts, ns):
    total = set(range(len(ts)))
    best_root = best_lift = None
    for mask in range(1, (1 << len(ts)) - 1, 2):
        source = {i for i in total if mask >> i & 1}
        a = sum(ts[i] for i in source)
        b = sum(ts) - a
        z = co.node(a, b)
        beta, alpha, go = co.ex.v(z['g'], 2), co.ex.v(a, 3), co.ex.out(z['g'])
        primitive = (1 << beta) * z['q']
        raw = (1 << beta) * co.ex.out(a) * co.ex.out(b)
        p = min(total - source) - 1
        mp = edges[p - 1]['m2'] if p else edges[0]['m']
        co.require(co.ex.out(sum(ts)) % go == 0, 'complete root content divides final bank')
        co.require(raw == primitive * go**2, 'complete root primitive correction')
        co.require(primitive * co.ex.out(sum(ts)) * 3**alpha >= ts[0], 'complete root source position')
        co.require(raw * 3**max(e['D'] for e in edges) >= ts[0], 'complete root raw cover')
        co.require(beta == ns[p], 'root first omitted clock')
        cost, steps = ac.lift(ts, source)
        co.require(cost <= primitive * mp * edges[0]['C'], 'joining bank paid in lift')
        ac.audit_path(ts, steps)
        best_root = primitive if best_root is None else min(best_root, primitive)
        best_lift = cost if best_lift is None else min(best_lift, cost)
    return dict(minimum_root_price=str(best_root), minimum_displayed_lift=str(best_lift))


def normal_forms(rows):
    result = {}
    for name, expected in [('chronology_379', (536339471, 7836441415)),
                           ('prefix_first_4099', (2601659362169, 5197043556925))]:
        _, edges = rows[name]
        co.require(all(e['D'] >= 2 and e['K'] >= 2 and e['C']**1000 <= 2**(951*e['K'])
                       for e in edges), 'actual normal-form control meets stated floor')
        ts, ns = co.leaves(edges)
        exact, steps = dp.subsets(ts)
        ac.audit_path(ts, steps)
        if name == 'chronology_379':
            restricted, restricted_steps = dp.chronological(ts)
            ac.audit_path(ts, restricted_steps)
            co.require([dp.chronological(ts[:i+1])[0] for i in range(1,len(ts))]
                       ==[95,35815,14963735,7836441415], 'displayed chronological recurrence values')
        else:
            prefix = [1] + [dp.subsets(ts[:p+1])[0] for p in range(1, len(ts))]
            prices = []
            for mask in range(1, (1 << len(ts)) - 1, 2):
                p = next(i for i in range(1, len(ts)) if not mask >> i & 1) - 1
                a = sum(t for i, t in enumerate(ts) if mask >> i & 1)
                prices.append(prefix[p] * co.node(a, sum(ts)-a)['q'])
            restricted = min(prices)
        co.require((exact, restricted) == expected and exact < restricted, 'exact normal-form refutation')
        result[name] = dict(N=ns[-1], all_tree_product=str(exact), restricted_product=str(restricted), steps=steps)
    _, edges = rows['content_27']
    ts, _ = co.leaves(edges)
    steps = [ac.step(ts,{0},{3,4}), ac.step(ts,{0,3,4},{1,2}), ac.step(ts,{0,1,2,3,4},{5})]
    audit = ac.audit_path(ts,steps)
    z = co.node(ts[0]+ts[3]+ts[4],ts[1]+ts[2])
    co.require((z['g'],z['h'],z['q'],z['kappa'])==(3**4*11,2**20,109415525,20), 'fresh intermediate content witness')
    co.require(all(co.ex.out(t)%11 for t in ts) and co.ex.out(sum(ts))%11, 'content absent from all original coefficients and final bank')
    co.require(math.prod(int(r['Q']) for r in steps if r['kappa'])==6017853875, 'complete content witness price')
    result['content_27'] = audit
    return result


def height_controls():
    for ts in ([27,1], [81,27,36,48,64]):
        ac.audit_path(ts,[ac.step(ts,set(range(i)),{i}) for i in range(1,len(ts))])
    a, genuine_height, q = 81, 1, 1
    for b in (-9,-8):
        g=math.gcd(a,b)
        genuine_height*=max(abs(a//g),abs(b//g))
        q*=co.ex.out(a//g)*co.ex.out(b//g)
        a+=b
    co.require((a,genuine_height,q)==(64,81,1) and genuine_height>a*q, 'signed point norm defeats positive sum bound')
    def outside_five(n):
        for p in (2,5):
            while n%p==0:
                n//=p
        return n
    a, height, q = 625, 1, 1
    for b in (175,224):
        g=math.gcd(a,b)
        height*=(a+b)//g
        q*=outside_five(a//g)*outside_five(b//g)
        a+=b
    co.require((a,height,q)==(1024,1024,49), 'native positive multiplier-five account')
    co.require(3**60 < 2**99 < 5**60, 'ternary-positive closing coefficient')


def main():
    evidence_parser(__doc__).parse_args()
    verdict=Checker(quiet=True)
    try:
        records=co.records()
        rows={name:(x,edges) for name,x,edges in records}
        co.require(len(rows)==10, 'ten fixed ordinary integer histories')
        weighted_price=dp.price
        dp.price=dp.outside_price
        result=[]
        for name, x, edges in records[:6]:
            ts, ns = co.leaves(edges)
            cost, steps=dp.chronological(ts)
            full=ac.audit_path(ts,steps)
            co.require(cost==math.prod(int(s['Q']) for s in steps if s['kappa']), 'chronological reconstruction')
            short=edges[:8]; small, clocks=co.leaves(short)
            optimum, optimal_steps=dp.subsets(small)
            co.require(optimum==math.prod(int(s['Q']) for s in optimal_steps if s['kappa']), 'all-subset optimum reconstruction')
            local=ac.finite_audit(small)
            co.require(local['active_transitions']==(3**len(short)-1)//2, 'all active source-subset transitions covered')
            root=root_checks(short,small,clocks)
            p2=ep.window_hyperplanes(edges); p3=ep.four_coordinate_hyperplanes(edges)
            co.require(not p2['four_point_hits'] and not p3['four_point_hits'] and not p3['rank_two_triples'], 'declared fixed-window small-plane controls')
            dp.price=weighted_price
            weighted_full, wf_steps=dp.chronological(ts)
            weighted_small, ws_steps=dp.subsets(small)
            co.require(weighted_full==math.prod(int(s['H'])*int(s['Q'])**100 for s in wf_steps if s['kappa'])
                       and weighted_small==math.prod(int(s['H'])*int(s['Q'])**100 for s in ws_steps if s['kappa']),
                       'exact weighted height and outside-cost optima')
            weighted=dict(full=ac.audit_path(ts,wf_steps),small=ac.audit_path(small,ws_steps),
                          full_steps=wf_steps,small_steps=ws_steps)
            dp.price=dp.outside_price
            result.append(dict(name=name, source_x=str(x), full_chronological=full,
                               all_packet_optimum=str(optimum), optimal_steps=optimal_steps,
                               small_height=ac.audit_path(small,optimal_steps), local=local,
                               root=root, halving=dp.halving_height(edges), p2=p2,p3=p3,weighted=weighted))
        toll=ep.toll_removal_test(rows['source_2^25_minus_1'][1])
        co.require(toll['toll']==toll['common_gcd'], 'whole intervening toll removed by full gcd')
        report=dict(histories=result,normal_forms=normal_forms(rows),source_lattice=ep.source_lattice_test(),
                    toll_cancellation=toll,native_controls=ep.native_controls())
        height_controls()
        co.OUT.mkdir(exist_ok=True)
        (co.OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
        verdict.check('all exact obligations passed', co.checker.passed)
        print('Exact obligations:',co.checks_performed)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution',False)
    return verdict.finish()


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())

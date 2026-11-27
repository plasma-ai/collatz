"""Exact first-test replay, with full history freshness and actual difference support.

Complete banks are rebuilt, never loaded from stored counts. Runtime about
20--40 seconds. All generated output is disposable; the finite scope is stated by the owner.
"""

from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV = ROOT / 'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0, str(EV / 'util'))
import support_bank as sb
from arithmetic_checks import core, need, pair

DATA = json.loads((EV / 'assets/pigeonhole_joint.json').read_text())
N = DATA['source']
HIST = sb.history(N, 149)
Q0 = F(DATA['path'][0]['q_in'])
Q1 = F(DATA['path'][0]['q_out'])
U0 = core(Q0.numerator)
TRI0 = sb.triple_key(Q1 / Q0)
need(Q1 == F(DATA['path'][1]['q_in']), 'fixed incoming')
need(len({z['x'] for z in HIST[:149]}) == 149, 'nonzero differences')


def row(q):
    return q.denominator, q.numerator - N*q.denominator


def remove_supported(rem, dividend):
    while (g := gcd(rem, dividend)) > 1:
        rem //= g
    return rem


def cover(q, t, wide=False):
    """Prime support, allowing any exponent, certified by actual dividends."""
    rem = core(q.numerator)
    out = []
    old = rem
    rem = remove_supported(rem, U0)
    if old != rem:
        out.append(dict(kind='initial', factor=old//rem, dividend=U0))
    if wide:
        for j in range(1, t+1):
            for i in range(j):
                dividend = abs(HIST[j]['x']-HIST[i]['x'])
                old = rem
                rem = remove_supported(rem, dividend)
                if old != rem:
                    out.append(dict(kind='pair', i=i, j=j,
                                    factor=old//rem, dividend=dividend))
                if rem == 1:
                    return out
    else:
        for p in range(5, t+1):
            if any(p % d == 0 for d in range(2, isqrt(p)+1)):
                continue
            if rem % p:
                continue
            residues = {}
            for j in range(t+1):
                r = HIST[j]['x'] % p
                if r in residues:
                    i = residues[r]
                    dividend = abs(HIST[j]['x']-HIST[i]['x'])
                    need(dividend > 0 and dividend % p == 0, 'actual support')
                    old = rem
                    while rem % p == 0:
                        rem //= p
                    out.append(dict(kind='pair', i=i, j=j, prime=p,
                                    factor=old//rem, dividend=dividend))
                    break
                residues[r] = j
            else:
                raise AssertionError('pigeonhole witness missing')
    return out if rem == 1 else None


def checked(e, t, q, deadline):
    qq = e['q']
    z = pair(HIST[t], row(q), row(qq))
    need(z and z['paid'] and z['prototype'] and z['subquarter'], 'complete edge')
    need(cuts[deadline].body(qq), 'terminal transport')
    R0, S0 = core((qq/q).numerator), core((qq/q).denominator)
    U, V = core(q.numerator), core(q.denominator)
    need(U % S0 == 0 and S0 > 1, 'same incoming divisor')
    g = gcd(V, R0)
    need(core(qq.numerator) == U*R0//(S0*g), 'numerator law')
    need(core(qq.denominator) == V//g, 'denominator law')
    return dict(t=t, q_in=str(q), q_out=str(qq), original_out=row(qq),
                R0=R0, S0=S0, leading_in=z['a'], leading_out=z['c'],
                J_over_X=str(z['J']/HIST[t]['x']), terminal=deadline)


start = time.monotonic()
cuts, idx = sb.build([104, 109, 112, 118], HIST)
need(sb.Cut(HIST[71]).body(Q0), 'unchanged initial payment')
plant = pair(HIST[71], row(Q0), row(Q1))
need(plant and plant['paid'] and plant['prototype'] and plant['subquarter'], 'fixed planting')
need(cuts[104].body(Q1), 'initial transport')
need(cover(Q1, 71, False) is not None, 'initial planting actual support')
print('banks rebuilt', round(time.monotonic()-start, 2), flush=True)

first = sb.outgoing(cuts[104], Q1, idx[104], ('exchange',))
results = {}
for wide in (False, True):
    records, local_records = [], []
    first_paid = [e for e in first if cuts[109].body(e['q'])]
    first_supported = [e for e in first_paid if cover(e['q'], 104, wide) is not None]
    for e in first_paid:
        for g in sb.outgoing(cuts[109], e['q'], idx[109], ('exchange',)):
            if not cuts[112].body(g['q']):
                continue
            qs = [Q0, Q1, e['q'], g['q']]
            tris = [TRI0, sb.triple_key(e['ratio']), sb.triple_key(g['ratio'])]
            if g['q'] in (Q1, e['q']) or tris[-1] == tris[-2]:
                continue
            covers = [cover(e['q'], 104, wide), cover(g['q'], 109, wide)]
            if any(c is None for c in covers):
                continue
            rec = dict(edges=[checked(e, 104, Q1, 109), checked(g, 109, e['q'], 112)],
                       covers=covers, full_fresh=len(set(qs)) == 4 and len(set(tris)) == 3)
            local_records.append(rec)
            if rec['full_fresh']:
                records.append(rec)
    target = [(e['q_in'], e['q_out']) for e in DATA['path'][1:3]]
    found = [r for r in records if [(e['q_in'], e['q_out']) for e in r['edges']] == target]
    need(len(found) == 1, 'retained complete block found exactly once')
    results['all_actual_differences' if wide else 'prime_at_most_cut'] = dict(
        first_raw=len(first), first_paid=len(first_paid), first_supported=len(first_supported),
        block_fresh_count=len(local_records), full_fresh_count=len(records),
        distinct_outputs=len({r['edges'][-1]['q_out'] for r in records}),
        initial_activated=sum(core((F(r['edges'][-1]['q_out'])/Q0).denominator)>1 for r in records),
        pairs=sorted({tuple((e['R0'], e['S0']) for e in r['edges']) for r in records}),
        blocks=records,
        rejected_for_full_freshness=[r for r in local_records if not r['full_fresh']])
    print('wide', wide, {k:v for k,v in results['all_actual_differences' if wide else 'prime_at_most_cut'].items()
                         if k not in ('blocks', 'pairs', 'rejected_for_full_freshness')}, flush=True)
out = (OUT/(Path(__file__).stem+'.json'))
out.write_text(json.dumps(dict(source=N, initial=list(row(Q0)), initial_payment=71,
                               results=results), indent=2)+'\n')
print('done', round(time.monotonic()-start, 2), flush=True)

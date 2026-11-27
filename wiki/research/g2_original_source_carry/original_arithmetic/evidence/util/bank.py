"""Unchanged larger stride bank: literal joins, original gains, exact credit.

This is a finite test on a convergent retained integer, not on a complete
minimum. Run at nice 10 under the 4 GiB wrapper. No external output writes.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from common import ROOT, need
from arithmetic import depth, full_depth, literal, price, step
from finite import ninth_root


def check_bank():
    fixture = json.loads((ROOT / 'wiki/research/g2_original_source_carry/run_clearing/evidence/assets/original_bank.json').read_text())
    Z, k, h, runs = int(fixture['input_z']), fixture['k'], fixture['h'], fixture['seq']
    M, stride = (Z + 4) // 2**(k+1), 2**(2*k+3*h)
    budget = price(Z) * 2**(16*k)
    ceiling = ninth_root(budget-1)
    start = 2*k+3*h
    ends, t = [], start
    for r in runs:
        t += 3*r
        ends.append(t)
    cap = ends[-1]
    # At each cut retain the literal X,p and elapsed input block count.
    X = literal(Z, '110'*k+'101'*h)
    cuts = []
    blocks = 0
    for i, r in enumerate(runs):
        X = literal(X, ('110' if i % 2 == 0 else '101')*r)
        blocks += r
        cuts.append((X, -6 if i % 2 == 0 else -4, blocks))
    originals = list(range(-1024, 1))
    representatives = {}  # positive literal value -> earlier (c,time,odd count)
    joins, results, traces = [], [], {}
    parent = {c:c for c in originals}

    def find(c):
        while parent[c] != c:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c

    def union(c, d):
        a, b = find(c), find(d)
        if a != b:
            parent[max(a,b)] = min(a,b)  # all initial depths equal

    for c in originals:
        N = M+c*stride
        need(N > 1 and depth(N) == 2*k and price(N) < price(Z), 'original price and depth')
        need((N+2**cap-1)**9 < budget, 'automatic finite credit')
        y, o, p3 = N, 0, 1
        previous_c = F(N)
        deposits = []
        prefix = []
        head_values = []
        run_index = 0
        first_join = None
        while len(prefix) < cap:
            t = len(prefix)
            prior = representatives.get(y)
            if prior is not None:
                d, u, v = prior
                union(c, d)
                if first_join is None:
                    # Original-normalized completions at any common later point
                    # have this ratio, not necessarily one.
                    scale = F(2)**(t-u) * F(3)**(v-o)
                    first_join = dict(c=c, other=d, source_clock=t, other_clock=u,
                                      source_odds=o, other_odds=v, scale=str(scale), value=str(y))
            else:
                representatives[y] = (c,t,o)
            head_values.append(y)
            bit = '1' if y % 2 == 0 else '0'
            prefix.append(bit)
            if bit == '1':
                o += 1
                p3 *= 3
            y = step(y)
            t += 1
            if t == start:
                previous_c = F(y*2**t,p3)
            if run_index < len(ends) and t == ends[run_index]:
                completion = F(y*2**t,p3)
                charge = completion/previous_c-1
                need(charge >= 0, 'nonnegative actual relative deposit')
                input_x, pole, count = cuts[run_index]
                e = o-(2*k+2*h)-2*count+h-1
                R = y-F(3)**e*(input_x-pole)/2
                need((R-1).denominator == 3**max(-e,0), 'complete primitive cancellation')
                deposits.append(dict(run=run_index+1, clock=t, odds=o, source_z=str(y),
                                     e=e, R=str(R), relative_charge=str(charge), completion=str(completion)))
                previous_c = completion
                run_index += 1
        if first_join is not None:
            joins.append(first_join)
        traces[c] = (prefix, head_values, y, o)
        results.append(dict(c=c, original_z=str(N), head_completion=str(previous_c),
                            head_relative_total=str(previous_c/N-1), final_source_z=str(y),
                            final_odds=o, final_e=deposits[-1]['e'], deposits=deposits))
    classes = {}
    for c in originals:
        classes.setdefault(find(c),[]).append(c)
    # Retain all first join equations; verify them from the original words.
    for row in joins:
        c, d, t, u = row['c'], row['other'], row['source_clock'], row['other_clock']
        left = literal(M+c*stride, ''.join(traces[c][0][:t]))
        right = literal(M+d*stride, ''.join(traces[d][0][:u]))
        need(left == right == int(row['value']), 'literal two-clock join')
        need(F(left*2**t,3**row['source_odds']) ==
             F(row['scale'])*F(right*2**u,3**row['other_odds']), 'original gain ratio')
    # Cheapest original representatives are priced at their original, even
    # when another member has a smaller normalized completion.
    by_c = {r['c']:r for r in results}
    summary = []
    for rep, members in sorted(classes.items()):
        need(rep == min(members), 'cheapest original representative')
        N = M+rep*stride
        y, o, p3, time, first_failure = N, 0, 1, 0, None
        first_one = None
        while time <= 20000:
            if y == 2 and first_one is None:
                first_one = time
            num = y << time
            if num <= ceiling*p3:
                good = True
            elif num >= (ceiling+1)*p3:
                good = False
            else:
                good = num**9 < budget*p3**9
            if not good and first_failure is None:
                first_failure = dict(clock=time, shifted_value=str(y), full_D=full_depth(y),
                                     completion=str(F(num,p3)))
            if first_one is not None and first_failure is not None:
                break
            if y % 2 == 0:
                o += 1
                p3 *= 3
            y = step(y)
            time += 1
        need(first_one is not None and first_failure is not None, 'finite convergent representative')
        summary.append(dict(original_representative=rep, members=members,
                            final_D=full_depth(int(by_c[rep]['final_source_z'])),
                            first_one=first_one, first_credit_failure=first_failure,
                            best_completion_member=min(members,key=lambda c:F(by_c[c]['head_completion']))))
    # Check every original relative run charge with all gains by telescoping.
    for row in results:
        C0 = F(literal(int(row['original_z']), '1'*(2*k)+'0'+'1'*(3*h-1))*2**start,
               3**(2*k+3*h-1))
        P = C0
        for cut in row['deposits']:
            P *= 1+F(cut['relative_charge'])
            need(P == F(cut['completion']), 'exact original relative product')
    # Keep full traces only for original representatives, no refreshed bank.
    kept = [by_c[rep] for rep in sorted(classes)]
    answer = dict(Z=str(Z), k=k, h=h, runs=runs, range=[-1024,0], original_count=len(originals),
                  final_source_clock=cap, finite_passes_automatic=True,
                  class_count=len(classes), classes=summary, first_joins=joins,
                  representatives=kept,
                  nonunit_join_scales=sum(F(j['scale'])!=1 for j in joins),
                  scope='Finite positive ordinary input; it converges and is not a complete J9 minimum of DIV intersect H2.')
    expected = [(-1024,93,3677,3909,6),(-1023,142,3761,3993,3),
                (-1022,542,3677,3909,7),(-1014,9,3761,3993,3),
                (-1002,178,3761,3993,5),(-1000,38,3867,4101,18),
                (-968,4,3867,4101,1),(-939,10,3761,3993,4),
                (-913,2,3761,3993,12),(-876,4,3867,4101,0),
                (-869,1,4105,4337,6),(-611,1,3867,4101,3),(0,1,4086,4318,12)]
    actual = [(r['original_representative'],len(r['members']),r['first_one'],
               r['first_credit_failure']['clock'],r['final_D']) for r in summary]
    need(actual == expected, 'complete thirteen-class original witness table')
    need(cap == 720 and len(runs) == 80 and answer['nonunit_join_scales'] == 0,
         'retained finite bank domain and original join scales')
    return answer

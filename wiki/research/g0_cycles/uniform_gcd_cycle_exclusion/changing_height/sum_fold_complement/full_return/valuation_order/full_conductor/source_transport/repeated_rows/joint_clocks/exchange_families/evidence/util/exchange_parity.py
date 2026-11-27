"""Full-source tests of pair-cut parity and a forcing-one repair's predicates."""
from paths import ASSETS, write_result
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import prod
import json
import random
import sys

from odd_pairs import one, period, need, JC


def inspect(row):
    H, k, gamma, W = (row[x] for x in ('H', 'k', 'gamma', 'W'))
    n, t, rev = len(gamma), len(W), set(row['rev'])
    C = row['f']*((1 << H)-1)
    pairs = group_count = negative_cuts = high_crossings = seed_tails = 0
    dichotomies = dict(eligible_common_exit=0, doubled_terminal=0, high_crossing_outside_scope=0)
    escape_witnesses = []
    pure_signed = 0
    for pair in row['pairs']:
        u, v = pair['rows']
        cuts = pair['cuts']
        pairs += 1
        signs = []
        etas = []
        sum_product = difference_product = 1
        need(len(cuts) % 2 == 0 and len(cuts) > 0, 'even nonzero group count')
        for group in cuts:
            a, N = group['start'], group['N']
            b = (a+N) % t
            p, q = W[(a+u*n) % t], W[(a+v*n) % t]
            pp, qq = W[(b+u*n) % t], W[(b+v*n) % t]
            eta = (-1)**sum((a+j+u*n) % t in rev for j in range(N))
            gain = F(3**N, 2**group['A'])
            need(pp+qq == eta*gain*(p-q), 'actual group sum from incoming difference')
            signs.append(1 if (p-q)*(p+q) > 0 else -1)
            etas.append(eta)
            sum_product *= p+q
            difference_product *= p-q
            group_count += 1
            common = [j for j in range(N-1)
                      if (a+j+u*n) % t in rev and (a+j+v*n) % t in rev]
            last_common = max(common, default=-1)
            tail_seeds = [j for j in range(last_common+1,N-1)
                          if 0 < 3*(W[(a+j+u*n) % t]+W[(a+j+v*n) % t]) < 2*C]
            seed_tails += bool(tail_seeds)
            if group['exchange']:
                means = [(W[(a+j+u*n) % t]+W[(a+j+v*n) % t])//2 for j in range(N)]
                crossings = [j for j,x in enumerate(means) if 0 < 3*x < C]
                need(crossings, 'an order exchange has a mean crossing')
                high_cross = [j for j in crossings if gamma[(a+j) % n] > H]
                if high_cross:
                    dichotomies['high_crossing_outside_scope'] += 1
                else:
                    # The denominator of the actual mean stays fixed within
                    # one group, even across its common reversals.
                    d = F(means[0], C).denominator
                    normalized = [F(x*d,C) for x in means]
                    need(all(x.denominator == 1 and x.numerator % 2 for x in normalized),
                         'one exact odd actual mean denominator')
                    normalized = [int(x) for x in normalized]
                    start = crossings[0]
                    need(0 < 3*normalized[start] < d and d > 3, 'normalized crossing seed')
                    escaped = None
                    last_seed = start
                    for j in range(start,N-1):
                        alpha = gamma[(a+j) % n]
                        reversal = j in common
                        need((3*normalized[j]-d) == (-1 if reversal else 1)*(1 << alpha)*normalized[j+1],
                             'actual normalized mean recurrence')
                        if 0 < 3*normalized[j] < d:
                            last_seed = j
                        if reversal:
                            need(normalized[j] < 0 and normalized[j+1] > 0, 'negative input before first escape')
                            if 3*normalized[j+1] >= d:
                                escaped = j
                                break
                            need(0 < 3*normalized[j+1] < d, 'small reset remains a crossing seed')
                    if escaped is None:
                        need(normalized[-1] < 0, 'no eligible exit leaves a negative terminal tail')
                        need(last_seed < N-1, 'the terminal letter is not a crossing')
                        dichotomies['doubled_terminal'] += 1
                    else:
                        dichotomies['eligible_common_exit'] += 1
                        escape_witnesses.append(dict(pair=pair['rows'],
                            group=a,seed_index=last_seed,event_index=escaped,
                            d=d,seed=normalized[last_seed],input=-normalized[escaped],output=normalized[escaped+1],
                            word=[gamma[(a+j)%n] for j in range(last_seed,escaped+1)]))
        need(prod(etas) == -1, 'odd first-row reversal monodromy')
        need((1 << sum(gamma*k))*sum_product == -3**t*difference_product,
             'exact full pair product identity')
        need(prod(signs) == -1, 'negative product of actual cut order signs')
        need(any(W[(cut['start']+u*n) % t]*W[(cut['start']+v*n) % t] < 0 for cut in cuts),
             'positive full sum slope forces an opposite-sign cut')
        need(pair['exchanges'] >= 2 and pair['exchanges'] % 2 == 0,
             'at least two complete cut exchanges for every pair')
        negative_cuts += signs.count(-1)
        for i in range(t):
            x, y = W[(i+u*n) % t], W[(i+v*n) % t]
            xp, yp = W[(i+1+u*n) % t], W[(i+1+v*n) % t]
            exchange = (x-y)*(x+y)*(xp-yp)*(xp+yp) < 0
            V = F(x+y, 2)
            need(exchange == (0 < 3*V < C), 'one-step order crossing criterion')
            if gamma[i % n] > H and exchange:
                high_crossings += 1
                need(C > 2**gamma[i % n], 'high crossing needs forcing above the binary grid')
        # If no high absolute-order crossing occurs, the small-forcing
        # stepwise obstruction holds even on this enlarged rational domain.
    for i, x in enumerate(W):
        if i in rev and 0 < 3*x < C:
            pure_signed += 1
    return dict(H=H, k=k, pairs=pairs, groups=group_count, negative_cuts=negative_cuts,
                exchanges=row['total_pair_exchanges'], normal_exchanges=row['normal_pair_exchanges'],
                high_order_crossings=high_crossings, seed_generated_terminal_tails=seed_tails,
                non_sign_flipping_reversals=pure_signed, dichotomies=dichotomies,
                escape_witnesses=escape_witnesses[:1])


def main():
    inputs = json.loads((JC / 'assets/sources.json').read_text())
    sources = [one(r['H'], 2, r['gamma'], set(r['rev'])) for r in inputs]
    # Reconstruct the retained normal-only countercontrols with all rows.
    old = json.loads((ASSETS / 'selection_controls.json').read_text())
    for key in ('compact_no_normal', 'near_slope_no_normal'):
        r = old[key]
        row = one(r['H'], r['k'], r['gamma'], set(r['rev']))
        need(row is not None and row['f'] == r['f'] and row['rank'] == r['rank'],
             'retained selection countercontrol')
        sources.append(row)
    rng = random.Random(270427)
    while len(sources) < 802:
        H, k = rng.choice((2,3,5,8)), rng.choice((3,5,7))
        gamma = []
        for _ in range(rng.randrange(2,7)):
            N = rng.randrange(1,2*H+3)
            gamma += [1]*(N-1)+[rng.randrange(H+1,H+5)]
        if period(gamma) != len(gamma) or 2**sum(gamma) <= 3**len(gamma):
            continue
        high = [i for i,a in enumerate(gamma*k) if a > H]
        rev = {i for i in high if rng.randrange(4) != 0}
        if len(rev) % 2 == 0:
            rev.symmetric_difference_update({high[-1]})
        row = one(H,k,gamma,rev)
        if row is not None:
            sources.append(row)
    rows = [inspect(r) for r in sources]
    quiet = [i for i,r in enumerate(rows) if not r['high_order_crossings']]
    quiet_common = [i for i in quiet if not rows[i]['normal_exchanges']]
    fully_quiet_common = [i for i in quiet_common if not rows[i]['non_sign_flipping_reversals']]
    quiet_no_tail = [i for i in quiet if not rows[i]['seed_generated_terminal_tails']]
    fully_quiet_no_tail = [i for i in quiet_no_tail if not rows[i]['non_sign_flipping_reversals']]
    odd_quiet_no_tail = [i for i in fully_quiet_no_tail if rows[i]['H'] >= 3 and rows[i]['k'] % 2]
    out = dict(tests=len(rows), pairs=sum(r['pairs'] for r in rows),
               groups=sum(r['groups'] for r in rows),
               no_high_crossing_sources=len(quiet), no_high_crossing_common_only=len(quiet_common),
               fully_quiet_common_only=len(fully_quiet_common),
               quiet_no_seed_tail=len(quiet_no_tail), fully_quiet_no_seed_tail=len(fully_quiet_no_tail),
               common_only_countercontrol=sources[quiet_common[0]] if quiet_common else None,
               fully_quiet_countercontrol=sources[fully_quiet_common[0]] if fully_quiet_common else None,
               seed_tail_countercontrol=sources[quiet_no_tail[0]] if quiet_no_tail else None,
               fully_quiet_seed_tail_countercontrol=sources[fully_quiet_no_tail[0]] if fully_quiet_no_tail else None,
               odd_seed_tail_countercontrol=sources[odd_quiet_no_tail[0]] if odd_quiet_no_tail else None,
               odd_seed_tail_diagnostics=rows[odd_quiet_no_tail[0]] if odd_quiet_no_tail else None,
               dichotomies={key:sum(r['dichotomies'][key] for r in rows) for key in rows[0]['dichotomies']},
               retained_countercontrols=rows[400:402], rows=rows)
    write_result('exchange_parity.json', out)
    print(json.dumps({k:v for k,v in out.items() if k != 'rows' and not k.endswith('countercontrol')},indent=2))
    for key in ('common_only_countercontrol','fully_quiet_countercontrol','seed_tail_countercontrol','fully_quiet_seed_tail_countercontrol','odd_seed_tail_countercontrol'):
        if out[key]:
            print(key, json.dumps({k:out[key][k] for k in ('H','k','gamma','rev','f','rank')}))

    return out


if __name__ == '__main__':
    main()

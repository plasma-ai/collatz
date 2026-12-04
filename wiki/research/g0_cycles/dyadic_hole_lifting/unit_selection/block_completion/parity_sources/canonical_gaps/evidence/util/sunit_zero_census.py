"""First test of zero-subsum removal on the retained close-gap windows."""
import json
import time
from collections import Counter
from pathlib import Path
from gmpy2 import mpq
from sunit_expansion import src, analyze, OUT, need, extend_back, certify_minimum

start = time.monotonic()
out = []
for K, E, seed in [(15601,24727,1), (15601,24727,5), (15601,24727,29),
                   (190537,301994,1), (190537,301994,5)]:
    data = json.loads((OUT/f'branches_{K}_{seed}.json').read_text())
    s = src(K, E, seed, 60)
    extend_back(s)
    certify_minimum(s)
    count = Counter()
    witnesses = []
    for k, row in enumerate(data['examples']):
        presentations = []
        for name in ['first', 'second']:
            lab = [t for t,c in row[name]]
            if len(lab) == 2:
                need(s['h'][lab[0]] == s['h'][lab[1]], 'degenerate pair is same-height')
                lab.append(next(t for t in range(60) if t not in lab and s['h'][t] != s['h'][lab[0]]))
            need(len(lab) == 3, 'canonical presentation reconstructed')
            presentations.append(lab)
        a = analyze(s, presentations)
        need(0 < abs(mpq(a['gap_exact'])) < 2, 'retained actual close gap')
        count['total'] += 1
        count['nondegenerate'] += not a['deleted_zero_groups']
        count['degenerate'] += bool(a['deleted_zero_groups'])
        count['nonzero_deleted_constant'] += any(mpq(z['affine_constant']) for z in a['deleted_zero_groups'])
        count['loss_of_largest_term'] += mpq(a['residual_max_ratio']) < 1
        if a['deleted_zero_groups'] and (len(witnesses) < 3 or mpq(a['residual_max_ratio']) < mpq(witnesses[-1]['residual_max_ratio'])):
            a['presentations'] = presentations
            witnesses.append(a)
            print(json.dumps(dict(K=K,seed=seed,first_degenerate=a['presentations'],ratio=a['residual_max_ratio'],deleted=a['deleted_zero_groups'])),flush=True)
        if (k+1)%200 == 0:
            print(json.dumps(dict(K=K,seed=seed,processed=k+1,seconds=time.monotonic()-start)),flush=True)
    result = dict(K=K,seed=seed,counts=dict(count),witnesses=witnesses)
    out.append(result)
    print(json.dumps(dict(K=K,seed=seed,counts=dict(count),seconds=time.monotonic()-start)),flush=True)
(OUT/'sunit_zero_census.json').write_text(json.dumps(out,indent=1))

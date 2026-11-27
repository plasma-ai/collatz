"""Complete specified native cycle cells via the exact minimum bound."""
import json, sys, math, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
P = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E / 'util'))
from arithmetic import beta, step, halves, literal, conductor, oddpart, follow

def sources(d, K, A):
    B = beta(K)
    limit = d * B
    need = (3 * B + 1) ** K < 2 ** A * B ** K
    if not need:
        raise ValueError('minimum bound not valid for requested clock')
    out = []
    nfirst = 3 * d + (1 if 3 * d % 2 == 0 else 0)
    for n in range(nfirst, limit, 2):
        if n % 3 == 0 or math.gcd(n, d) > 1:
            continue
        x = n
        clock = 0
        w = []
        for k in range(1, K + 1):
            x, e = step(x, d)
            w.append(e)
            clock += e
            if x <= n or clock > A - (K - k):
                break
        if x == n and len(w) == K and (clock == A) and any((h['plus'] for h in halves(w))):
            xs = literal(w, d)
            if conductor(w) != d:
                raise ValueError('not native')
            out.append({'d': d, 'word': w, 'minimum': n, 'M': max(xs)})
    return (B, out)

def test(s):
    d, w = (s['d'], s['word'])
    xs = literal(w, d)
    K = len(w)
    M = max(xs)
    pairs = {}
    for i in range(K):
        for j in range(i + 1, K):
            pairs.setdefault(oddpart(xs[i] + xs[j]), [i, j])
    out = []
    for z, pair in sorted(pairs.items()):
        try:
            v = follow(z, d, cap=50000)
        except ValueError as ex:
            out.append({'seed': z, 'pair': pair, 'unresolved': str(ex)})
            continue
        out.append({'seed': z, 'pair': pair, **v})
        if (v['K'], v['M']) < (K, M) and (not (v['K'] == 1 and v['anchor'] == d)):
            return {'witness': out[-1], 'tested': len(out)}
    return {'outcomes': out, 'status': 'unresolved' if any(('unresolved' in r for r in out)) else 'failure'}
for d, K, A in [(24917, 40, 64)]:
    start = time.monotonic()
    B, ss = sources(d, K, A)
    print('complete cell', d, K, A, 'beta', B, 'sources', len(ss), 'seconds', time.monotonic() - start, flush=True)
    counts = {}
    for i, s in enumerate(ss):
        result = test(s)
        s.update(result)
        key = 'success' if 'witness' in result else result['status']
        counts[key] = counts.get(key, 0) + 1
        print('source', i + 1, 'min', s['minimum'], 'result', key, 'tried', result.get('tested', len(result.get('outcomes', []))), flush=True)
    (P / f'cell_{d}_{K}_{A}.json').write_text(json.dumps({'d': d, 'K': K, 'A': A, 'beta': B, 'counts': counts, 'sources': ss}, indent=2) + '\n')
    print('done', counts, flush=True)

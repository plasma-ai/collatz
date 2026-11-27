"""Exact least-rank reductions; graph enumeration is run by the owner."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def certify(row):
    b, K, A = row['b'], row['K'], row['A']
    xs, es = row['xs'], row['word']
    M, m = max(xs), min(xs)
    require(len(xs) == K == len(es) and sum(es) == A, 'source counts')
    require((M, m) == (row['M'], row['m']), 'source extrema')
    require(len(set(xs)) == K and all(x > 0 and x % 2 for x in xs), 'primitive odd source')
    require(all(3*x+b == (1 << e)*y for x,e,y in zip(xs,es,xs[1:]+xs[:1])), 'literal source rows')
    require(all(b % p for p in range(2, math.isqrt(b)+1)), 'prime forcing')
    h = [(M//x).bit_length()-1 for x in xs]
    z = [x << r for x,r in zip(xs,h)]
    order = sorted(range(K), key=z.__getitem__)
    rank = {i:j for j,i in enumerate(order)}
    require(max(h) <= 2 and M < 8*m, 'near geometry')
    require(all(rank[(i+1)%K] == (rank[i]+A-K)%K for i in range(K)), 'mechanical order')
    q = sum(2*x < M for x in xs)
    require(q == row['q'] and q >= 5, 'low-state count')
    gaps = [z[j]-z[i] for i,j in zip(order,order[1:])] + [2*z[order[0]]-z[order[-1]]]
    checked = 0
    for t in range(1,K+1):
        shared = []
        for n in range((3**t).bit_length(), ((b+3)**t).bit_length()):
            checked += 1
            if math.gcd(b, (1 << n)-3**t) != 1:
                shared.append(n)
        require(shared == ([] if t < K else [A]), 'complete coprime-cell condition')
        require(2**((3**t).bit_length())*10000**t > 30001**t,
                'ordinary minimum below 10000 for this period')
    for x in range(3,10000,2):
        y = x
        for _ in range(K):
            w = 3*y+1
            y = w//(w & -w)
            require(y != x, 'nonfixed ordinary small-period return')
    graph = [json.loads(s) for s in (HERE/'output'/f'graph_{K}.jsonl').read_text().splitlines()]
    require(graph and min((r['K'],r['M']) for r in graph) == (K,M), 'least graph rank')
    require(all(r['b'] == b and 1 < r['K'] <= K and r['M'] <= M for r in graph), 'graph coverage bounds')
    source_set = set(xs)
    require(any(set(r['xs']) == source_set for r in graph), 'source present in complete graph')
    if K in (29,41):
        require(min(gaps) == {29:418240,41:538056}[K] and min(gaps) > b, 'separated gaps')
    result = dict(row, heights=h, lifts=z, rank=[rank[i] for i in range(K)],
                  gap=min(gaps), cells_checked=checked, graph_bound=M,
                  graph_vertices=(M+1)//2, graph_printed_cycles=len(graph))
    return result


if __name__ == '__main__':
    rows = json.loads((HERE/'assets/least_sources.json').read_text())
    result = [certify(r) for r in rows]
    (HERE/'output/least_first.json').write_text(json.dumps({'source':result[0]},indent=2)+'\n')
    (HERE/'output/least_others.json').write_text(json.dumps(result[1:],indent=2)+'\n')
    print([(r['b'],r['K'],r['M'],r['gap']) for r in result])

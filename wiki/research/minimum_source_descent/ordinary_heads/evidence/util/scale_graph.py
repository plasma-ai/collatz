"""All-length fixed-parse H1 scale automata for two small alphabets.

The finite state interval and zero budget are mathematical consequences of
delta(W) <= 2**E(W)-1, not search caps.  The initial ternary exponent is
nonnegative, as required at an ordinary completion minimum.  All rational
cores permitted by the alphabet's deposit gcd are included.
"""
import json
from collections import deque
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from .words import D1, info, source, follow

def delta(w):
    return F(D1(w), 3 ** w.count('1'))

def decode(kappa, zero_budget):
    x = 1 + kappa
    seen = set()
    word = ''
    zeros = 0
    while x != 1:
        if x < 1:
            return (None, 'below_one')
        if x in seen:
            return (None, 'cycle')
        seen.add(x)
        if not x.denominator % 2:
            raise ValueError('Exact obligation: x.denominator % 2')
        bit = x.numerator % 2
        word += str(bit)
        if bit:
            x = (3 * x - 1) / 2
        else:
            zeros += 1
            if zeros > zero_budget:
                return (None, 'zero_wall')
            x /= 2
    if not (word.startswith('0') and word.endswith('0')):
        raise ValueError("Exact obligation: word.startswith('0') and word.endswith('0')")
    if not delta(word) == kappa:
        raise ValueError('Exact obligation: delta(word) == kappa')
    return (word, 'decoded')

def state_bounds(u, alphabet):
    ds = [delta(w) for w in alphabet]
    lo = 0
    while u * F(3) ** lo * max(ds) < 1:
        lo += 1
    while u * F(3) ** (lo - 1) * max(ds) >= 1:
        lo -= 1
    hi = lo
    em = max((w.count('0') for w in alphabet))
    while not (u * F(3) ** hi * min(ds) >= 1 and 1 + u * F(3) ** hi * min(ds) > F(2) ** (hi + em - lo)):
        hi += 1
    return (lo, hi)

def graph(p, q, alphabet, amax):
    u = F(p, q)
    lo, hi = state_bounds(u, alphabet)
    edges = {}
    for phi in range(lo, hi):
        row = {}
        for R in alphabet:
            kap = u * F(3) ** phi * delta(R)
            if kap < 1:
                row[R] = dict(status='wall')
                continue
            W, status = decode(kap, phi + R.count('0') - lo)
            if W is None:
                row[R] = dict(status=status)
                continue
            target = phi + R.count('0') - W.count('0')
            if not target >= lo:
                raise ValueError('Exact obligation: target >= lo')
            if target >= hi:
                row[R] = dict(status='outside', output=W, target=target)
            else:
                row[R] = dict(status='edge', output=W, target=target, next_a=len(W) - len(R), next_e=target + len(W) - len(R))
        edges[phi] = row
    entries = []
    e = 0
    while u * 3 ** e < F(2) ** amax:
        a = amax
        while u * 3 ** e < F(2) ** a:
            phi = e - a
            if lo <= phi < hi:
                entries.append(dict(e=e, a=a, phi=phi, price=str(u * 3 ** e / F(2) ** a)))
            a -= 1
        e += 1
    kernel = set(range(lo, hi))
    while True:
        nxt = {s for s in kernel if all((edges[s][R]['status'] == 'edge' and edges[s][R]['target'] in kernel for R in alphabet))}
        if nxt == kernel:
            break
        kernel = nxt
    return dict(p=p, q=q, lower=lo, upper_exclusive=hi, entries=entries, universal_kernel=sorted(kernel), edges=edges)

def run(alphabet):
    g = 0
    for w in alphabet:
        g = gcd(g, D1(w))
    while g % 2 == 0:
        g //= 2
    while g % 3 == 0:
        g //= 3
    dmax = max(map(delta, alphabet))
    amax = 0
    while F(3, 2) ** (amax + 1) < dmax:
        amax += 1
    while F(3, 2) ** amax >= dmax:
        amax -= 1
    graphs = []
    for q in range(1, g + 1):
        if g % q:
            continue
        bound = q * F(2) ** amax
        p = 1
        while p < bound:
            if gcd(p, 6 * q) == 1:
                graphs.append(graph(p, q, alphabet, amax))
            p += 1
    lookup = {(r['p'], r['q']): r for r in graphs}
    start = frozenset(((r['p'], r['q'], e['phi']) for r in graphs for e in r['entries']))
    queue = deque([(start, ())])
    seen = {start}
    dead = None
    transitions = 0
    while queue:
        state, word = queue.popleft()
        if not state:
            dead = word
            break
        for R in alphabet:
            nxt = frozenset(((p, q, lookup[p, q]['edges'][phi][R]['target']) for p, q, phi in state if lookup[p, q]['edges'][phi][R]['status'] == 'edge'))
            transitions += 1
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, word + (R,)))
    return dict(alphabet=alphabet, deposit_gcd=g, amax=amax, deltas=[str(delta(w)) for w in alphabet], graphs=graphs, initial_state_count=len(start), reachable_subsets=len(seen), subset_transitions=transitions, dead_word=dead)

def recurrent_components(g):
    edges = g['edges']
    reach = {s: {s} | {e['target'] for e in edges[s].values() if e['status'] == 'edge'} for s in edges}
    for _ in edges:
        reach = {s: set().union(*(reach[t] for t in rs)) for s, rs in reach.items()}
    out = []
    todo = set(edges)
    while todo:
        s = min(todo)
        comp = {t for t in reach[s] if s in reach[t]}
        todo -= comp
        labels = {R for v in comp for R, e in edges[v].items() if e['status'] == 'edge' and e['target'] in comp}
        if labels:
            out.append(dict(states=sorted(comp), labels=sorted(labels)))
    return out

def main():
    rows = [run(['010', '0110110']), run(['01110110', '01011110'])]
    for row in rows:
        for g in row['graphs']:
            g['recurrent_components'] = recurrent_components(g)
        row['merge_depth_bound'] = 8
        row['merge_potential_checks'] = []
        for R in row['alphabet']:
            value = delta(R) + 3 * 2 ** R.count('0') * F(2, 3) ** (R.count('1') + 8)
            if not value < 3:
                raise ValueError('Exact obligation: value < 3')
            row['merge_potential_checks'].append(dict(word=R, value=str(value)))
        if not not any((len(c['labels']) == 2 for g in row['graphs'] if g['q'] > 1 for c in g['recurrent_components'])):
            raise ValueError("Exact obligation: not any((len(c['labels']) == 2 for g in row['graphs'] if g['q'] > 1 for c in g['recurrent_components']))")
    cp = graph(29, 1, ['00001110'], 7)
    if not any((e['a'] == 5 and e['e'] == 0 and (e['phi'] in cp['universal_kernel']) for e in cp['entries'])):
        raise ValueError("Exact obligation: any((e['a'] == 5 and e['e'] == 0 and (e['phi'] in cp['universal_kernel']) for e in cp['entries']))")
    if not cp['edges'][-5]['00001110']['output'] == '0111110111000':
        raise ValueError("Exact obligation: cp['edges'][-5]['00001110']['output'] == '0111110111000'")
    if not any((g['p'] == 1 and g['q'] == 7 and (2 in g['edges']) and (g['edges'][2]['010']['output'] == '00') for g in rows[0]['graphs'])):
        raise ValueError("Exact obligation: any((g['p'] == 1 and g['q'] == 7 and (2 in g['edges']) and (g['edges'][2]['010']['output'] == '00') for g in rows[0]['graphs']))")
    out = Path(__file__).resolve().parents[1].joinpath('output', 'scale_graph.json')
    out.write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(json.dumps({k: v for k, v in row.items() if k != 'graphs'}))
        print('universal entries', [(g['p'], g['q'], e) for g in row['graphs'] for e in g['entries'] if e['phi'] in g['universal_kernel']])
        print('all kernels', [(g['p'], g['q'], g['universal_kernel']) for g in row['graphs'] if g['universal_kernel']])
if __name__ == '__main__':
    main()

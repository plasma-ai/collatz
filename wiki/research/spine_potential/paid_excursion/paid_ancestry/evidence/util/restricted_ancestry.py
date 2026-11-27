"""Close bounded-word primitive constructions at two fixed stress endpoints.

Only the displayed originals are followed.  The retained output explicitly
labels the result A_<=K and never supplies an upper bound on full ancestry.
"""
from pathlib import Path
from collections import Counter
import json
import sys
from endpoint_inverse import primitive_parents
from locations import ROOT, PAID, OUT, ASSETS
BASE = OUT
from repetition_audit import path

def admits_blocks(word, blocks):
    ell = len(blocks[0])
    for offset in range(ell):
        ok = True
        for start in range(-offset, len(word), ell):
            lo = max(0, start)
            hi = min(len(word), start + ell)
            if not any((word[lo:hi] == b[lo - start:hi - start] for b in blocks)):
                ok = False
                break
        if ok:
            return True
    return False

def closure(z, k, max_nodes=5000):
    seen = {z}
    stack = [z]
    edges = []
    inverse_nodes = 0
    while stack:
        y = stack.pop()
        pp, nodes = primitive_parents(y, k)
        inverse_nodes += nodes
        for n, w in pp:
            edges.append((str(n), str(y), w))
            if n not in seen:
                seen.add(n)
                stack.append(n)
                if len(seen) > max_nodes:
                    raise RuntimeError('Fixed-endpoint constructor exceeded its node ceiling')
    return {'endpoint': str(z), 'K_per_primitive': k, 'ancestor_count': len(seen), 'inverse_search_nodes': inverse_nodes, 'edges': edges, 'primitive_word_histogram': dict(Counter((w for n, y, w in edges)))}

def main():
    k = 32
    comp = json.loads((BASE / 'ab_primitive_search_32.json').read_text())['compatible']
    languages = {}
    for name, blocks in [('paired', ['AB', 'BA']), ('GE', ['BAB', 'ABB'])]:
        keep = []
        for r in comp:
            word = ''.join((c.replace('?', '') for c in r['AB_context']))
            if admits_blocks(word, blocks):
                keep.append(r)
        languages[name] = keep
        print(name, 'compatible primitive words through32', len(keep), dict(Counter((r['o'] for r in keep))), flush=True)
    source = json.loads((PAID / 'evidence/assets/repetition_avoider.json').read_text())
    m = int(source['moving_source'])
    rows = []
    for u in (256, 512):
        xs, cs, bd, ws = path(m, u)
        row = closure(xs[-1], k)
        row.update({'source': str(m), 'u': u, 'spine_N': len(ws)})
        rows.append(row)
        print('fixed source prefix', u, 'A_bounded', row['ancestor_count'], 'inverse nodes', row['inverse_search_nodes'], 'word counts', row['primitive_word_histogram'], flush=True)
    (BASE / f'restricted_ancestry_{k}.json').write_text(json.dumps({'languages': languages, 'closures': rows}, indent=2) + '\n')
if __name__ == '__main__':
    main()

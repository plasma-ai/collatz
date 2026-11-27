"""Complete finite refutation of a horizon-preserving smaller-source selector."""
from .check_support import need, output_path
import json
from .lifetimes import levels, lifetime

def main():
    G = 891711488
    rows = []
    last = None
    for N, mod, cur in levels(G - 1):
        roots = sorted((r if r else mod for r, y in cur))
        rows.append(dict(N=N, residue_classes=len(cur), least=roots[0]))
        last = (N, mod, cur)
    N, mod, cur = last
    need(N == 14 and lifetime(G) == 18, 'N == 14 and lifetime(G) == 18')
    need(mod > G, 'mod > G')
    donors = sorted((r if r else mod for r, y in cur))
    need(all((lifetime(A) == 14 and 0 < A < G for A in donors)), 'all((lifetime(A) == 14 and 0 < A < G for A in donors))')
    result = dict(source=G, lifetime=18, smaller_max_lifetime=N, last_survivors=donors, levels=rows, failed_overheads=[0, 1, 2, 3])
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)

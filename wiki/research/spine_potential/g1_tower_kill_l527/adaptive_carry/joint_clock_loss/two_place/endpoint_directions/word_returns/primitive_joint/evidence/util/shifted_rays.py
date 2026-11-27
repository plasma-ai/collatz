"""First shifted-axis controls for the same unrestricted source-center map."""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import joint_rays as jr

def main():
    out = []
    for name, x, E in jr.ch.histories():
        if name not in ('phase4_K6', 'phase4_K8', 'fixed_2pow25_minus1', 'burst'):
            continue
        _, ns, ss = jr.ex.hist(E)
        N, S = (ns[-1], ss[-1])
        axes = {(N // 2, 0), (0, S // 2), (N // 2, S // 2), (min(E[-1]['K'], N - 1), min(E[0]['D'], S - 1))}
        for s, t in sorted(axes):
            row = jr.test(E, 0, len(E), s, t)
            out.append(dict(history=name, source_x=str(x), result=row))
            b = row['best']
            print(name, (s, t), 'pairs', row['constructed_centers'], 'ratio', None if b is None else round(b['ratio'], 6), 'margin', None if b is None else round(b['margin_eps01_before_constant'], 6), flush=True)
    (OUT / 'shifted_rays.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()

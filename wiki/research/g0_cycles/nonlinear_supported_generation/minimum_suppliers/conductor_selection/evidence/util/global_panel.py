"""Complete global-dip rescoring of the 80 declared actual-source graph boxes."""

from fractions import Fraction as F
from pathlib import Path
import json

from affine_checks import affine, compose, cycle
from cyc import primper
from source_graph import panel, cycle_through
from storage import output_path


def main():
    root = Path(__file__).resolve().parents[1]
    specs = json.loads((root / 'assets/graph_sources.json').read_text())
    rows = []
    for a, b, c in specs:
        blocks = [(1,) * a + (2,), (1, 2), (1,) + (2,) * b, (1,) + (2,) * c]
        w = sum(blocks, ())
        source_min = min(cycle(w))
        period = primper(list(w))
        g = panel('graph', blocks, 1)
        local = global_dips = period_up = 0
        seen = set()
        for i in sorted(g['cyc']):
            if g['states'][i][0] != 0:
                continue
            path = cycle_through(i, g['adj'])
            v = sum((g['words'][x, y] for x, y in zip(path, path[1:])), ())
            if v in seen:
                continue
            seen.add(v)
            k = len(v) // len(w)
            _, ii, jj, M = g['states'][i]
            H = F(g['slopes'][ii, jj], g['L']), F(M, g['L'])
            if compose(affine(v), H) != compose(H, affine(w * k)):
                raise RuntimeError('Full closed affine identity failed')
            global_dips += min(cycle(v)) < source_min
            period_up += primper(list(v)) > period
            local += g['tv'][i] < g['pv'][0]
        rows.append(
            dict(
                source=[a, b, c],
                d=g['d'],
                representatives=len(seen),
                phase_zero_dips=local,
                global_dips=global_dips,
                period_up=period_up,
            )
        )
    if (
        len(rows) != 80
        or sum(r['global_dips'] > 0 for r in rows) != 62
        or sum(r['period_up'] > 0 for r in rows) != 15
    ):
        raise RuntimeError('Declared finite graph outcomes changed')
    if any(r['period_up'] and not r['global_dips'] for r in rows):
        raise RuntimeError(
            'Period increase supplied a source outside the global-dip panel'
        )
    output_path('global_panel.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('80 source boxes: 62 global-dip successes, 15 period-increase successes')


if __name__ == '__main__':
    main()

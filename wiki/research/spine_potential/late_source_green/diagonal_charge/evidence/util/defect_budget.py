"""First test of source-paid two-window positive defects.

Read the complete-band drift output. The computation producing that output
retains every original source and reaches the exact {1,2} cycle. Its later
two-window defect is exactly zero for c=(3/4)**(7/20), so only earlier
generations enter this diagnostic. All fractional sums remain floating.
"""
from pathlib import Path
import json
c = (3 / 4) ** (7 / 20)
path = Path(__file__).resolve().parents[1] / 'output' / 'block_drift.jsonl'
for line in path.read_text().splitlines():
    data = json.loads(line)
    rows = data['rows']
    stop = data['first_core']
    defects = [rows[g + 2]['mass'] - c * rows[g]['mass'] for g in range(stop)]
    V = rows[0]['mass']
    seed = V + rows[1]['mass']
    charged = sum((max(0, x) for x in defects))
    prefix = sum((row['mass'] for row in rows[:stop]))
    tail = (rows[stop]['mass'] + rows[stop + 1]['mass']) / (1 - c)
    D = prefix + tail
    total_defect = sum(defects)
    relative_error = abs((1 - c) * D - seed - total_defect) / max(seed, 1e-300)
    if not relative_error < 1e-12:
        raise AssertionError('Failed obligation: relative_error < 1e-12')
    print(json.dumps(dict(K=data['K'], first_core=stop, largest_precore_two_window_ratio=max((rows[g + 2]['mass'] / rows[g]['mass'] for g in range(stop))), positive_defect_over_V=charged / V, positive_defect_over_initial_two_masses=charged / seed, total_D=D, D_over_V=D / V, telescoping_relative_error=relative_error)))

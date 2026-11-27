"""Complete all-r residual checks for every reset head of the counterexample."""
import json
from pathlib import Path

from residual_symbolic import complete


def main():
    base = Path(__file__).resolve().parents[1] / 'output'
    counter = json.loads((base / 'transfer_counter.json').read_text())['counter']
    deficits = [f - counter['a'] + 2 for f in counter['spectrum']]
    rows = {d: complete(d) for d in deficits}
    if any(row['family'] or row['fallback'] for group in rows.values() for row in group):
        raise ValueError('a reset head admits a paying residual')
    (base / 'all_reset_heads.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('all reset heads fail for all r:', deficits)


if __name__ == '__main__':
    main()

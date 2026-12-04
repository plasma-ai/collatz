"""Regenerate the retained path inputs from their public constructors."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.set_int_max_str_digits(0)
sys.path.insert(0, str(ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/evidence/util'))
from support import pc
from ledger_checks import need


def normalize(rows):
    return [{k: str(v) if isinstance(v, int) and abs(v) > 2**60 else v
             for k, v in row.items()} for row in rows]


generated = {f['name']: normalize(f['path']) for f in pc.original_fixtures()}
for n in (14, 16):
    generated[f'stair{n}'] = normalize(pc.rows_for_depths([16+i//2 for i in range(n+1)], [1]*n))
for q, sign in ((3, -1), (5, 1)):
    generated[f'stair8_q{q}_s{sign}'] = normalize(pc.rows_for_depths(
        [16+i//2 for i in range(9)], [1]*8, q=q, sign=sign))
retained = json.loads((HERE.parent / 'assets/fixtures.json').read_text())
need(generated == retained, 'all retained fixtures agree with exact public constructors')
print('Regenerated', len(generated), 'finite source paths.')

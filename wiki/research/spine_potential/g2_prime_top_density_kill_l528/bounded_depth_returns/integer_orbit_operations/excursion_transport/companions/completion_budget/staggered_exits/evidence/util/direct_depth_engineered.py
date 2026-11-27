"""Exact engineered delay tests for the local direct-depth candidate."""
import json
from pathlib import Path
from direct_depth_local_test import envelope, one, need

HERE = Path(__file__).resolve().parent.parent/"output"


def main():
    rows = []
    for r in (1, 9, 17, 33, 65, 129, 257, 513):
        y = 2**(r+7)-2
        need((y+1) % 17 == 0, 'original pole integrality')
        x = 32*((y+1)//17)-1
        root = 64*3**r-1
        row = dict(r=r, source_bits=x.bit_length(), D_x=envelope(x),
                   D_root=envelope(root), selector=one(x, y))
        need(row['D_x'] == 15 and row['D_root'] == 18, 'full ordinary depths')
        selected = row['selector']['first']
        need(selected is not None and selected['time'] == r+2 and
             selected['D_y'] == 15 and selected['input_prefix_P_ge_1'],
             'engineered first full-depth exit')
        rows.append(row)
    (HERE/'direct_depth_engineered.json').write_text(json.dumps(rows, indent=2)+'\n')
    print(json.dumps([dict(r=v['r'], first_exit=v['selector']['first']['time']) for v in rows]))

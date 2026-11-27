"""Paid whole-block correction across the tested long normal-cut gaps."""
from local_checks import require
from selector_test import *

def run_all():
    data = json.loads((HERE / 'gap_certificate.json').read_text())
    out = []
    for row in data:
        prefix = [int(b) for b in row['prefix']]
        d, R = (row['depth'], row['repetitions'])
        word = prefix + ([1] * d + [0]) * R + [1] * (d + 1) + [0]
        word += [bit for j in range(160) for bit in [1] * (d + 2 + j) + [0]]
        print('nonlocal setup', row['normal_left'], row['normal_right'], flush=True)
        old = DB.setup(word, row['normal_left'])
        new = DB.setup(word, row['normal_right'])
        contained = []
        for i in range(R):
            begin = len(prefix) + i * (d + 1)
            next_depth = d if i + 1 < R else d + 1
            finish = len(prefix) + (i + 1) * (d + 1) + next_depth
            if begin >= old['H'] and finish <= new['H']:
                contained.append(i)
        rec = V.record('normal_gap', old, new, dict(depth=d, repetitions=R, original_prefix=row['prefix'], total_repeat_depth=R * d, contained_repeat_indices=contained, phase_mass=len(contained) * d, depth_mass=len(contained) * d, log_old_pair_gain=J.lg(old['pair_gain']), log_new_pair_gain=J.lg(new['pair_gain'])))
        out.append(rec)
        (HERE / 'nonlocal_groups.json').write_text(json.dumps(out, indent=2) + '\n')
    print('all nonlocal grouped checks passed', flush=True)

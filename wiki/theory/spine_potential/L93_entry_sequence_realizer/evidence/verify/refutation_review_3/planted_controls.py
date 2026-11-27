#!/usr/bin/env python3
"""Planted controls: copy the author's main.py into a work folder, apply one
mutation at a time, run it, and report whether the harness fails (exit != 0).
The extraction is never modified.

Filed copy: the author's main.py is the frozen copy of the card's
evidence/main.py, its text of 2026-09-19, retained under the evidence's
assets/frozen_subject_2/ and located from this file's place (the six
mutations are filed beside this file as unified diffs under mutants/),
and the mutated copies go to a temporary folder so a rerun writes nothing
into the tree. Mechanical path maintenance; the mutations and the
run-and-report logic are unchanged."""

import pathlib
import subprocess
import sys
import tempfile

SRC = (pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'frozen_subject_2' / 'collatz' / 'theory'
       / 'spine_potential' / 'L93_entry_sequence_realizer' / 'evidence' / 'main.py')
WORK = pathlib.Path(tempfile.mkdtemp(prefix='l93_planted_controls_'))
ORIG = SRC.read_text()

MUTATIONS = {
    # (a) connector c = v_1 instead of v_1 + 1 (claim's exactness would be false)
    'connector_c_eq_v1': ('c = (V[0] + 1) if connector is None else connector',
                          'c = V[0] if connector is None else connector'),
    # (b) "realizes exactly" weakened to "at least" (class no longer unique)
    'realize_at_least': ('        if v != u:\n            return False\n        n = (a * n + b) >> v\n    return True',
                         '        if v < u:\n            return False\n        n = (a * n + b) >> v\n    return True'),
    # (c) periodic point with a wrong 2-power in rho
    'rho_wrong_power': ('rho += b * a ** (P - 1 - j) * 2 ** e', 'rho += b * a ** (P - 1 - j) * 2 ** (e + 1)'),
    # (d) interior exactness off by one in the checker's formula
    'interior_plus_one': ('assert ent == m * sigma + v1, (V, depths, i, ent)  # interior exact',
                          'assert ent == m * sigma + v1 + 1, (V, depths, i, ent)  # interior exact'),
    # (e) depth measured with the wrong sign convention (n den + num)
    'depth_sign': ('return v2(n * den - num)', 'return v2(n * den + num)'),
    # (f) map changed to (3, -1) for the realizer legs only (positivity assert + planted expectations)
    'realizer_on_3_minus_1': ('def check_realizer(V, depths, ab=COLLATZ):', 'def check_realizer(V, depths, ab=COUSIN_3N_MINUS_1):'),
}


def run(text, name):
    path = WORK / f'mutant_{name}.py'
    path.write_text(text)
    r = subprocess.run([sys.executable, str(path)], capture_output=True, text=True,
                       env={'PYTHONDONTWRITEBYTECODE': '1'})
    last = (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or [''])[-1]
    return r.returncode, last[:160]


def main():
    code, last = run(ORIG, 'original')
    print(f'original: exit {code}: {last}')
    for name, (old, new) in MUTATIONS.items():
        assert ORIG.count(old) == 1, name
        code, last = run(ORIG.replace(old, new), name)
        print(f'{name}: exit {code}: {last}')


if __name__ == '__main__':
    main()

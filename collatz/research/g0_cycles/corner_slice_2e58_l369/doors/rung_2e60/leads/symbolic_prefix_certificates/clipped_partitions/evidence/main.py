"""Replay exact clipped partitions and matching object/letter lower bounds.

The default checks every retained package and replays the separate symbolic
consumer. --quick checks h50 and all structural fault controls. On the
retained h50/h54 data the default takes seconds; it is an author replay,
not an independent whole-method examination. No cached success is consumed.
"""

import argparse
import copy
import gzip
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

from construct import (
    check_basis, check_upper, context, decimal, first_by_budget_increment,
    repository_root, require,
)


ASSETS = Path(__file__).resolve().parent / 'assets'
HELD = (50, 54)
EXPECTED = {50: (153, 6953), 54: (27960, 1362548)}
CHECKER = Path('collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py')


def distinct_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate JSON key: {key}')
        result[key] = value
    return result


def load(path):
    data = path.read_bytes()
    if path.suffix == '.gz':
        data = gzip.decompress(data)
    return json.loads(data, object_pairs_hook=distinct_keys)


def check_package(c, manifest, basis):
    require(manifest['slice']['h'] == basis['h'], 'manifest and basis heights differ')
    upper = check_upper(c, manifest)
    lower = check_basis(c, basis)
    require(upper['objects'] == lower['object_lower_bound'], 'object lower bound not attained')
    require(upper['letters'] == lower['letter_lower_bound'], 'letter lower bound not attained')
    return upper | lower


def rejected(label, action):
    try:
        action()
    except (ValueError, KeyError, TypeError):
        print(f'PASS control: {label}')
        return
    raise ValueError(f'fault control was accepted: {label}')


def graph_control():
    """Compare greedy with exhaustive independence on 4096 six-point graphs."""
    xs = (1, 3, 5, 7, 9, 11)
    for bs in product(range(1, 5), repeat=len(xs)):
        neighbors = [0] * len(xs)
        for i, x in enumerate(xs):
            for j, y in enumerate(xs):
                if (x - y) % (1 << max(bs[i], bs[j])) == 0:
                    neighbors[i] |= 1 << j
        remaining = (1 << len(xs)) - 1
        chosen = []
        while remaining:
            i = max((i for i in range(len(xs)) if remaining >> i & 1), key=lambda i: (bs[i], i))
            clique = remaining & neighbors[i]
            for j in range(len(xs)):
                if clique >> j & 1:
                    require(clique & ~neighbors[j] == 0, 'greedy neighborhood is not a clique')
            chosen.append(i)
            remaining &= ~clique
        exact = 0
        for mask in range(1 << len(xs)):
            if mask.bit_count() <= exact:
                continue
            if all(not (mask >> i & 1) or (mask & neighbors[i]) == 1 << i for i in range(len(xs))):
                exact = mask.bit_count()
        require(len(chosen) == exact, 'greedy/exhaustive graph optima differ')
    print('PASS 4096 finite graph comparisons')


def controls(c, manifest, basis):
    graph_control()
    wrong = copy.deepcopy(basis)
    wrong['offsets'].append(wrong['offsets'][0])
    rejected('duplicate basis point', lambda: check_basis(c, wrong))
    wrong = copy.deepcopy(basis)
    wrong['offsets'] = wrong['offsets'][:-1]
    rejected('incomplete lower-bound witness', lambda: check_package(c, manifest, wrong))
    wrong = copy.deepcopy(basis)
    wrong['h'] = 54
    rejected('basis from a different slice', lambda: check_package(c, manifest, wrong))
    # Two distinct members of one valid certificate must be compatible.
    obj = next(o for o in manifest['budget'] if decimal(o['occupancy']) >= 2)
    a, m, lower = decimal(obj['a']), obj['m'], decimal(obj['lower_exclusive'])
    x = a + (((lower - a) // (1 << m)) + 1) * (1 << m)
    y = x + (1 << m)
    bx, _ = first_by_budget_increment(x, c)
    by, _ = first_by_budget_increment(y, c)
    require((y - x) % (1 << max(bx, by)) == 0, 'positive compatibility control differs')
    compatible = {'format': 'forced_prefix_incompatible_basis/1', 'h': 50, 'offsets': [str(x - c['F']), str(y - c['F'])]}
    rejected('compatible pair claimed independent', lambda: check_basis(c, compatible))
    missing = copy.deepcopy(manifest)
    missing['budget'].pop()
    rejected('missing certificate support', lambda: check_upper(c, missing))
    wrong = copy.deepcopy(manifest)
    wrong['conclusion']['unconditional_exclusion'] = False
    rejected('inconsistent conclusion', lambda: check_upper(c, wrong))
    rejected('duplicate JSON field', lambda: json.loads('{"h":50,"h":54}', object_pairs_hook=distinct_keys))


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    root = repository_root()
    c = context(root)
    small_manifest = load(ASSETS / 'clipped_2e50.json')
    small_basis = load(ASSETS / 'clipped_2e50.basis.json.gz')
    controls(c, small_manifest, small_basis)
    for h in (50,) if args.quick else HELD:
        manifest_path = ASSETS / f'clipped_2e{h}.json'
        basis_path = ASSETS / f'clipped_2e{h}.basis.json.gz'
        report = check_package(c, load(manifest_path), load(basis_path))
        require((report['objects'], report['letters']) == EXPECTED[h], 'retained numerical statement differs')
        print(f'PASS h{h} finite optimum: ' + json.dumps(report, sort_keys=True), flush=True)
        command = [sys.executable, str(root / CHECKER), str(manifest_path)]
        result = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=900)
        require(result.returncode == 0 and result.stdout.strip() == 'ACCEPT COMPLETE', 'separate consumer did not accept: ' + result.stdout + result.stderr)
        print(f'PASS h{h} separate consumer: ACCEPT COMPLETE', flush=True)
    print('PASS all requested clipped-partition and optimum-witness checks')


if __name__ == '__main__':
    try:
        run()
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f'REJECT clipped-partition evidence: {error}', file=sys.stderr)
        raise SystemExit(1) from error

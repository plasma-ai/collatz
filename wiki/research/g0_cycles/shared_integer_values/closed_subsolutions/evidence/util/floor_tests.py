"""Critical and fixed-family floor tests, with exact replay and countermodels."""
from .common import ASSETS, OUTPUT, require
import json
import subprocess
from collections import Counter
from math import gcd
from pathlib import Path
from .floor_cycles import floors, source
HERE = Path(__file__).resolve().parent

def lane(ell, marks):
    eps = [(27 * (i + 1) + 16) // 17 - (27 * i + 16) // 17 for i in range(17)] * (3 * ell)
    r = [0] * len(eps)
    for j in range(3 * ell):
        r[17 * j + 1] = int(j % 3 == 2)
        r[17 * j + 15] = int(j % ell in marks)
    return [v + r[(i + 1) % len(r)] - r[i] for i, v in enumerate(eps)]

def source_bounds(e):
    q, n = (1, 0)
    for v in e:
        n = 3 * n + q
        q <<= v
    d = q - 3 ** len(e)
    start = n
    upper = []
    for v in e:
        upper.append(n // d)
        require((3 * n + d) % (1 << v) == 0, 'failed exact check: (3 * n + d) % (1 << v) == 0')
        n = 3 * n + d >> v
    require(n == start, 'failed exact check: n == start')
    return d, start, upper

def replay(e, z, mode):
    d, start, upper = source_bounds(e)
    require(len(z) == len(e), 'complete closed floor vector')
    loss = [3 * z[i] + 1 - (z[(i + 1) % len(e)] << v) for i, v in enumerate(e)]
    require(all(0 <= z[i] <= upper[i] for i in range(len(e))), 'source upper bounds')
    require(all(0 <= b < 1 << v for b, v in zip(loss, e)) if mode == 0
            else all(b >= 0 for b in loss), 'closed subsolution and ordinary floor losses')
    if mode == 1:
        require(all(v % 2 == 1 for v in z), 'odd projected values')
    if mode == 2:
        require(all((3 * z[i] + 1) % (2 << v) == 1 << v for i, v in enumerate(e)),
                'exact valuation domains')
    weighted, power = 0, 1
    for b, v in zip(loss, e):
        weighted = 3 * weighted + b * power
        power <<= v
    require(weighted == start - d * z[0], 'weighted closed deficit')
    return dict(min=min(z), max=max(z), residue_counts=dict(Counter(loss)),
                nonzero_losses=sum(b > 0 for b in loss), gcd_equals_D=gcd(d, start) == d)

def compiled(e, mode):
    _, _, upper = source_bounds(e)
    data = f'{len(e)} {mode}\n' + ' '.join(map(str, e)) + '\n' + ' '.join(map(str, upper)) + '\n'
    ans = subprocess.run([str(OUTPUT / 'floor_sweep')], input=data, text=True, capture_output=True, check=True, timeout=55)
    lines = ans.stdout.splitlines()
    sweeps, empty = map(int, lines[0].split())
    z = list(map(int, lines[1].split()))
    require(len(z) == len(e), 'failed exact check: len(z) == len(e)')
    if empty:
        require(min(z) < 3 and mode > 0, 'failed exact check: min(z) < 3 and mode > 0')
        return (dict(sweeps=sweeps, empty=True), None)
    return dict(sweeps=sweeps, empty=False, **replay(e, z, mode)), z

def main(quick=False):
    subprocess.run(['c++', '-O3', '-std=c++17', '-Wall', '-Wextra', str(HERE / 'floor_sweep.cpp'), '-o', str(OUTPUT / 'floor_sweep')], check=True, timeout=40)
    e165 = [4, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3]
    for e in ([1, 1, 3], [1, 1, 1, 1, 4], e165):
        for mode, kind in [(0, 'ordinary'), (1, 'odd'), (2, 'valuation')]:
            actual, _ = floors(e, mode=kind, cutoff=0 if mode == 0 else 3)
            summary, z = compiled(e, mode)
            require((actual is None) == summary['empty'], "failed exact check: (actual is None) == summary['empty']")
            if actual:
                require(actual['z'] == z, "failed exact check: actual['z'] == z")
    ans, _ = floors(e165, mode='valuation', cutoff=3)
    require(ans and min(ans['z']) >= 3 and any(ans['losses']), "failed exact check: ans and min(ans['z']) >= 3 and any(ans['losses'])")
    require(ans['z'] == [165,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445]
            and ans['losses'] == [0]*16+[16] and ans['deficit'] == 268435456,
            'the exact 17-row valuation countermodel')
    require(floors([1,1,3])[0]['z'] == [3,5,8], 'ordinary countermodel')
    require(floors([1,1,1,1,4], mode='odd', cutoff=3)[0]['z'] == [7,11,17,25,37],
            'odd countermodel')
    defect = dict(e=e165, **ans)
    print('VALUATION COUNTERMODEL', json.dumps(defect), flush=True)
    family = []
    for ell, marks in [(5, [0, 3]), (5, [0, 4]), (17, [6, 13]), (17, [2, 16]), (65, [16, 19])]:
        e = lane(ell, marks)
        row = dict(ell=ell, marks=marks, K=len(e))
        for mode in (0, 1, 2):
            row[str(mode)], _ = compiled(e, mode)
        require(row['0']['residue_counts'] == {0:25*ell,1:17*ell,2:8*ell,5:ell}
                and (row['0']['min'], row['0']['max']) == (25,68)
                and row['1']['empty'] and row['2']['empty'], 'the stated five lane tests')
        print('LANE', json.dumps(row), flush=True)
        family.append(row)
    k, E = (47468, 75235)
    r = [int(i in {1, 5, 6, 11}) for i in range(k)]
    e = [(E * (i + 1) + k - 1) // k - (E * i + k - 1) // k + r[(i + 1) % k] - r[i] for i in range(k)]
    fixture = json.loads((ASSETS / 'critical_floor.json').read_text())
    checked = replay(e, fixture, 0)
    require((checked['min'],checked['max']) == (8895481,26327255)
            and checked['residue_counts'] == {0:17113,1:16681,2:6841,3:6831,5:1,6:1},
            'complete critical floor witness')
    critical = {'row_replay': checked}
    for mode in (() if quick else (0, 1, 2)):
        critical[str(mode)], z = compiled(e, mode)
        require(critical[str(mode)]['sweeps'] == [405040,63420,16681][mode],
                'critical scalar stopping lap')
        require(z == fixture if mode == 0 else critical[str(mode)]['empty'],
                'critical greatest floor or empty projection')
        if z is not None:
            (OUTPUT / f'critical_floor_{mode}.json').write_text(json.dumps(z) + '\n')
        print('CRITICAL', mode, json.dumps(critical[str(mode)]), flush=True)
    e = [1, 1, 3]
    d, nums = source(e)
    q = 1 << sum(e)
    rho = [n * pow(d, -1, q) % q for n in nums]
    carries = [((rho[(i + 1) % len(e)] << v) - 3 * rho[i] - 1) // q for i, v in enumerate(e)]
    require((rho, carries) == ([23, 19, 29], [-1, 0, 3]), 'failed exact check: (rho, carries) == ([23, 19, 29], [-1, 0, 3])')
    result = dict(valuation_countermodel=defect, lanes=family, critical=critical, least_residue_countermodel=dict(e=e, rho=rho, carries=carries))
    (OUTPUT / 'attack_repairs.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()

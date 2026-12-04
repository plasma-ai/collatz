"""Rerunnable native source-window evidence, including complete fixed-head cells.

The Python cover uses unbounded integers and Fractions. Compiled native replay
uses checked unsigned 128-bit arithmetic and GMP on overflow. Sources and
targets passed to C are restricted to positive odd 64-bit integers. Build and
replay products stay in the evidence owner's ignored output directory.
"""
import json
import os
from pathlib import Path
import shlex
import subprocess

from .blocks import B, require
from .source_windows import windows, check_small
from .source_windows_many import windows_many, verify_small
from .bellman_checks import (
    controls_and_profiles, test_family_cutoffs, certify_counterexamples,
    retained_originals, unpaid_fibre,
)
from .arithmetic_checks import check_arithmetic_interfaces

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output' / 'source_windows'


def compile_replays():
    OUT.mkdir(parents=True, exist_ok=True)
    flags = shlex.split(subprocess.run(
        ['pkg-config', '--cflags', '--libs', 'gmp'], check=True,
        text=True, capture_output=True).stdout)
    compiler = shlex.split(os.environ.get('CC', 'cc'))
    for name, source, extra in (
        ('two', 'window_replay.c', []),
        ('many', 'window_replay_many.c', []),
        ('many64', 'window_replay_many.c', ['-DFAST_BITS=64']),
    ):
        subprocess.run(compiler + ['-O3', '-std=c11'] + extra +
                       [str(HERE/'util'/source), '-o', str(OUT/name)] + flags,
                       check=True)
    subprocess.run([str(OUT/'two'), '--selftest'], check=True)
    # The final odd uint64 value must terminate a row when x += 2 wraps.
    edge = OUT/'uint64_edge.txt'
    edge.write_text(f'{2**64-1} {2**64-1} 0 0\n')
    for name in ('two', 'many'):
        argv = [str(OUT/name), str(2**64-1), str(edge)]
        if name == 'many':
            argv.append('1')
        run = subprocess.run(argv, check=True, text=True, capture_output=True,
                             timeout=10)
        report = run.stdout.splitlines()[-1].split()
        require(report[0] == 'DONE', 'maximum uint64 row terminates')
        require(int(report[report.index('tested')+1]) == 1,
                'maximum uint64 row visits its sole original exactly once')


def query(z, U, J, name, expected=None, expected_entries=None, forced=False):
    require(1 < z < 2**64 and z % 2 == 1, '64-bit positive odd target')
    require(1 < U <= z and U < 2**64, 'original-source cutoff')
    ws = [r for h in range(1,U.bit_length())
          for r in (windows(z,U,h) if J == 2 else windows_many(z,U,h,J))]
    total = sum(r['candidates'] for r in ws)
    if expected_entries is not None:
        require(total == expected_entries, 'exact candidate-cover count')
    path = OUT/(name+'.txt')
    path.write_text(''.join(f"{r['lo']} {r['hi']} {r['T']} {r['A']}\n" for r in ws))
    exe = 'many64' if forced else 'two' if J == 2 else 'many'
    argv = [str(OUT/exe),str(z),str(path)]
    if exe != 'two':
        argv.append(str(J))
    print(f'  native query J={J}, endpoint={z}, cutoff={U}, entries={total}',flush=True)
    run = subprocess.run(argv,check=True,text=True,capture_output=True)
    (OUT/(name+'_replay.txt')).write_text(run.stdout)
    lines = run.stdout.splitlines()
    require(bool(lines) and lines[-1].startswith('DONE '), 'native replay exhausted its input')
    report = lines[-1].split()
    require(int(report[report.index('rows')+1]) == len(ws), 'every cover row replayed')
    require(int(report[report.index('tested')+1]) == total, 'every candidate entry replayed')
    hits = sorted(set(int(s.split()[1]) for s in lines if s.startswith('HIT ')))
    for x in hits:
        require(x <= U, 'returned original obeys cutoff')
        n = x
        for _ in range(J):
            n = B(n)
            require(n >= x, 'returned prefix remains unpaid against original')
        require(n == z, 'returned native endpoint')
    if expected is not None:
        require(hits == expected, 'complete native fibre equals stated list')
    if forced:
        require(int(report[report.index('fallbacks')+1]) > 0, 'GMP fallback was exercised')
    print('  '+lines[-1],flush=True)
    return hits


def checks(quick):
    check_small(10 if quick else 12)
    verify_small(8 if quick else 10,3)
    controls_and_profiles()
    require(test_family_cutoffs()['cases'] == 2019, 'family-cutoff domain')
    certify_counterexamples()
    require(len(retained_originals()) == 17, 'original, witness and control families')
    require(len(check_arithmetic_interfaces()) == 17, 'residue, time and interval calibrations')
    compile_replays()
    for z in (17,91,283,395):
        for J in (1,2,3,4):
            expected = unpaid_fibre(z,z,J)
            query(z,z,J,f'small_{z}_{J}',expected)
    x = 4934522710657
    z = B(B(B(x)))
    hits = query(z,x,3,'fourteen_boundary_original')
    require(x in hits, 'internally descending fourteen-boundary source recovered')
    query(z,x,3,'forced_fallback',hits,forced=True)
    if quick:
        print('  Reduced coverage: full-cutoff large-target exclusions not run.',flush=True)
        return
    data = json.loads((HERE/'assets'/'source_queries.json').read_text())
    expected_groups = {'four_targets':8,'orbit_mergers':24,'common_heads':8}
    require(len(data) == 40, 'exact finite query domain')
    for group,count in expected_groups.items():
        require(sum(r['group'] == group for r in data) == count, 'query group coverage')
    for i,r in enumerate(data):
        if r['group'] == 'orbit_mergers':
            tail = [r['z']]
            for _ in range(16-r['J']):
                tail.append(B(tail[-1]))
            require(tail == r['tail'] and min(tail) == r['U'], 'actual original-source tail cutoff')
        else:
            require(r['U'] == r['z'], 'full original-source cutoff')
        hits = query(r['z'],r['U'],r['J'],f'full_{i}',r['expected'],r['candidates'])
        if r['group'] == 'common_heads' and r['J'] == 1:
            for x in hits:
                n,first = x,None
                for j in range(1,17):
                    n = B(n)
                    if n < x and first is None:
                        first = j
                require(first == 16, 'common-head fibre source pays first at sixteen')

"""Reproduce finite record clocks, excursion cylinders and binary macro floors.

Full coverage: all starts below 2**24 with every boundary path continued to 1;
independent exact first-exit identities through cutoff 512 for three native
maps; the specified odd, repeated, mixed and joined excursion families;
all binary macro cylinders through 16 blocks. Python integers are exact.
The C99 record enumerator checks uint64 and time limits; logarithmic rankings
and exploratory threshold classifications use floating point and are only
numerical observations. Exact witnesses are replayed independently in Python.
Needs the repository Python environment and cc; about 0.4 GiB and under a
few minutes on an ordinary workstation. --quick limits the C bound to 2**12
and binary macro depth to 8, explicitly reducing coverage. No finite check
proves a uniform floor, matched FAST, or Collatz boundedness.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import subprocess

from tools import Checker, evidence_parser
from util import clock_audit, ge_bin

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def exact_only(value):
    if isinstance(value, dict):
        return {key: exact_only(item) for key, item in value.items()
                if not isinstance(item, float)}
    if isinstance(value, list):
        return [exact_only(item) for item in value]
    return value


def clock_census(quick):
    binary = OUTPUT / 'record_clock'
    subprocess.run(['cc', '-std=c99', '-O3', '-Wall', '-Wextra',
                    str(HERE / 'util' / 'record_clock.c'), '-lm', '-o', str(binary)],
                   check=True)
    result = subprocess.run([str(binary), '12' if quick else '24', 'full'],
                            check=True, text=True, capture_output=True)
    (OUTPUT / 'record_clock.txt').write_text(result.stdout)
    rows = []
    for line in result.stdout.splitlines():
        tokens = line.split()
        label = tokens.pop(0) if '=' not in tokens[0] else 'counts'
        fields = {}
        for token in tokens:
            key, value = token.split('=')
            if key != 'ratio':
                fields[key] = int(value)
        rows.append({'label': label, 'fields': fields})
    wanted = json.loads((HERE / 'assets' / 'record_clock.json').read_text())
    if quick:
        actual = [row for row in rows if row['label'] == 'H']
        expected = [row for row in wanted
                    if row['label'] == 'H' and row['fields']['q'] <= 12]
        require(actual == expected, ('reduced dyadic clocks', actual, expected))
    else:
        require(rows == wanted, 'record enumeration differs from retained integer witnesses')


def excursion_checks():
    clock_audit.main()
    result = exact_only(json.loads((OUTPUT / 'clock_audit.json').read_text()))
    wanted = json.loads((HERE / 'assets' / 'clock_audit.json').read_text())
    require(result == wanted, 'exact excursion witnesses or small-map identities differ')


def binary_checks(quick):
    depth = 8 if quick else 16
    ge_bin.main(depth)
    result = exact_only(json.loads((OUTPUT / 'ge_bin.json').read_text()))
    wanted = json.loads((HERE / 'assets' / 'ge_bin.json').read_text())
    wanted['finite'] = wanted['finite'][:depth]
    require(result == wanted, 'binary macro cylinders differ from retained finite witnesses')


def main():
    args = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    if args.quick:
        print('REDUCED COVERAGE: starts below 2**12 and binary macro depth 8.')
    checks = [('record enumeration and boundary continuation', lambda: clock_census(args.quick)),
              ('direct clocks and guarded excursion families', excursion_checks),
              ('complete finite binary macro cylinders', lambda: binary_checks(args.quick))]
    with (OUTPUT / 'details.txt').open('w') as details:
        for name, check in checks:
            try:
                with redirect_stdout(details):
                    check()
            except Exception as error:
                checker.check(name, False, repr(error))
            else:
                checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

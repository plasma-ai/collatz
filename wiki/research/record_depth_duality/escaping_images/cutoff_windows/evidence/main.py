"""Exact cutoff windows, native narrow paths and scoped counterexamples.

Default: complete dyadic exit censuses q=1..30 for all three native maps;
all-cutoff envelopes and maximum classes through 2**18; finite-tail equality
through 4096; narrow cylinders to length 40; native narrow scans below 2**16;
the stated symbolic families. Uses exact Python integers/Fractions and a C99
compiler. C arithmetic stays in signed 64-bit range on these inputs, exit
lengths are checked before 16-bit storage. Peak memory about 2 GiB, runtime
several minutes. --quick restricts the C census to q<=12 and omits envelopes,
large maximum-class scans, and real swap enumeration; it is not full evidence.
No finite check proves cofinal logarithmic escape or the matching FAST floor.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import subprocess

from tools import Checker, evidence_parser
from util import attack_tests, cutoff_envelope, fast_reset, press_cohorts, press_tail_charge

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'


def require(ok, detail='failed exact obligation'):
    if not ok:
        raise ValueError(detail)


def census(quick):
    binary = OUTPUT / 'hexit'
    subprocess.run(['cc', '-std=c99', '-O2', str(HERE/'util'/'hexit.c'),
                    '-o', str(binary)], check=True)
    for a, c, label in ((3, 1, '3p1'), (3, -1, '3m1'), (5, 1, '5p1')):
        expected = [tuple(map(int, line.split())) for line in
                    (HERE/'assets'/f'dyadic_{label}.txt').read_text().splitlines()]
        require([row[0] for row in expected] == [1 << q for q in range(1, 31)])
        rows = expected[:12] if quick else expected
        result = subprocess.run([str(binary), str(a), str(c),
                                 *[str(row[0]) for row in rows]],
                                check=True, text=True, capture_output=True)
        actual = [tuple(map(int, line.split())) for line in result.stdout.splitlines()]
        require(actual == rows, (label, actual, rows))
        # Independent direct traversal checks every start at q<=8, retaining cycles.
        for Y, H, count, arg, exit_value in rows[:8]:
            times = []
            for source in range(1, Y):
                v, time, seen = source, 0, set()
                while v < Y and v not in seen:
                    seen.add(v)
                    v = attack_tests.step(v, a, c)
                    time += 1
                if v >= Y:
                    times.append((time, source, v))
            maximum = max((t for t, _, _ in times), default=0)
            witness = next(((x, v) for t, x, v in times if t == maximum), (0, 0))
            require((H, count, arg, exit_value) == (maximum, len(times), *witness))
        print(f'exact census {label}: q=1..{len(rows)}')


def narrow(quick):
    for a in (3, 5):
        for z in (1, 2, 3, 7, 31, 257, 65537):
            attack_tests.cylinder_counts(z, a)
    for a, c in ((3, 1), (5, 1), (3, -1)):
        row = attack_tests.narrow_native(1 << (12 if quick else 16), a, c)
        if not quick:
            expected = {(3, 1): (18, 20214, 9109), (5, 1): (17, 15070, 5887),
                        (3, -1): (24, 40287, 21509)}
            require(row == expected[a, c], (a, c, row))
    require(attack_tests.step(5, 3, -1) == attack_tests.step(14, 3, -1) == 7)
    if not quick:
        rows = attack_tests.nested()
        require(rows[-1]['nested_factors'] == list(range(203, 194, -1)))
        require(rows[-1]['exact_real_variants'] == 4096)


def envelopes():
    expected = {12: (56, 2049, 77), 13: (16, 4617, 26), 14: (26, 8193, 45),
                15: (43, 19683, 54), 16: (53, 47979, 88),
                17: (56, 125253, 56), 18: (56, 131073, 81)}
    for a, c in ((3, 1), (3, -1), (5, 1)):
        rows = cutoff_envelope.run(1 << 18, a, c)
        if (a, c) == (3, 1):
            for row in rows:
                if row['q'] in expected:
                    require((row['min_H'], row['min_cut'], row['dyadic_H']) == expected[row['q']])
                if row['q'] in (13, 18):
                    budget = row['budgets'][4]
                    require((budget['dedup_interval_mass'], budget['bad_cut_count']) ==
                            {13: (15332, 520), 18: (212303, 84998)}[row['q']])
        (OUTPUT/f'envelope_{a}_{c}.json').write_text(json.dumps(rows, indent=2)+'\n')


def classes(quick):
    if quick:
        for a, c in ((3, 1), (3, -1), (5, 1)):
            records = press_cohorts.records_to_cap(4096, a, c)
            for m in (8, 16, 32, 48, 64):
                rows = press_cohorts.cohorts(records, m)
                require(press_tail_charge.tail_union(4096, a, c, m) ==
                        press_tail_charge.cohort_union(4096, rows))
                press_tail_charge.check_prefixes(4096, a, c, m, rows)
        return
    press_tail_charge.main()
    report = json.loads((OUTPUT/'press_tail_charge.json').read_text())
    wanted = {10: 134, 11: 1024, 12: 2048, 13: 520, 14: 0, 15: 0,
              16: 16748, 17: 59716, 18: 84998}
    for row in report['cohort_mass']:
        if row['C'] == 4:
            require(row['mass'] == row['union'] == wanted[row['q']])
        if row['q'] == 14 and row['C'] == 2:
            require((row['mass'], row['union'], row['cohort_count']) == (8978, 7772, 2))
    crossing = report['matched_crossing']['components']
    require(len(crossing) == 1 and not crossing[0]['single_cohort'])
    require(crossing[0]['left'] == 65536 and crossing[0]['right'] == 131072)
    require(crossing[0]['cohort_count'] == 2)
    require(crossing[0]['greedy_cover'] ==
            [[65536, 125252, 13137, 125252, 38546],
             [122714, 131072, 12591, 131072, 122714]])
    # Complete control maximum classes, with all chosen actual prefixes checked.
    for a, c in ((3, -1), (5, 1)):
        records = press_cohorts.records_to_cap(1 << 18, a, c)
        for m in (8, 16, 32, 48, 64):
            rows = press_cohorts.cohorts(records, m)
            press_tail_charge.check_prefixes(1 << 18, a, c, m, rows)


def main():
    args = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    tests = [('three-map dyadic census', lambda: census(args.quick)),
             ('narrow cylinders and exact native witnesses', lambda: narrow(args.quick)),
             ('finite-tail equality, maximum classes and charge barriers', lambda: classes(args.quick)),
             ('distinct valuation reset family', fast_reset.main)]
    if not args.quick:
        tests.append(('complete all-cutoff envelopes', envelopes))
    else:
        print('REDUCED COVERAGE: see the module docstring; no full-census warrant.')
    with (OUTPUT/'details.txt').open('w') as details:
        for name, test in tests:
            try:
                with redirect_stdout(details):
                    test()
            except Exception as error:
                checker.check(name, False, repr(error))
            else:
                checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

#!/usr/bin/env python3
"""Evidence for L238 (certified wedge census pin).

What this checks
----------------
Re-runs both preserved census implementations under `util/` (maintained,
never re-derived, per the corpus law; provenance is the origin commit)
and pins the statement's aggregates independently in this wrapper:

1. `route4_exact.py` -- implementation #1 with the D1/D2
   certificate-hygiene repairs (asserts throughout: fuzz budget,
   wraparound guard, range completeness, per-row Kmax agreement).
   Pass = exit 0 AND the regenerated `route4_census.json`
   byte-identical (sha256) to the pinned artifact of record. The
   verified regeneration then stands in for the frozen upstream
   artifact `census_third.py` expects at `../hail_mary/`.
2. `census_third.py` -- implementation #3, the independent code
   path (own constants, geometry, proxy, enumerator, certificates).
   Pass = exit 0 AND the final banner `ALL THIRD-IMPLEMENTATION
   CHECKS PASSED -- kill test GREEN` (cell-for-cell agreement,
   corner enclosures, U-band gap bar > 1e-3).
3. Wrapper pins on `census_third.json`: per-m cell counts
   7/18/35/60/103/173/282/453/737/1187/1903/3044/4868/7795, total
   20,665; the seven exact m = 92 (K, A) pairs of the statement;
   min U-band decision gap > 1e-3.

The legs run inside `output/` on copies of the frozen scripts (each
writes its JSON next to itself); the staged run tree (script copies
and the ~7 MB census artifacts) is deleted at the end of a
successful run, leaving a small run summary. Both legs run unseeded
self-tests, so stdout is not byte-reproducible run to run;
conclusions and the census bytes are.

Exit 0 iff every check passes.

Runtime: ~7-8 min (--quick and full are identical: the census is
the registered object and is not scalable).
"""

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'

# the only identity of the ~7 MB census artifact of record, which the
# repository does not hold; the regenerated census must reproduce it
CENSUS_SHA = 'eca189d42273b9e6717de118295518a1cc89307465d87d4a436da44100256bca'
THIRD_BANNER = 'ALL THIRD-IMPLEMENTATION CHECKS PASSED -- kill test GREEN'

COUNTS = {92: 7, 93: 18, 94: 35, 95: 60, 96: 103, 97: 173, 98: 282,
          99: 453, 100: 737, 101: 1187, 102: 1903, 103: 3044,
          104: 4868, 105: 7795}
TOTAL = 20665

# the seven m = 92 cells of the statement, (K, A) exact
M92_CELLS = [
    (205632218873398596256, 325919355854421968365),
    (210272501132695522712, 333274029228169241398),
    (233076352079809768209, 369417277851379941798),
    (237716634339106694665, 376771951225127214831),
    (260520485286220940162, 412915199848337915231),
    (283324336233335185659, 449058448471548615631),
    (287964618492632112115, 456413121845295888664),
]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_leg(script, cwd):
    return subprocess.run(
        [sys.executable, script],
        cwd=cwd,
        env={'PATH': '/usr/bin:/bin'},
        capture_output=True,
        text=True,
    )


def main():
    parser = evidence_parser(
        'Evidence for L238 (certified wedge census pin).'
    )
    parser.parse_args()

    checker = Checker()

    # stage a clean run tree: the legs write next to themselves
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'cen1').mkdir(parents=True)
    (OUT / 'hail_mary').mkdir()
    for script in ('route4_exact.py', 'census_third.py'):
        shutil.copy(HERE / 'util' / script, OUT / 'cen1' / script)

    summary = []

    # leg 1: implementation #1, D1/D2-repaired (~3.5 min)
    proc = run_leg('route4_exact.py', OUT / 'cen1')
    tail = (proc.stdout or '').strip().splitlines()[-3:]
    checker.check(
        'route4_exact.py: exit 0 (asserts incl. D1 fuzz budget, '
        'D2 wraparound guard)',
        proc.returncode == 0,
        f'rc={proc.returncode}; tail={tail}; err={proc.stderr[-300:]}',
    )
    summary.append(f'route4_exact.py: rc={proc.returncode}')

    census = OUT / 'cen1' / 'route4_census.json'
    regen_sha = sha256(census) if census.exists() else '(missing)'
    checker.check(
        'regenerated route4_census.json byte-identical to the '
        'artifact of record',
        regen_sha == CENSUS_SHA,
        f'sha256={regen_sha}',
    )
    summary.append(f'route4_census.json sha256={regen_sha}')

    if checker.passed:
        # the hash-verified regeneration IS the frozen upstream
        # artifact; census_third.py reads it at ../hail_mary/
        shutil.copy(census, OUT / 'hail_mary' / 'route4_census.json')

        # leg 2: implementation #3, independent code path (~3.5 min)
        proc = run_leg('census_third.py', OUT / 'cen1')
        tail = (proc.stdout or '').strip().splitlines()[-3:]
        checker.check(
            f'census_third.py: exit 0 and "{THIRD_BANNER}"',
            proc.returncode == 0 and any(
                THIRD_BANNER in line
                for line in (proc.stdout or '').splitlines()
            ),
            f'rc={proc.returncode}; tail={tail}; err={proc.stderr[-300:]}',
        )
        summary.append(f'census_third.py: rc={proc.returncode}; '
                       f'{" | ".join(tail)}')

    # wrapper pins on the independent implementation's artifact
    third = OUT / 'cen1' / 'census_third.json'
    if checker.passed and third.exists():
        data = json.loads(third.read_text())
        rows = data['census']
        got_counts = {int(m): rows[m]['count'] for m in rows}
        checker.check('per-m cell counts match the statement',
                      got_counts == COUNTS, f'got {got_counts}')
        checker.check('total 20,665 cells',
                      sum(got_counts.values()) == TOTAL)
        got_m92 = sorted((c['K'], c['A']) for c in rows['92']['cands'])
        checker.check('the seven exact m = 92 (K, A) pairs match',
                      got_m92 == sorted(M92_CELLS), f'got {got_m92}')
        checker.check('min U-band decision gap > 1e-3',
                      data['min_gap_U_band'] > 1e-3,
                      f'got {data["min_gap_U_band"]}')
    else:
        checker.check('census_third.json present for wrapper pins',
                      False, 'prior leg failed or artifact missing')

    (OUT / 'run_summary.txt').write_text('\n'.join(summary) + '\n')
    if checker.passed:
        for staged in ('cen1', 'hail_mary'):
            shutil.rmtree(OUT / staged, ignore_errors=True)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

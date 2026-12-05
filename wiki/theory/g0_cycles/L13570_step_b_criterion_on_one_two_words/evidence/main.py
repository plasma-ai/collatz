"""Evidence for L13570: the criterion for step B on words of 1s and 2s.

Run from the repository root with uv run --no-sync python <this path>.
The program runs three sets of programs as they were written and
compares what they print with the figures kept here.

1. A second reader's programs, util/classes.c and util/word_checks.py,
   unchanged. classes.c is built with the C compiler found as cc and
   scans every nonzero class t of a word for J(t) < 1. word_checks.py
   lists the words of 1s and 2s with positive conductor up to length 20
   by necklaces, checks on each that no state is below 1, builds the
   witnesses that the criterion predicts, and requires the scan to find
   exactly their classes on all 647 necklaces up to length 14 and on
   seven further words of lengths 15 to 22: 8,791,074,538 classes.
2. The check of the working text that the claim follows,
   assets/focused_report/j03_onetwo.py with jlib.py, unchanged: an exact
   search for witnesses by their forcing, compared with the criterion on
   the 26,367 necklaces up to length 20. Its output must equal the two
   kept outputs, apart from their lines of run time.
3. The class scans of a further reader's program,
   verify/focused_report_2/refcheck.py, unchanged, through the driver
   util/class_scans.py, which runs no other part of that program. They
   test every class, the zero class included, on each of the 78 words up
   to length 7 and on five longer words, the longest of length 24, and
   require the classes with J(t) < 1 to be the zero class and the
   classes of the predicted witnesses.

Arithmetic is exact: Python integers and fractions, and unsigned 64-bit
integers in classes.c for conductors below 2^32. The second set uses
numpy int64 in one scan, for conductors at most 2,000,000, and rechecks
its minimum exactly. Build products go to the ignored folder output/
beside this file. The full run takes about a minute; there is no
reduced run. Needs a C11 compiler on PATH as cc, and numpy from the
repository's evidence group.

Not checked here: any word with a letter above 2; any class of a word
longer than 24; the criterion on a word longer than 20, apart from four
single words. The proof page carries the statement for every length.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'
KEPT = HERE / 'assets' / 'focused_report'
OUTPUT = HERE / 'output'

# what util/word_checks.py prints, line by line
READER_LINES = (
    'criterion census 26367 6318 (Fraction(2057990509, 686321335), 18)',
    'class scan 647 3619868462 383',
    'class scan 1 19205524 1',
    'class scan 1 225388734 4',
    'class scan 1 5077564 0',
    'class scan 1 149450422 0',
    'class scan 1 985222180 0',
    'class scan 1 808182894 0',
    'class scan 1 2978678758 0',
    'control 295 5 (Fraction(66, 59), 27)',
    'matching pairs with multiplicity 190461',
)
CLASSES_SCANNED = 8_791_074_538
WITNESSES_FOUND = 388

# the two runs of the kept check, with their arguments and kept outputs
KEPT_RUNS = (
    (('1', '14', '2000000'), 'j03_onetwo_1_14.txt'),
    (('15', '20', '1000000'), 'j03_onetwo_15_20.txt'),
)
KEPT_TOTALS = (
    'TOTAL 647 holders 220 criterion mismatches 0 witness-structure failures 0 '
    'words with a state < 1 0 brute-checked 301 brute disagreements 0',
    'TOTAL 25720 holders 6098 criterion mismatches 0 witness-structure failures 0 '
    'words with a state < 1 0 brute-checked 0 brute disagreements 0',
)

# what util/class_scans.py prints, line by line
FURTHER_LINES = (
    'words to length 7 78 121',
    'classes 1222 47 [0, 21]',
    'batched 1222 47 [0, 21]',
    'classes 112221122211222 2428309 [0]',
    'batched 112221122211222 2428309 [0]',
    'classes 111122222222122 19205525 [0, 708588]',
    'batched 111122222222122 19205525 [0, 708588]',
    'classes 11111111122222222222222 43295774645 [0]',
    'classes 112122221121222211212222 267326277407 [0]',
    'classes 122212221222122212221222 4115616974623 [0, 18596183472, '
    '29386561536, 46438023168, 73383542784, 115964116992, 1555124262837]',
)


def run(argv: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """Run one command and capture its two streams as text."""
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True, check=False)


def without_time(text: str) -> list[str]:
    """Return the lines of an output of the kept check, less its run time."""
    return [line for line in text.splitlines() if not line.startswith('time ')]


def check_reader(checker: Checker) -> None:
    """Build the class scan and run the reader's word checks as written."""
    # build the scan where the reader's program looks for it
    build = OUTPUT / 'tmp'
    build.mkdir(parents=True, exist_ok=True)
    compiler = shutil.which('cc')
    if not checker.check('a C compiler is found as cc', compiler is not None):
        return
    built = run(
        [str(compiler), '-O3', '-std=c11', str(UTIL / 'classes.c'), '-o', 'tmp/classes'],
        OUTPUT,
    )
    if not checker.check('classes.c builds', built.returncode == 0, built.stderr[-400:]):
        return

    # run the reader's program by the command of its report
    done = run([sys.executable, '-I', '-B', str(UTIL / 'word_checks.py')], OUTPUT)
    checker.check('word_checks.py exits 0', done.returncode == 0, done.stderr[-400:])
    lines = tuple(done.stdout.splitlines())
    checker.check(
        'word_checks.py prints the eleven kept lines',
        lines == READER_LINES,
        ' | '.join(lines),
    )

    # the totals that the claim card quotes
    scans = [line.split() for line in lines if line.startswith('class scan ')]
    classes = sum(int(fields[3]) for fields in scans)
    witnesses = sum(int(fields[4]) for fields in scans)
    checker.check(
        'the scans cover 8,791,074,538 nonzero classes and find 388 witnesses',
        (classes, witnesses) == (CLASSES_SCANNED, WITNESSES_FOUND),
        f'{classes} classes, {witnesses} witnesses',
    )


def check_kept(checker: Checker) -> None:
    """Run the kept check as it stands and compare with its kept outputs."""
    for (arguments, name), total in zip(KEPT_RUNS, KEPT_TOTALS, strict=True):
        label = f'kept check, lengths {arguments[0]} to {arguments[1]}'
        done = run(
            [sys.executable, '-I', '-B', str(KEPT / 'j03_onetwo.py'), *arguments],
            OUTPUT,
        )
        checker.check(f'{label}: exits 0', done.returncode == 0, done.stderr[-400:])
        printed = without_time(done.stdout)
        checker.check(
            f'{label}: output equals the kept output',
            printed == without_time((KEPT / name).read_text()),
        )
        checker.check(f'{label}: no mismatch in its total line', total in printed)


def check_further(checker: Checker) -> None:
    """Run the class scans of the further reader's program through the driver."""
    done = run([sys.executable, '-I', '-B', str(UTIL / 'class_scans.py')], OUTPUT)
    checker.check('class_scans.py exits 0', done.returncode == 0, done.stderr[-400:])
    lines = tuple(done.stdout.splitlines())
    checker.check(
        'class_scans.py prints the ten kept lines',
        lines == FURTHER_LINES,
        ' | '.join(lines),
    )

    # the two ways of scanning agree where both run
    direct = {line[8:] for line in lines if line.startswith('classes ')}
    batched = [line[8:] for line in lines if line.startswith('batched ')]
    checker.check(
        'the batched scan finds the classes of the direct scan on three words',
        len(batched) == 3 and all(found in direct for found in batched),
    )


def main() -> int:
    """Run the three sets of programs and return the Checker verdict."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    OUTPUT.mkdir(parents=True, exist_ok=True)

    # the programs check by assertions, so the child must keep them
    kept = run([sys.executable, '-I', '-B', '-c', 'assert False'], OUTPUT)
    checker.check('the child interpreter keeps assertions', kept.returncode != 0)

    check_reader(checker)
    check_kept(checker)
    check_further(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

#!/usr/bin/env python3
"""Reruns the programs behind L13571, L13572, L13573 and L13574 and checks what they print.

The four claims come from the closing text of working notes, as two readers
checked and repaired it. No program here is the card author's. The evidence
is the two readers' programs and six scripts of the notes, kept as they were
written; this entry point starts each in a process of its own, requires exit
status 0, and compares what it prints with the lines the pages quote.

The readers' programs and the notes' scripts check with bare assertions. So
each is started with an explicit interpreter command line, which does not
pass on -O, and in isolated mode, which ignores PYTHONOPTIMIZE: the
assertions run whatever the options of this entry point.

Checks:

1. verify/focused_readings/audit.py, the first reader's program (run as
   `python -I -B -S audit.py`): exit status 0 and its 32 lines of output,
   whole. Its seven parts are the foundations and the integer certificates
   (basic), the slice of L13571 (crossing, half_counts), the cofactor counts
   of L13572 (fences), the pinning law of L13573 (pins), the two-run words
   of L411 (blocks) and the cells of L13574 (mirror).
2. verify/focused_readings/refcheck.py, the second reader's program (run as
   `python -I -B -S refcheck.py`): exit status 0 and its 12 lines of
   output, whole. Its parts are phase (L13571), fence_pin (L13572 and
   L13573), mirror (L13574) and class_scan (a fifth item, on another
   result).
3. assets/focused_readings/certs.py: the integer certificates K1 to K6 and
   the decimal displays that the closing text quotes.
4. assets/focused_readings/misc_exact.py: the two exact lower bounds of the
   cofactor fence and the largest ratios of clause (c) of the pinning law.
5. assets/focused_readings/shadow_check.py: the identity behind L13574 on
   3000 random words, and its pinned form on 4800.
6. assets/focused_readings/pin_census.py 300 400 20000: clause (c) of the
   pinning law on the 45150 cells with A <= 300. The script's other parts
   rest on a run of the notes that is not kept, and are not checked.
7. assets/focused_readings/brute_census.py 24 (left out with --quick): the
   carry is injective on every cell with 2 <= A <= 24, and no word closes
   on the 16 strip cells there.
8. assets/focused_readings/fence_check.py (left out with --quick): the
   count c(Delta/5) = 10 and the closing count 0 on the cells (5r, 3r),
   r = 1, ..., 10, and five more cofactor counts.

Arithmetic: the readers' programs use integers, fractions and rational
enclosures of logarithms. The notes' scripts decide their checks in exact
integers; fence_check.py and brute_census.py hold carries in 64-bit numpy
integers, below 2^62 by the scripts' own guard; the decimals they print are
displays.

What no check reaches: no nontrivial positive cycle of the shortcut map is
known, so the equivalences of L13571 with L526 cannot be met on one. The
runs test the steps of the proofs and the cells where the statements are
finite; the pages say which.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

Runtime: about two minutes; --quick takes about half a minute.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = pathlib.Path(__file__).resolve().parent
RECORD = HERE / 'verify' / 'focused_readings'
NOTES = HERE / 'assets' / 'focused_readings'

AUDIT_OUTPUT = (
    'slice 166860 13387581 18567/29428',
    'two-half cofactor 10 3',
    'two-half strip cells 24',
    'minima 5 3 5 28 [(1, 3, 1), (5, 2, 1), (19, 5, 3), (23, 5, 3)]',
    'cofactor slice 10 3',
    'minima 5 3 1 5 [(1, 2, 1)]',
    'minima 3 2 -1 5 [(1, 1, 1), (5, 3, 2)]',
    'minima 11 7 -1 35 [(1, 1, 1), (5, 3, 2), (17, 11, 7)]',
    'cofactor ratio floor in millionths 486 306 2160276514532540',
    'cofactor ratio floor in millionths 62 36 38784693',
    'cofactor ratio floor in millionths 30 18 15869944',
    'cofactor ratio floor in millionths 40 24 26000151',
    'cofactor ratio floor in millionths 50 30 39041975',
    "pin 131341 {1: 330749, -1: 5077796} [(1, 1)] [(-1, (1, 1)), (1, (233, 147)), ('interior', (84, 53))]",
    'large pin 24727 15601 285817586',
    'large pin 50508 31867 1462137654',
    "two runs 10 [('0', '1')]",
    "two runs 110 [('0', '1'), ('01', '1')]",
    'two runs 11110111000 []',
    "blocks 3175 3165 648984 [('0', '01'), ('011', '1')]",
    'interval in units 1e-10 6309297535 6309297536',
    'interval in units 1e-10 6309287964 6309287965',
    'interval in units 1e-10 500422912 500422913',
    'interval in units 1e-10 5807795407 5807795408',
    'interval in units 1e-10 1271307450 1271307451',
    'interval in units 1e-10 623237742 623237743',
    'interval in units 1e-10 147718639 147718640',
    'interval in units 1e-10 290494055 290494056',
    'interval in units 1e-10 455659970 455659971',
    'inside reflected window 1 74 1584963500794 1000001000074 1000000',
    'inside reflected window 5 274 6339853003705 4000002000548 2000000',
    'inside reflected window 17 546 77663173541341 49000007003822 7000000',
)

REFCHECK_OUTPUT = (
    'cycles 5 [(1, 3, 1), (5, 2, 1), (19, 5, 3), (23, 5, 3)]',
    'cycles 1 [(1, 2, 1)]',
    'cycles -1 [(1, 1, 1), (5, 3, 2), (17, 11, 7)]',
    'mirror 1000000 546 77663173541341 49000007003822 7000000',
    'mirror 2000003 567 310653604106265 196000602004431 14000021',
    'classes 1222 47 [0, 21]',
    'classes 112221122211222 2428309 [0]',
    'classes 111122222222122 19205525 [0, 708588]',
    'classes 11111111122222222222222 43295774645 [0]',
    'classes 112122221121222211212222 267326277407 [0]',
    'classes 122212221222122212221222 4115616974623'
    ' [0, 18596183472, 29386561536, 46438023168, 73383542784, 115964116992, 1555124262837]',
    'all assertions passed',
)

CERTS_LINES = (
    'K1-K6 hold (exact)',
    '1 - h2(4/7)      = 0.0147718640',
    '1 - h2(3/5)      = 0.0290494055',
    '1 - h2(5/8)      = 0.0455659971',
    '1 - h2(log_3 2)  = 0.0500444728',
    'X0=200000: kappa_1 = 0.630928796411 (log_3 2 - kappa_1 = 9.5716e-7), alpha* = 0.0500422912',
    'mirror-shadow exponent at slope log_3 2 for the 3x-1 fixed point 1: 0.58078',
    'mirror-shadow exponent at slope log_3 2 for the 5-cycle: 0.12713',
    'mirror-shadow exponent at slope log_3 2 for the 17-cycle: 0.06232',
)

MISC_EXACT_LINES = (
    '(ii) (486,306) e=5: M_r H0/N = 2.16028e+09; deep=True',
    '(ii) (62,36) e=17: M_r H0/N = 38.7847; deep=True',
    '(iii) largest 3|Delta|M/(K max(2^A,3^K)) over 1 <= K <= A-1 <= 299: 0.998896 at (84, 53, 8460)',
    '(iv) A <= 300: largest ratio on Delta>0 cells 0.996271 at (233, 147, 6724);'
    ' on Delta<0 cells 1.000000 at (1, 1, 1) (K = A allowed)',
)

SHADOW_CHECK_LINES = (
    '(S3) 3000 random cases (cycles 1,2,-1,-5,-17 families), failures 0',
    '(SH) 2000 random cases with arbitrary w0 (x0 real), failures 0',
    "(MIRROR) pinning bound |q theta| <= (2/3)^r1 |xi'(u)-1| holds in 4800/4800 exact cases;"
    " twin cycle lemma (some rotation has xi' <= 2k/3) held on every sampled deep twin word",
)

PIN_CENSUS_LINES = (
    '(1) 3|Delta|M <= K max(2^A,3^K) holds exactly on all 45150 cells 1 <= K <= A <= 300;'
    ' largest ratio 1.000000 at (1, 1, 1)',
)

FENCE_CHECK_LINES = (
    '   r=1 (5,3) c(Delta/5)=10 Z=1.0000 deep=False H=0',
    '   r=2 (10,6) c(Delta/5)=10 Z=2.8095 deep=False H=0',
    '   r=3 (15,9) c(Delta/5)=10 Z=5.2288 deep=False H=0',
    '   r=4 (20,12) c(Delta/5)=10 Z=8.2104 deep=False H=0',
    '   r=5 (25,15) c(Delta/5)=10 Z=11.7510 deep=True H=0',
    '   r=6 (30,18) c(Delta/5)=10 Z=15.8699 deep=True H=0',
    '   r=7 (35,21) c(Delta/5)=10 Z=20.6033 deep=True H=0',
    '   r=8 (40,24) c(Delta/5)=10 Z=26.0002 deep=True H=0',
    '   r=9 (45,27) c(Delta/5)=10 Z=32.1219 deep=True H=0',
    '   r=10 (50,30) c(Delta/5)=10 Z=39.0420 deep=True H=0',
    '(27,17) g=5: c(Delta/5)=54 Z=6.5002 deep=False',
    '(24,15) g=13: c(Delta/13)=80 Z=11.4290 deep=False',
    '(31,18) g=17: c(Delta/17)=31 Z=15.5611 deep=True',
    '(38,22) g=49: c(Delta/49)=38 Z=8.4908 deep=True',
    '(43,26) g=23: c(Delta/23)=43 Z=27.7623 deep=True',
)

BRUTE_CENSUS_LINES = ('carry() == carry_direct() on 2000 random words',)
STRIP_CELLS_TO_24 = 16


def run(program: pathlib.Path, *arguments: str, site: bool) -> tuple[int, list[str], str]:
    """Run one program in a process of its own and return its exit status, its output lines and its errors."""
    flags = ['-I', '-B'] if site else ['-I', '-B', '-S']
    result = subprocess.run(
        [sys.executable, *flags, str(program), *arguments],
        capture_output=True,
        text=True,
        cwd=program.parent,
        check=False,
    )
    return result.returncode, result.stdout.splitlines(), result.stderr.strip()[-300:]


def check_whole(checker: Checker, program: pathlib.Path, expected: tuple[str, ...], what: str) -> None:
    """Check that a reader's program exits with status 0 and prints exactly the expected lines."""
    code, lines, errors = run(program, site=False)
    checker.check(f'{program.name} exits with status 0', code == 0, f'status {code}: {errors}')
    differing = [
        f'line {number}: {got!r}, expected {want!r}'
        for number, (got, want) in enumerate(zip(lines, expected), start=1)
        if got != want
    ]
    detail = differing[0] if differing else f'{len(lines)} lines printed, {len(expected)} expected'
    checker.check(
        f'{program.name} prints its {len(expected)} lines as filed: {what}',
        not differing and len(lines) == len(expected),
        detail,
    )


def check_lines(checker: Checker, name: str, arguments: tuple[str, ...], expected: tuple[str, ...], what: str) -> list[str]:
    """Check that a script of the notes exits with status 0 and prints each expected line, and return its output."""
    code, lines, errors = run(NOTES / name, *arguments, site=True)
    command = ' '.join((name, *arguments))
    checker.check(f'{command} exits with status 0', code == 0, f'status {code}: {errors}')
    missing = [line for line in expected if line not in lines]
    checker.check(
        f'{command} prints {what}',
        not missing,
        f'missing: {missing[0]!r}' if missing else '',
    )
    return lines


def check_strip_cells(checker: Checker, lines: list[str]) -> None:
    """Check that the census over all words lists the strip cells with A <= 24, each with no closing word."""
    rows: list[str] = []
    inside = False
    for line in lines:
        if line == 'strip cells:':
            inside = True
        elif line == 'twin strip cells:':
            inside = False
        elif inside:
            rows.append(line)
    checker.check(
        f'brute_census.py 24 lists {STRIP_CELLS_TO_24} strip cells with A <= 24, each with H=0',
        len(rows) == STRIP_CELLS_TO_24 and all(' H=0 ' in row for row in rows),
        f'{len(rows)} rows',
    )


def main() -> int:
    """Run every program and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_whole(
        checker,
        RECORD / 'audit.py',
        AUDIT_OUTPUT,
        'the slice on 166860 words and 13387581 cells, the cofactor counts 10, 3 and 11 from the lists of'
        ' cycle minima, the pinning law on 131341 cells with the one failure of the printed clause (f) at'
        ' (1, 1), the two-run words, and the enclosures and cells of the false mirror',
    )
    check_whole(
        checker,
        RECORD / 'refcheck.py',
        REFCHECK_OUTPUT,
        'the cycles below the caps 28, 5 and 35, the cells of the false mirror at t = 10^6 and 2000003,'
        ' and the classes of the fifth item',
    )
    check_lines(
        checker,
        'certs.py',
        (),
        CERTS_LINES,
        'the certificates K1 to K6 and the displays of 1 - h(4/7), 1 - h(3/5), 1 - h(5/8), alpha_* and the three'
        ' exponents',
    )
    check_lines(
        checker,
        'misc_exact.py',
        (),
        MISC_EXACT_LINES,
        'the two exact lower bounds of the fence and the largest ratios of clause (c)',
    )
    check_lines(
        checker,
        'shadow_check.py',
        (),
        SHADOW_CHECK_LINES,
        'no failure of the identity on 3000 words, of its real form on 2000, or of the pinned form on 4800',
    )
    check_lines(
        checker,
        'pin_census.py',
        ('300', '400', '20000'),
        PIN_CENSUS_LINES,
        'clause (c) on 45150 cells, with equality at (1, 1)',
    )
    if not args.quick:
        lines = check_lines(
            checker,
            'brute_census.py',
            ('24',),
            BRUTE_CENSUS_LINES,
            'the agreement of its two computations of the carry',
        )
        check_strip_cells(checker, lines)
        check_lines(
            checker,
            'fence_check.py',
            (),
            FENCE_CHECK_LINES,
            'c(Delta/5) = 10 and H = 0 on (5r, 3r) for r = 1, ..., 10, and the five other cofactor counts',
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

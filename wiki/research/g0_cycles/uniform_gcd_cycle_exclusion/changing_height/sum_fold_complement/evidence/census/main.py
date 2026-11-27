# evidence: manual
"""Complete height 21--34 and 36 graph replay with checked 128-bit arithmetic.

Requires a C compiler supporting __int128; sequential, about ten minutes,
at most 2 GiB. See the evidence index for the mathematical consumer.
"""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    local = Path(__file__).resolve().parents[1]
    expected = dict(zip(range(21, 31), [0, 0, 2, 0, 1, 1, 1, 0, 1, 0]))
    expected.update({31: 2, 32: 0, 33: 1, 34: 0, 36: 0})
    if args.quick:
        print('Reduced coverage: only heights 21 and 22', flush=True)
        expected = {21: 0, 22: 0}
    output = local / 'output'
    output.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output) as folder:
        binary = Path(folder) / 'checked_graph'
        subprocess.run(['cc', '-O2', '-std=c11', str(local / 'util/checked_graph.c'),
                        '-o', str(binary)], check=True)
        for height, count in expected.items():
            scale = 2 if height in (33, 34) else 8 if height in (31, 32, 36) else 16
            result = subprocess.run([str(binary), str(height), str(scale)],
                                    check=True, capture_output=True, text=True)
            print(result.stdout, end='', flush=True)
            checker.check(f'H={height}: complete eligible count',
                          f'total eligible={count}\n' in result.stdout)
            edges = [line for line in result.stdout.splitlines() if line.startswith('edge ')]
            checker.check(f'H={height}: every reversal output inspected', len(edges) == count)
            if height == 31:
                checker.check('H31: exact eligible states and outputs',
                              'u=-715827883 nu=32 out=1 mu=233 lam=23091222' in edges[0]
                              and 'u=-5010795179 nu=34 out=1 mu=233 lam=23091222' in edges[1])
                checker.check('H31: both normal paths meet only the first eligible vertex',
                              all(re.findall(r'\[v=\d+[^]]*\]', edge) ==
                                  ['[v=0 step=11545610 asum=23091074 w=-715827883 nu=32]']
                                  for edge in edges))
            else:
                checker.check(f'H={height}: no reversal-to-reversal return',
                              all('[v=' not in edge for edge in edges))
    # Exact arithmetic for the H31 coprimality consumer; trial primality
    # and order checks do not rely on the exploratory legacy scripts.
    from math import isqrt

    prime = 715827883
    checker.check('H31: prime factor of 2^31+1',
                  3 * prime == 2**31 + 1 and
                  all(prime % d for d in range(2, isqrt(prime) + 1)))
    checker.check('H31: order 62 and power of three',
                  pow(2, 62, prime) == 1 and pow(2, 31, prime) != 1
                  and pow(2, 2, prime) != 1 and
                  pow(3, 11545611, prime) == pow(2, 35, prime))
    checker.check('H31: odd reversal count cannot satisfy D congruence',
                  (23091106 - 35) % 62 == 39 and
                  (46185374 - 70) % 62 == 16 and
                  not any((39 * m + 16 * k) % 62 == 0
                          for m in range(1, 62, 2) for k in range(62)))
    if not args.quick:
        from h31_cycle import verify

        verify()
        checker.check('H31: exact arbitrary-precision normal cycle total', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())

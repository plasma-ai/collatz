"""Replay the integer-return constructions and exact native controls.

From the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py

The full check reconstructs the bounded carry dictionaries, exact separating
duals, complete fixed-clock graphs, a three-lap target, all smaller native
seeds below 187, the scalar-pole obstruction, two complete reset graphs, and
the binary-source witnesses through K=15. It also checks forty retained
native source/target pairs, without rerunning their bounded discovery.
It also verifies the symbolic asynchronous families, nonunit admission,
complete finite cut tests, exact escape flux and the marked-return controls.
All arithmetic is integer or Fraction arithmetic. The entry point uses the
repository Checker; its helpers need only the standard library. The inherited
source list is read from the neighboring literal_cones evidence assets.
No numerical optimizer, cached success, private path or external service is
used. Single threaded, below 2 GiB, normally under two minutes. No quick mode.
These finite checks do not supply an ordinary cycle or a uniform selector;
the accompanying written proofs give the general identities and consumers.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import (asynchronous_mix, binary_sources, dictionaries, escape_flux,
                  fixed_clock, minimum, multilap, reset_graphs)


def native_pairs(checker):
    data = json.loads((Path(__file__).parent/'assets/native_binary_targets.json').read_text())
    checker.check('native_pair_domain', len(data['rows']) == 40
                  and data['forcing_limit'] == 199
                  and data['initial_state_bound'] == 50000)
    for i, row in enumerate(data['rows']):
        c, source, target = row['c'], row['source'], row['target']
        e, f = source['word'], target['word']
        xs, ys = minimum.cycle(e, c), minimum.cycle(f, c)
        K, A = len(e), sum(e)
        D, b = 2**A-3**K, A-K
        bound = c*((2**(b+1)+1)*3**(K-1)-2**A)//D
        checker.check(f'native_pair_{i}',
                      c > 0 and c % 2 == 1 and c <= 199
                      and xs == source['states'] and ys == target['states']
                      and min(xs) <= 50000
                      and all(x.denominator == 1 and x.numerator % 2 for x in xs+ys)
                      and set(e) <= {1, 2} and len(f) == K and sum(f) == A
                      and max(f) >= 3 and A < 2*K and max(ys) <= bound)


def main():
    args = evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=getattr(args, 'quiet', False))
    (Path(__file__).parent/'output').mkdir(exist_ok=True)
    started = perf_counter()
    modules = [fixed_clock, dictionaries, multilap, minimum, reset_graphs,
               binary_sources, asynchronous_mix, escape_flux]
    cases = [
        ('fixed_clock', fixed_clock, lambda: fixed_clock.CHECKS, 6896567),
        ('dictionaries', dictionaries,
         lambda: dictionaries.CHECKS+fixed_clock.CHECKS, 416404),
        ('multilap', multilap, lambda: multilap.CHECKS, 360),
        ('minimum', minimum, lambda: minimum.CHECKS, 353977),
        ('reset_graphs', reset_graphs,
         lambda: reset_graphs.CHECKS+minimum.CHECKS, 219280),
        ('binary_sources', binary_sources, lambda: binary_sources.CHECKS, 53269),
        ('asynchronous_mix', asynchronous_mix, lambda: asynchronous_mix.CHECKS, 129818),
        ('escape_flux', escape_flux, lambda: escape_flux.N, 145868),
    ]
    for name, module, count, expected in cases:
        for other in modules:
            other.CHECKS = 0
        escape_flux.N = 0
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                module.main()
            checker.check(name, count() == expected,
                          f'{count()} active exact obligations')
            print(transcript.getvalue().strip())
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    try:
        native_pairs(checker)
    except Exception as exc:
        checker.check('native_pairs', False, f'{type(exc).__name__}: {exc}')
    print(f'elapsed seconds: {perf_counter()-started:.1f}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

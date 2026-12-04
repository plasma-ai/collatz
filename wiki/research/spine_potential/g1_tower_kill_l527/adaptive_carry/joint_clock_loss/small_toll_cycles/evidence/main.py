"""Replay exact bounded generalized-cycle searches and power-lift controls.

Default: all retained integer witnesses, exact logarithm enclosures, small
alternative enumerations, every finite search box in assets/manifest.json,
and finite power lifts. --quick omits replay of the full search boxes and
checks their witnesses only. No mode establishes the uniform L3789 bound,
its negation, a Collatz cycle, or a verification tier.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import time
import traceback
from collections.abc import Callable
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser


def main() -> int:
    """Check all declared obligations and return a failure-sensitive status."""
    args = evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    import core
    import cross_checks
    import graph_search
    import three_edge
    import two_edge

    checker = Checker()
    assets = here / 'assets'
    manifest = json.loads((assets / 'manifest.json').read_text())
    expected = set()
    for q, sign, modulus in ((3, 1, 6), (3, -1, 6), (5, 1, 10), (5, 1, 6)):
        expected.add(('two', q, sign, modulus, 256, 127, None))
        for bound in (511, 2047):
            expected.add(('graph', q, sign, modulus, 256, 127, bound))
        if modulus == 2 * q:
            expected.add(('three', q, sign, modulus, 16, 127, None))
    declared = [
        tuple(e[k] for k in ('kind', 'q', 'sign', 'modulus', 'E', 'C', 'bank_cap'))
        for e in manifest['searches']
    ]
    core.require(
        len(declared) == len(expected) and set(declared) == expected,
        'complete declared search suite',
    )

    def run(label: str, fn: Callable[[], object]) -> None:
        start = time.monotonic()
        try:
            fn()
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            checker.check(label, True)
        print(f'    {time.monotonic() - start:.1f} seconds', flush=True)

    def validate_witnesses(data: dict[str, Any]) -> None:
        for row in data['rows']:
            witnesses = []
            if 'edges' in row and isinstance(row['edges'], list):
                witnesses.append(row)
            for label in ('maximum', 'nonconstant_maximum'):
                if label in row:
                    witnesses.append(row[label])
            for witness in witnesses:
                checked = core.check_cycle(
                    witness['edges'], data['q'], data['sign'], data['modulus'], row['h']
                )
                for key, value in checked.items():
                    core.require(
                        witness[key] == value, 'retained exact witness summary: ' + key
                    )
                for edge in witness['edges']:
                    core.require(
                        max(edge['D'], edge['K']) <= row['E'],
                        'retained exponent ceiling',
                    )
                    core.require(edge['C'] <= data['C'], 'retained toll ceiling')
                    if 'bank_cap' in data:
                        core.require(
                            edge['m'] <= data['bank_cap'], 'retained bank ceiling'
                        )

    def compare_rows(
        actual: list[dict[str, Any]], expected: list[dict[str, Any]]
    ) -> None:
        core.require(len(actual) == len(expected), 'all declared h,E,t rows present')
        for a, b in zip(actual, expected):
            # Tied optimal walks may use another rotation or another edge list.
            for key, value in b.items():
                if key in ('edges', 'mean_interval', 'max_bank', 'sum_D'):
                    continue
                if key in ('maximum', 'nonconstant_maximum'):
                    core.require(key in a, 'nonempty optimum')
                    for name in ('sum_K', 'product_C', 't'):
                        core.require(
                            a[key][name] == value[name], f'exact optimum: {name}'
                        )
                else:
                    core.require(a.get(key) == value, 'search row field: ' + key)
            for key in ('maximum', 'nonconstant_maximum'):
                core.require((key in a) == (key in b), 'empty optimum classification')

    def replay(entry: dict[str, Any], data: dict[str, Any]) -> None:
        q, sign, modulus = data['q'], data['sign'], data['modulus']
        E, T = data['E'], data['C']
        caps = sorted({row['E'] for row in data['rows']})
        with contextlib.redirect_stdout(io.StringIO()):
            if entry['kind'] == 'two':
                counts, keys = two_edge.search(q, sign, E, T, modulus)
                core.require(counts == data['counts'], 'two-edge exclusion census')
                core.require(
                    len(keys) == data['rotation_classes'], 'two-edge rotation classes'
                )
                rows = two_edge.summarize(keys, q, sign, modulus, caps, T)
            elif entry['kind'] == 'three':
                actual = three_edge.search(q, sign, E, T)
                core.require(
                    actual['counts'] == data['counts'], 'three-edge exclusion census'
                )
                core.require(
                    actual['max_bank'] == data['max_bank'],
                    'three-edge largest integer bank',
                )
                rows = actual['rows']
            elif entry['kind'] == 'graph':
                edges, counts = graph_search.make_edges(
                    q, sign, data['bank_cap'], E, T, modulus
                )
                core.require(counts == data['counts'], 'bounded-bank exclusion census')
                rows = graph_search.summarize(
                    edges, q, sign, data['bank_cap'], caps, modulus=modulus
                )
            else:
                raise ValueError('unknown search kind')
        compare_rows(rows, data['rows'])

    run('small alternative enumerations and arithmetic guards', cross_checks.run)
    for entry in manifest['searches']:
        data = json.loads((assets / entry['file']).read_text())
        for key in ('q', 'sign', 'modulus', 'E', 'C', 'bank_cap'):
            core.require(data.get(key) == entry[key], 'asset search domain: ' + key)
        caps = (
            [4, 8, 16, 32, 64, 128, 256]
            if entry['kind'] == 'two' or entry['bank_cap'] == 511
            else [entry['E']]
        )
        periods = (
            range(2, 7)
            if entry['kind'] == 'graph'
            else [2 if entry['kind'] == 'two' else 3]
        )
        core.require(
            [(r['E'], r['h'], r['t']) for r in data['rows']]
            == [(E, h, t) for E in caps for h in range(1, 5) for t in periods],
            'complete exponent, cutoff and period coverage',
        )
        run(
            'exact witnesses: ' + entry['file'],
            lambda data=data: validate_witnesses(data),
        )
        if not args.quick:
            run(
                'full bounded search: ' + entry['file'],
                lambda entry=entry, data=data: replay(entry, data),
            )

    def power_lifts() -> None:
        for fixture in json.loads((assets / 'power_lifts.json').read_text())[
            'fixtures'
        ]:
            q, sign, modulus = fixture['q'], fixture['sign'], fixture['modulus']
            base = fixture['base']
            core.check_cycle(base, q, sign, modulus)
            if (q, modulus) == (5, 6):
                core.require(
                    all(
                        ((e['n'] << e['K']) ** 2 - (q ** e['D'] * e['m']) ** 2) % 3 == 0
                        for e in base
                    ),
                    'literal-prime-six even powers leave domain',
                )
            for row in fixture['rows']:
                r = row['power']
                lifted = []
                for edge in base:
                    x = edge['n'] << edge['K']
                    y = q ** edge['D'] * edge['m']
                    toll = abs(x**r - y**r)
                    core.require(
                        toll >= edge['C'] * x ** (r - 1), 'power-lift toll lower bound'
                    )
                    lifted.append(
                        {
                            'm': edge['m'] ** r,
                            'n': edge['n'] ** r,
                            'D': r * edge['D'],
                            'K': r * edge['K'],
                            'C': toll,
                        }
                    )
                checked = core.check_cycle(lifted, q, sign, modulus)
                core.require(checked == row['summary'], 'power-lift exact summary')

    run('finite power lifts and toll charges', power_lifts)
    if args.quick:
        print('QUICK: full finite exclusion and extremum searches omitted.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

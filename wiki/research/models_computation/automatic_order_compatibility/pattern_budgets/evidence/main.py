"""Replay guarded pattern budgets, nonperiodic approximants and exact failures.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/main.py

Uses exact integer/rational arithmetic and the installed sympy package.
The full run checks compressed phases, periodic closure and adaptive selection;
624992 finite prefix comparisons; the AP grammar and effective ladder bounds;
partial-theta polynomial identities through degree parameter 12; six product
approximants; native families; literal control cycles; and retained synchronous
countermodels. It also repeats the selected return search through native clock
60, tops 16 and binary depth 200, and 416 all-depth congruence exclusions.
Typical runtime is a few minutes. --quick skips only the exhaustive return
search; all retained return witnesses are still replayed. Fresh output is
disposable. The checks do not certify the all-parameter proofs, a global
subsystem rank, synchronous recognizability, or the Collatz conjecture.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()
                if k not in ('args', 'standing', 'seconds', 'round', 'reason')}
    if isinstance(value, list):
        return [clean(v) for v in value]
    return value


def read_asset(name):
    return json.loads((HERE / 'assets' / (name + '.json')).read_text())


def run_probe(name, extra=()):
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command += [str(HERE / 'util' / (name + '.py')), *extra]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    require(result.returncode == 0, result.stdout[-3000:] + result.stderr[-3000:])
    if name == 'factored_log':
        rows = json.loads((HERE / 'output/factored_log.json').read_text())
        require(len(rows) == 416 and all('obstruction' in row for row in rows),
                'all 416 selected word rays excluded, with no unknown result')
    if (HERE / 'assets' / (name + '.json')).is_file():
        fresh = json.loads((HERE / 'output' / (name + '.json')).read_text())
        require(clean(fresh) == read_asset(name), 'regenerated mathematical witnesses: ' + name)


def retained_returns():
    data = read_asset('rays60')
    pairs = set()
    for row in data['returns']:
        width, low = row['m'], row['W']
        require(0 <= low < 2**width, 'canonical low word')
        local = set()
        for edge in row['pairs']:
            x = low + 2**width * edge['A']
            y = low + 2**width * edge['B']
            for letter in edge['word']:
                n = 4*x
                for bit in ('001111' if letter == 'g' else '0'):
                    require(n > 1 and n % 2 == int(bit), 'literal nonterminal return guard')
                    n = n//2 if bit == '0' else (3*n+1)//2
                require(n % 4 == 0, 'integer top boundary')
                x = n//4
            require(x == y, 'retained return endpoint')
            local.add((edge['A'], edge['B']))
        require(not any((b, a) in local for a, b in local), 'no literal opposed pair')
        pairs.update(local)
    require(len(data['returns']) == 358 and len(pairs) == 25, 'selected return domain')
    require(not any((b, a) in pairs for a, b in pairs), 'no opposed pair in selected catalogue')


def synthesis_failures():
    rows = read_asset('synthesis12')['models']
    require(len(rows) == 7, 'seven retained bounded-template candidates')
    for row in rows:
        machine = row['dfa']
        transitions = {(q, tuple(s)): t for q, s, t in machine['transitions']}

        def accepts(x, y):
            bx, by = bin(x)[2:][::-1], bin(y)[2:][::-1]
            q = 0
            for i in range(max(len(bx), len(by))):
                q = transitions[q, (bx[i] if i < len(bx) else '_',
                                    by[i] if i < len(by) else '_')]
            return q in machine['finals']

        x, y, z = row['O2'][0]
        require(accepts(x, y) and accepts(y, z) and not accepts(x, z),
                'literal transitivity counterexample')
        for letter, (pair, _) in row['O3'].items():
            if pair is None:
                continue
            x, y = pair
            require((x % 2 == 0 and y == x//2) if letter == 'h'
                    else (x % 64 == 15 and 64*y == 81*x+65),
                    'missing edge is an actual subsystem edge')
            require(not accepts(x, y), 'literal missing-inclusion witness')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    (HERE / 'output').mkdir(exist_ok=True)
    operations = [('retained return paths', retained_returns),
                  ('synchronous countermodels', synthesis_failures)]
    names = ('compressed_patch', 'periodic_patch', 'adaptive_periods', 'retained_basins',
             'selector_boundary', 'height_budget', 'partial_theta', 'ladder_bound',
             'ap_grammar', 'thue_morse', 'remaining_repairs',
             'controls_and_interfaces', 'reduced_period', 'factored_log')
    operations += [(name, lambda n=name: run_probe(n)) for name in names]
    if args.quick:
        print('Reduced coverage: exhaustive return enumeration omitted; witnesses replayed.')
    else:
        def search():
            destination = HERE / 'output/rays60.json'
            run_probe('return_rays', ('--out', str(destination)))
            fresh = clean(json.loads(destination.read_text()))
            require(fresh == read_asset('rays60'), 'complete selected return enumeration')
        operations.append(('complete selected return enumeration', search))
    for name, operation in operations:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError,
                ArithmeticError, subprocess.SubprocessError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
        print('Completed:', name, flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

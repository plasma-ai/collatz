"""Fresh exact finite solver checks; unknown never counts as infeasible."""
import subprocess

import z3

from arithmetic import OUTPUT, T, load, require, trits
from thresholds import encode


def scalar_cores():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for i, sources in enumerate(load('scalar_cores.json')):
        cnf, _, _ = encode(sources, 'second', active=2)
        path = OUTPUT / f'scalar_core_{i}.cnf'
        path.write_text(cnf)
        result = subprocess.run(['kissat', '-q', '--time=45', str(path)],
                                capture_output=True, text=True, timeout=55, check=False)
        (OUTPUT / f'scalar_core_{i}.txt').write_text(result.stdout + result.stderr)
        require(result.returncode == 20 and 's UNSATISFIABLE' in result.stdout,
                f'fresh scalar core {i}: {result.stdout[-300:]}')


def fixed_support(record, label):
    original = load('five_state_parameters.json')
    successors = dict(record['edges']) if record['edges'] else {n: T(n) for n in record['sources']}
    sources = record['final_core']
    require(set(sources) <= set(successors), 'retained core is in its instance')
    solver = z3.SolverFor('QF_LIA')
    solver.set(timeout=60000, random_seed=0)
    scores = {}

    def par(x, name):
        if x < 0:
            return None
        p = z3.Int(name)
        solver.add(p >= 0, p <= 4)
        return p

    def minimum(terms, name):
        value = z3.Int(name)
        solver.add(value >= 0, *[value <= t for t in terms],
                   z3.Or(*[value == t for t in terms]))
        return value

    for c, (seed0, mats0, final0) in enumerate(original):
        seed = [[par(x, f's{c}_{d}_{i}') for i, x in enumerate(row)] for d, row in enumerate(seed0)]
        mats = [[[par(x, f'm{c}_{d}_{i}_{j}') for j, x in enumerate(row)]
                 for i, row in enumerate(mat)] for d, mat in enumerate(mats0)]
        final = [par(x, f'f{c}_{i}') for i, x in enumerate(final0)]
        cache = {}

        def prefix(ds):
            if ds not in cache:
                if len(ds) == 1:
                    cache[ds] = seed[ds[0] - 1]
                else:
                    before = prefix(ds[:-1])
                    values = []
                    for i, row in enumerate(mats[ds[-1]]):
                        terms = [] if row[0] is None else [row[0]]
                        terms += [before[j] + w for j, w in enumerate(row[1:])
                                  if w is not None and before[j] is not None]
                        name = f'v{c}_{"".join(map(str, ds))}_{i}'
                        values.append(minimum(terms, name) if terms else None)
                    cache[ds] = values
            return cache[ds]

        for n in sorted(set(sources) | {successors[n] for n in sources}):
            if n == 1:
                scores[c, n] = z3.IntVal(0)
                continue
            ds = trits(n)
            v = prefix(ds)
            terms = [z3.IntVal(9 * len(ds))]
            terms += [v[i] + f for i, f in enumerate(final) if f is not None and v[i] is not None]
            scores[c, n] = minimum(terms, f'out{c}_{n}')
    for n in sources:
        m = successors[n]
        a, b = scores[0, n], scores[0, m]
        solver.add(a >= b, z3.Or(a > b, scores[1, n] > scores[1, m]))
    # No fixed-path assumption and no merely tracked edge is omitted.
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / (label + '.smt2')).write_text(solver.to_smt2())
    verdict = solver.check()
    require(verdict == z3.unsat, f'fresh {label} verdict: {verdict}; {solver.reason_unknown()}')


def support_cores():
    records = load('fixed_support_cores.json')
    require(len(records) == 3, 'literal, stronger raw, and unit-corrected support instances')
    require(len(records[2]['final_core']) == 27 and 263 in records[2]['final_core'],
            'corrected composed core')
    require(all(n % 3 and m % 3 for n, m in records[2]['edges']), 'corrected core unit guard')
    for i, record in enumerate(records):
        fixed_support(record, f'fixed_support_{i}')

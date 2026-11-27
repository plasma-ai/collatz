"""Finite diagnostics of layered and arbitrary-dimension path synthesis.

Six exact graph fixtures: paid reset, unpaid reset, zero path, later payment,
two necessary coordinates, and incompatible reset loops. Z3 checks linear
integer constraints; extracted positive certificates are replayed with
Python integers and actual reachability. A timeout fails this diagnostic;
it never becomes an impossibility claim. Expected runtime: a few seconds.
Full and --quick run the same suite. The written proof gives completeness.
"""
import z3

from tools import Checker, evidence_parser
from util.greedy_paths import synthesize
from util.path_potentials import constrain, replay


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fixed_fixture(name, edges, expected):
    solver = z3.Solver()
    solver.set(timeout=5000)
    records = constrain(solver, 3, edges, 0, 2, 2, name)
    result = solver.check()
    require(str(result) == expected, f'{name}: expected {expected}, received {result}')
    if result == z3.sat:
        model = solver.model()
        potentials = [[model.eval(x, model_completion=True).as_long()
                       for x in record['potentials']] for record in records]
        replay(potentials, edges, 0, 2)


def greedy_fixture(incompatible):
    a, b = z3.Ints('a b')
    edges = [(0, 1, a), (1, 1, -b), (1, 3, z3.IntVal(0)),
             (0, 2, b), (2, 3, z3.IntVal(0))]
    if incompatible:
        edges.append((2, 2, -a))
    result = synthesize([a >= 0, b >= 0], [a, b], 4, edges, 0, 3, 5000)
    if incompatible:
        require(result['verdict'] == 'no_finite_lex_tuple_for_fixed_machine',
                'Incompatible reset loops exclude every finite tuple')
        return
    require(result['verdict'] == 'certificate' and len(result['stages']) == 2,
            'Two necessary coordinates are constructed')
    stages = result['stages']
    for stage in stages:
        first, second = stage['parameters']
        require(first >= 0 and second >= 0, 'Nonnegative parameters')
        require(stage['costs'] == [first, -second, 0, second, 0], 'Literal parameter costs')
    vector_edges = [(u, v, tuple(stage['costs'][i] for stage in stages))
                    for i, (u, v, _) in enumerate(edges)]
    replay([stage['potentials'] for stage in stages], vector_edges, 0, 3)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    fixtures = [
        ('paid reset', [(0, 1, (1, 0)), (1, 1, (0, -1)), (1, 2, (0, 0))], 'sat'),
        ('unpaid reset', [(0, 1, (0, 0)), (1, 1, (0, -1)), (1, 2, (0, 1))], 'unsat'),
        ('zero path', [(0, 1, (0, 0)), (1, 2, (0, 0))], 'unsat'),
        ('later payment', [(0, 1, (0, 0)), (1, 1, (0, 0)), (1, 2, (0, 1))], 'sat'),
    ]
    operations = [(name, lambda name=name, edges=edges, expected=expected:
                   fixed_fixture(name, edges, expected)) for name, edges, expected in fixtures]
    operations += [('two necessary lexicographic levels', lambda: greedy_fixture(False)),
                   ('incompatible reset loops', lambda: greedy_fixture(True))]
    for name, operation in operations:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, z3.Z3Exception) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

"""Exhaust finite max/plus/order gate truth tables; no solver calls."""
from itertools import product
import arctic_core as ac

class MemoryCNF:

    def __init__(self):
        self.TRUE = 1
        self.n = 1
        self.clauses = [[1]]

    def new(self):
        self.n += 1
        return self.n

    def add(self, clause):
        if 1 not in clause:
            self.clauses.append([v for v in clause if v != -1])

def values(value):
    return [None] if value.lo is None else [None, *range(value.lo, value.hi + 1)]

def encode(value, number, model):
    if value.lo is not None:
        for threshold, literal in value.ge.items():
            expected = number is not None and number >= threshold
            if abs(literal) == 1:
                if not expected == (literal > 0):
                    raise RuntimeError('Failed mathematical condition: expected == (literal > 0)')
            else:
                model[abs(literal)] = expected == (literal > 0)

def satisfies(cnf, model):
    return all((any((model[abs(v)] == (v > 0) for v in clause)) for clause in cnf.clauses))

def run():
    tested = 0
    for lo, hi in ((0, 4), (-2, 2)):
        for operation in ('plus', 'max', 'ge', 'gg'):
            cnf = MemoryCNF()
            x, y = (ac.a_var(cnf, lo, hi), ac.a_var(cnf, lo, hi))
            if operation == 'plus':
                z = ac.a_plus(cnf, x, y)
            elif operation == 'max':
                z = ac.a_max(cnf, [x, y])
            else:
                z = None
                (ac.a_ge if operation == 'ge' else ac.a_gg)(cnf, x, y)
            for a, b in product(values(x), values(y)):
                actual = None
                if operation == 'plus':
                    actual = None if a is None or b is None else a + b
                elif operation == 'max':
                    actual = b if a is None else a if b is None else max(a, b)
                for c in values(z) if z else [None]:
                    model = {1: True}
                    encode(x, a, model)
                    encode(y, b, model)
                    if z:
                        encode(z, c, model)
                        expected = c == actual
                    else:
                        expected = b is None or (a is not None and (a >= b if operation == 'ge' else a > b))
                    if not satisfies(cnf, model) == expected:
                        raise RuntimeError((operation, a, b, c))
                    tested += 1
    print(f'PASS: {tested} finite gate assignments, including minus infinity and signed weights.')
if __name__ == '__main__':
    run()

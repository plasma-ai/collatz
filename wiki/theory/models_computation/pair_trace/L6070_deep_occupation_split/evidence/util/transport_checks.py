"""Check exact canonical endpoint and full signed floor-error identities."""
import importlib.util
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
OUT = Path(__file__).parent
spec = importlib.util.spec_from_file_location('collisions', OUT / 'collision_checks.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

def main():
    checks, class_count, collision_class_count = (0, 0, 0)
    examples = []
    for p in (3, 5):
        for t in range(1, 13):
            groups = defaultdict(list)
            for n in range(1, (1 << t) + 1):
                xs, counts = c.orbit(n, t, p)
                P, C = c.carry([x % 2 for x in xs[:t]], p)
                D = p ** P
                q = C * pow(1 << t, -1, D) % D if P else 1
                need(xs[t] == q and 1 <= q <= D, 'xs[t] == q and 1 <= q <= D')
                if P:
                    need(q < D, 'q < D')
                need((1 << t) * q - C == D * n, '(1 << t) * q - C == D * n')
                groups[P, q].append((C, n))
                for B in (0, 1, 2, 4, 16, 27, 31, 100, 4616):
                    actual = max(0, 1 + (B - xs[t]) // D)
                    exact = B // D + int(q <= B % D)
                    need(actual == exact, 'actual == exact')
                    error = Fraction(actual) - Fraction(B, D)
                    expected = int(q <= B % D) - Fraction(B % D, D)
                    need(error == expected and -1 < error < 1, 'error == expected and -1 < error < 1')
                    checks += 1
            for (P, q), row in groups.items():
                class_count += 1
                row.sort()
                if len(row) > 1:
                    collision_class_count += 1
                for (C0, n0), (C1, n1) in zip(row, row[1:]):
                    need(C1 > C0 and n1 < n0, 'C1 > C0 and n1 < n0')
                    need(C1 - C0 == p ** P * (n0 - n1), 'C1 - C0 == p ** P * (n0 - n1)')
                if p == 3 and t == 3 and (P == 1) and (q == 2):
                    examples.append(dict(p=p, t=t, P=P, q=q, offsets_and_sources=row))
    p, t, P, q, B = (3, 3, 1, 2, 2)
    error = Fraction(1) - Fraction(B, p ** P)
    need(error == Fraction(1, 3), 'error == Fraction(1, 3)')
    result = dict(integer_entry_checks=checks, classes=class_count, collision_classes=collision_class_count, examples=examples, example_error_per_word=str(error), example_class_weighted_error_s2=str(2 * Fraction(3, 8) ** 2 * error))
    return result


def need(ok, message):
    if not ok:
        raise AssertionError(message)

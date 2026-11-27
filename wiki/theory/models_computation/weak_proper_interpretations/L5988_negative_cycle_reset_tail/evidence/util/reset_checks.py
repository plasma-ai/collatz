"""Exact reset and integral-tail identities for negative-cycle zero maps."""
import json
from pathlib import Path
import random
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)

def require(test, label):
    if not test:
        raise AssertionError(label)

def main():
    rng = random.Random(9057)
    cases = positive_edge_cases = lift_checks = 0
    for d in range(1, 8):
        for _ in range(16):
            potential = [rng.randint(-20, 20) for _ in range(d)]
            support = [[j for j in range(d) if j == i or rng.randrange(2)] for i in range(d)]
            weights = [[potential[i] - potential[j] - (1 if (i, j) == (0, 0) else rng.randint(1, 5)) for j in range(d)] for i in range(d)]

            def g0(x):
                return [max(0, max((x[j] + weights[i][j] for j in support[i]))) for i in range(d)]
            q = [0] * d
            for _ in range(d - 1):
                q = g0(q)
            require(g0(q) == q, 'fixed point')

            def bound(x):
                return max(d, max((potential[i] - q[i] for i in range(d))) + max((x[j] - potential[j] for j in range(d))))
            initial = [rng.randint(0, 100) for _ in range(d)]
            x = initial[:]
            for _ in range(bound(initial)):
                x = g0(x)
            require(x == q, 'reset time bound')
            one_weights = [[rng.randint(-5, 5) for _ in range(d)] for _ in range(d)]
            minimum = [bool(rng.randrange(2)) for _ in range(d)]

            def g1(x):
                return [max(0, (min if minimum[i] else max)((x[j] + one_weights[i][j] for j in range(d)))) for i in range(d)]

            def digits(x, word):
                for b in word:
                    x = (g1 if b == '1' else g0)(x)
                return x

            def canonical(n):
                return digits(initial, bin(n)[3:])
            p3, p9 = (canonical(3), canonical(9))
            for v in range(1, 32, 2):
                y = (3 * v + 1) // 2
                b = max(bound(p3) + v.bit_length(), bound(p9) + y.bit_length() + 1) + 2
                n = 3 * (1 << b) + v
                target = 9 * (1 << b - 1) + y
                require((3 * n + 1) // 2 == target, 'actual odd edge')
                require(target.bit_length() == n.bit_length() + 1, 'length gain')
                require(canonical(n) == digits(q, bin(v)[2:]), 'source reset tail')
                require(canonical(target) == digits(q, bin(y)[2:]), 'target reset tail')
                lift_checks += 1
            positive_edge_cases += any((weights[i][j] > 0 for i in range(d) for j in support[i]))
            cases += 1
    result = dict(reset_maps=cases, maps_with_positive_zero_edges=positive_edge_cases, actual_integral_tail_checks=lift_checks, scope='Finite exact checks of the symbolic negative-cycle reset and high-prefix tail interfaces.')
    (OUTPUT / 'reset_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
if __name__ == '__main__':
    main()

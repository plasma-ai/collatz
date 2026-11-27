"""Optional discovery: ten-variable necessary block-norm problem over the reals.

This is not an evidence entry point. It emits a solver status and, if found,
a proposed model, neither of which is accepted here as a global certificate.
The finite constraints omit any ternary extension and all-context weakness.
"""

import argparse
import json

import z3


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)
    ]


def state(n, f, t):
    v = [z3.RealVal(1), z3.RealVal(0)]
    for bit in bin(n)[3:]:
        a = f if bit == '0' else t
        v = [z3.simplify(sum(a[i][j] * v[j] for j in range(2))) for i in range(2)]
    return v


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--timeout-ms', type=int, default=15000)
    parser.add_argument(
        '--include-41', action='store_true', help='also impose the 41-to-167 endpoint'
    )
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error('timeout must be positive')
    f = [[z3.Real(f'f{i}{j}') for j in range(2)] for i in range(2)]
    t = [[z3.Real(f't{i}{j}') for j in range(2)] for i in range(2)]
    h, k = z3.Reals('h k')
    solver = z3.SolverFor('QF_NRA')
    solver.set(timeout=args.timeout_ms)
    solver.add(k > h * h)
    for a in (f, t):
        for b in (f, t):
            p = matmul(a, b)
            gram = matmul(list(zip(*p, strict=True)), p)
            gram[0][0] -= 1
            gram[1][1] -= 1
            solver.add(gram[0][0] > 0, gram[0][0] * gram[1][1] > gram[0][1] ** 2)

    def value(n):
        x, y = state(n, f, t)
        return x * x + 2 * h * x * y + k * y * y

    for n in range(2, 18):
        target = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        solver.add(value(n) >= value(target))
    solver.add(value(27) >= value(445))
    if args.include_41:
        solver.add(value(41) >= value(167))
    verdict = solver.check()
    out = {
        'status': str(verdict),
        'variables': 10,
        'constraints': len(solver.assertions()),
    }
    if verdict == z3.sat:
        model = solver.model()
        variables = [x for row in f + t for x in row] + [h, k]
        out['proposed_model'] = {
            str(x): str(model.eval(x, model_completion=True)) for x in variables
        }
    elif verdict == z3.unknown:
        out['reason'] = solver.reason_unknown()
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()

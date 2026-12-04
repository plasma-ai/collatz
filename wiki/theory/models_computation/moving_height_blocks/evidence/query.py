"""Optional finite two-block discovery query; not a proof entry point.

Requires the repository's z3-solver dependency. From the repository root:
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/query.py --self-test
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/query.py --endpoint 739683900832185455 --height 59 --cuts

The source upper bound defaults to the endpoint. The source lies at the given
exact height; both boundaries are required to remain above it. SAT candidates
are replayed as actual integers. UNSAT excludes only this finite query, and
UNKNOWN exits 2. The default timeout is ten seconds; no output file is written.
"""

import argparse
import json

import z3

from util.blocks import B, boundaries, require, reserve


def query(z, U, h, timeout_ms=10000, blocks=2, fixed_source=None, cuts=False):
    require(z > 1 and z % 2 and h >= 1 and blocks in (1, 2), 'query domain')
    require(timeout_ms > 0, 'finite timeout')
    z3.set_param(memory_max_size=1500)
    K = h + 1
    K1 = (3**K).bit_length()
    K2 = (3**K1).bit_length()
    solver = z3.SolverFor('QF_LIA')
    solver.set(timeout=timeout_ms, max_memory=1200)
    x, y = z3.Ints('original first_boundary')
    Ueff = min(U, (1 << K) - 1)
    solver.add(x >= 1 << h, x <= Ueff, x > 1, x % 2 == 1,
               y >= x, y % 2 == 1, y <= 3**K - 2)
    if fixed_source is not None:
        solver.add(x == fixed_source)

    def step(n, m, odd):
        return z3.If(odd, 2*m == 3*n + 1, 2*m == n)

    n, odds1 = x, []
    for i in range(K):
        m, odd = z3.Int(f'first_step_{i+1}'), z3.Bool(f'first_odd_{i+1}')
        odds1.append(z3.If(odd, 1, 0))
        solver.add(step(n, m, odd), m > 0, m <= (3**(i+1) * (1 << K)) // (1 << (i+1)))
        n = m
    o1 = z3.Int('first_overshoot')
    solver.add(z3.Or(*[z3.And(n == (1 << a)*y, o1 == a) for a in range(K1-h+1)]))
    t1 = z3.Sum(odds1)
    if blocks == 1:
        solver.add(y == z)
    else:
        require(Ueff <= z, 'second boundary must be unpaid')
        n, odds2, active = y, [], []
        for i in range(K1):
            m, odd = z3.Int(f'second_step_{i+1}'), z3.Bool(f'second_odd_{i+1}')
            active.append(z3.If(y >= 1 << i, 1, 0))
            odds2.append(z3.If(odd, 1, 0))
            solver.add(z3.If(y >= 1 << i, step(n, m, odd), z3.And(m == n, z3.Not(odd))),
                       m > 0, m <= (3**(i+1)*3**K) // (1 << (i+1)))
            n = m
        o2 = z3.Int('second_overshoot')
        solver.add(z3.Or(*[z3.And(n == (1 << a)*z, o2 == a)
                           for a in range(max(0, K2-z.bit_length()+2))]))
        if cuts:
            L, beta = reserve(1 << h)
            Lz = 1
            while 3**Lz < z + 2:
                Lz += 1
            t2 = z3.Sum(odds2)
            solver.add(t1 >= L, t2 >= Lz)
            cells = []
            for t in range(L, K+1):
                amax = (beta.numerator*3**t // beta.denominator).bit_length()-1
                cells.append(z3.And(t1 == t, K+o1 <= amax, y <= 3**t-2))
            solver.add(z3.Or(*cells))
            pairs = []
            for T in range(L+Lz, K+K1+1):
                Amin = (3**T*(1 << h) // z).bit_length()
                Amax = (beta.numerator**2*3**T*Ueff // (beta.denominator**2*z)).bit_length()-1
                for A in range(Amin, Amax+1):
                    pairs.append(z3.And(t1+t2 == T, K+o1+z3.Sum(active)+o2 == A))
            solver.add(z3.Or(*pairs))
    status = solver.check()
    row = dict(endpoint=z, source_bound=U, height=h, blocks=blocks,
               timeout_ms=timeout_ms, cuts=cuts, result=str(status))
    if status == z3.sat:
        model = solver.model()
        u, v = model.eval(x).as_long(), model.eval(y).as_long()
        require(B(u) == v and v >= u, 'first native block replay')
        require((v if blocks == 1 else B(v)) == z, 'last native block replay')
        row.update(source=u, first=v, boundaries=boundaries(u, 16))
    if status == z3.unknown:
        row['reason'] = solver.reason_unknown()
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--endpoint', type=int)
    parser.add_argument('--source-bound', type=int)
    parser.add_argument('--height', type=int)
    parser.add_argument('--timeout-ms', type=int, default=10000)
    parser.add_argument('--cuts', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        a = query(395, 137, 7, blocks=1)
        b = query(5, 17, 4, blocks=1)
        c = query(283, 137, 7, fixed_source=137, cuts=True)
        require(a['result'] == 'sat' and b['result'] == 'unsat', 'one-block controls')
        require(c['result'] == 'sat' and c['source'] == 137, 'fixed two-block control')
        print('Small query controls pass; no full-cutoff conclusion.')
        return 0
    if args.endpoint is None or args.height is None:
        parser.error('--endpoint and --height are required without --self-test')
    upper = args.endpoint if args.source_bound is None else args.source_bound
    row = query(args.endpoint, upper, args.height,
                timeout_ms=args.timeout_ms, cuts=args.cuts)
    print(json.dumps(row, indent=2))
    return 2 if row['result'] == 'unknown' else 0


if __name__ == '__main__':
    raise SystemExit(main())

"""Exact synthesis of a binary regular forward-invariant set separating one edge.

Symbolic reachability in the product with the literal T transducer is an
inductive certificate over every canonical positive source, not a finite fit.
The optional halving saturation enforces delta(start,0)=start.
"""
import argparse
import json
import time
from collections import deque
from pathlib import Path
import z3

def digits(n):
    return [int(b) for b in bin(n)[2:][::-1]]

def run(dt, n):
    q = 0
    for d in digits(n):
        q = dt[q][d]
    return q

def exact_check(dt, acc, a, b):
    starts = [(dt[0][0], 0, 0), (dt[0][1], 0, (a + b) // 2 + 1)]
    paths = {starts[0]: [0], starts[1]: [1]}
    todo = deque(starts)
    while todo:
        p, q, kind = todo.popleft()
        ds = paths[p, q, kind]
        for bit in (0, 1):
            pp = dt[p][bit]
            if kind == 0:
                qq, kk = (dt[q][bit], 0)
            else:
                v = a * bit + kind - 1
                qq, kk = (dt[q][v % 2], v // 2 + 1)
            if bit == 1:
                end = qq
                if kk:
                    carry = kk - 1
                    while carry:
                        end = dt[end][carry & 1]
                        carry //= 2
                if acc[pp] and (not acc[end]):
                    n = sum((d << i for i, d in enumerate(ds + [bit])))
                    return (n, len(paths))
            state = (pp, qq, kk)
            if state not in paths:
                paths[state] = ds + [bit]
                todo.append(state)
    return (None, len(paths))

def synthesize(k, n, a, b, milliseconds, saturated):
    s = z3.Solver()
    s.set(timeout=milliseconds, random_seed=0)
    dt = [z3.Array('delta' + str(i), z3.IntSort(), z3.IntSort()) for i in range(2)]
    acc = z3.Array('acc', z3.IntSort(), z3.BoolSort())
    reach = z3.Array('reach', z3.IntSort(), z3.BoolSort())
    kinds = a + 1

    def ri(p, q, kind):
        return reach[(p * k + q) * kinds + kind]
    for d in range(2):
        for p in range(k):
            s.add(dt[d][p] >= 0, dt[d][p] < k)
    if saturated:
        s.add(dt[0][0] == 0)
    s.add(ri(dt[0][0], 0, 0), ri(dt[1][0], 0, (a + b) // 2 + 1))
    for p in range(k):
        for q in range(k):
            for kind in range(kinds):
                for bit in range(2):
                    pp = dt[bit][p]
                    if kind == 0:
                        qq, kk = (dt[bit][q], 0)
                    else:
                        v = a * bit + kind - 1
                        qq, kk = (dt[v % 2][q], v // 2 + 1)
                    s.add(z3.Implies(ri(p, q, kind), ri(pp, qq, kk)))
                    if bit == 1:
                        end = qq
                        if kk:
                            carry = kk - 1
                            while carry:
                                end = dt[carry % 2][end]
                                carry //= 2
                        s.add(z3.Implies(ri(p, q, kind), z3.Implies(acc[pp], acc[end])))

    def state(value):
        q = z3.IntVal(0)
        for bit in digits(value):
            q = dt[bit][q]
        return q
    target = (a * n + b) // 2 if n % 2 else n // 2
    s.add(acc[state(target)], z3.Not(acc[state(n)]))
    x, seen = (target, set())
    for _ in range(2000):
        if x in seen or x.bit_length() > 4096:
            break
        seen.add(x)
        s.add(acc[state(x)])
        if x == 1:
            break
        x = (a * x + b) // 2 if x % 2 else x // 2
    start = time.monotonic()
    result = s.check()
    out = dict(states=k, n=n, target=target, a=a, b=b, saturated=saturated, verdict=str(result), seconds=round(time.monotonic() - start, 4))
    if result == z3.sat:
        m = s.model()
        table = [[m.eval(dt[d][p], model_completion=True).as_long() for d in range(2)] for p in range(k)]
        finals = [z3.is_true(m.eval(acc[p], model_completion=True)) for p in range(k)]
        counterexample, product_size = exact_check(table, finals, a, b)
        if not counterexample is None:
            raise ValueError('Exact evidence obligation failed')
        if not (finals[run(table, target)] and (not finals[run(table, n)])):
            raise ValueError('Exact evidence obligation failed')
        for x in range(2, 10001):
            y = (a * x + b) // 2 if x % 2 else x // 2
            if not (not finals[run(table, x)] or finals[run(table, y)]):
                raise ValueError('Exact evidence obligation failed')
        out.update(transitions=table, accepting=finals, checked_product_states=product_size, members_below_128=[x for x in range(1, 129) if finals[run(table, x)]])
    elif result == z3.unknown:
        out['reason'] = s.reason_unknown()
    return out
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('source', type=int)
    p.add_argument('states', type=int)
    p.add_argument('output', type=Path)
    p.add_argument('--timeout', type=int, default=30000)
    p.add_argument('--a', type=int, default=3)
    p.add_argument('--b', type=int, default=1)
    p.add_argument('--saturated', action='store_true')
    args = p.parse_args()
    out = synthesize(args.states, args.source, args.a, args.b, args.timeout, args.saturated)
    args.output.write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)

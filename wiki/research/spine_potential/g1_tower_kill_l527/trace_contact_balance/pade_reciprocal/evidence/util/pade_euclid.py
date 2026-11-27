"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json, time
from math import gcd, log2
from common import M
from flint import fmpz_poly
sys.set_int_max_str_digits(0)

def primitive_pair(r, q):
    content = gcd(int(r.content()), int(q.content()))
    require(content, 'content')
    return (r // content, q // content)

def main(k):
    T = 4 ** k - 1
    c = (T - 1) // 2
    eps = M.signs(2 * k, True)
    start = time.time()
    r0 = fmpz_poly([0] * T + [1])
    q0 = fmpz_poly([])
    r1 = fmpz_poly(list(eps))
    q1 = fmpz_poly([1])
    keepers = []
    steps = 0
    while r1:
        dr = r1.degree()
        dq = q1.degree()
        grade = max(dq, dr + 1)
        if grade == c + 1:
            keepers.append((q1, r1))
            print('k', k, 'keeper', len(keepers), 'deg', dq, dr, 'seconds', time.time() - start, flush=True)
            if len(keepers) == 2:
                break
        if dr < c - 1:
            raise ValueError(('non-normality', k, dq, dr))
        r2, q2 = (r0, q0)
        while r2 and r2.degree() >= r1.degree():
            a = int(r1.leading_coefficient())
            bb = int(r2.leading_coefficient())
            dd = r2.degree() - r1.degree()
            r2 = a * r2 - bb * r1.left_shift(dd)
            q2 = a * q2 - bb * q1.left_shift(dd)
            r2, q2 = primitive_pair(r2, q2)
        r0, q0, r1, q1 = (r1, q1, r2, q2)
        steps += 1
        if steps % 500 == 0:
            print('progress', k, steps, 'remainder degree', r1.degree(), 'sec', round(time.time() - start, 1), flush=True)
    (Q1, R1), (Q2, R2) = keepers
    cross = Q1 * R2 - Q2 * R1
    require(cross.degree() == T and all((cross[i] == 0 for i in range(T))), 'cross.degree() == T and all((cross[i] == 0 for i in range(T)))')
    delta = int(cross[T])
    V1 = [int(Q1[i]) for i in range(c + 2)] + [int(R1[i]) for i in range(c + 1)]
    V2 = [int(Q2[i]) for i in range(c + 2)] + [int(R2[i]) for i in range(c + 1)]
    a = sum((x * x for x in V1))
    bb = sum((x * x for x in V2))
    cc = sum((x * y for x, y in zip(V1, V2)))
    area2 = a * bb - cc * cc
    ratio_log = 0.5 * log2(area2) - log2(abs(delta))
    q_area2 = sum((int(x) ** 2 for x in Q1.coeffs())) * sum((int(x) ** 2 for x in Q2.coeffs())) - sum((int(Q1[i]) * int(Q2[i]) for i in range(c + 2))) ** 2
    q_ratio_log = 0.5 * log2(q_area2) - log2(abs(delta))
    out = {'k': k, 'delta': str(delta), 'area2': str(area2), 'q_area2': str(q_area2), 'ratio_log': ratio_log, 'q_ratio_log': q_ratio_log, 'steps': steps, 'seconds': time.time() - start}
    OUTPUT.joinpath((OUTPUT / f'pade_euclid_{k}.json').name).write_text(json.dumps(out, indent=2) + '\n')
    print({key: value for key, value in out.items() if key not in ('delta', 'area2', 'q_area2')}, flush=True)
if __name__ == '__main__':
    main(int(sys.argv[1]))

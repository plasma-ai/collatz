"""Exact common-slope affine recodings using the previous depth in {2,3,4}."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json

from flint import fmpq_mat, fmpz_mat

BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'output'
ASSETS = BASE/'assets'
DEPTHS = (2, 3, 4)
DEPOSITS = {d: tuple(3**d + 2**k * 3**(d-k) - 2**(d+1)
                     for k in range(d+1)) for d in DEPTHS}
EXPECTED = {
    (Fraction(32), (Fraction(-5),)*3): -3,
    (Fraction(36), (Fraction(-5),)*3): 0,
    (Fraction(48), (Fraction(-7),)*3): -2,
    (Fraction(54), (Fraction(-7),)*3): 1,
    (Fraction(72), (Fraction(-10),)*3): -1,
    (Fraction(81), (Fraction(-10),)*3): 2,
    (Fraction(256,9), (Fraction(-5), Fraction(-47,9), Fraction(-50,9))): -6,
}


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def literal_checks():
    total = 0
    for depths in product(DEPTHS, repeat=5):
        # The final two odd steps certify every displayed anchor's v coordinate.
        full_depths = depths+(2,)
        bits = [b for d in full_depths for b in [1]*d+[0]]
        deposit = 0
        for i, b in enumerate(bits):
            if b:
                deposit = 3*deposit + 2**i
        modulus = 2**len(bits)
        seed = -deposit * pow(3**sum(bits), -1, modulus) % modulus or modulus
        orbit = [seed]
        for b in bits:
            need(orbit[-1] % 2 == b, 'literal positive input history')
            orbit.append(step(orbit[-1]))
        times = [0]
        for d in full_depths:
            times.append(times[-1]+d+1)
        for (a, potentials), shift in EXPECTED.items():
            for j in range(2, 6):
                r = full_depths[j-1]
                v = Fraction(orbit[times[j]]+5, 36)
                need(v.denominator == 1, 'integer anchor coordinate')
                residue = {2: 0, 3: 5, 4: 53}[r]
                need(v % 3**r == residue, 'previous-depth integer guard')
                y = a*v+potentials[r-2]
                need(y.denominator == 1 and y > 0, 'integer positive recoding')
                need(y == orbit[times[j]+shift], 'recoding is the stated time shift')
                if j < 5:
                    d = full_depths[j]
                    c = (2**(d-2)-3**(d-2))*a + 2**(d+1)*potentials[d-2] - 3**d*potentials[r-2]
                    k = DEPOSITS[d].index(c)
                    for b in [1]*k+[0]+[1]*(d-k):
                        need(y % 2 == b, 'literal output block')
                        y = step(y)
                    next_v = Fraction(orbit[times[j+1]]+5, 36)
                    need(y == a*next_v+potentials[d-2], 'output reaches next recoded anchor')
        k = depths[0]+depths[1]-4
        need(0 <= k <= depths[0], 'two-block prefix leaves only initial odd steps')
        need(orbit[k] >= seed and (orbit[k] == seed) == (k == 0),
             'seventh map does not improve original source after two blocks')
        total += 1
    return total


def main():
    # q_d b_d - p_d b_r + e_d a = C_(r,d), where r is the previous depth.
    edges = [(r, d) for r in DEPTHS for d in DEPTHS]
    rows = []
    for r, d in edges:
        row = [2**(d-2) - 3**(d-2), 0, 0, 0]
        row[d-1] += 2**(d+1)
        row[r-1] -= 3**d
        rows.append(row)
    selected, basis = [], []
    for i, row in enumerate(rows):
        if fmpz_mat(basis + [row]).rank() > len(basis):
            selected.append(i)
            basis.append(row)
    need(len(basis) == 4, 'all four real unknowns determined')
    inverse = fmpq_mat(basis).inv()
    inverse = [[Fraction(str(inverse[i, j])) for j in range(4)]
               for i in range(4)]
    tested, solutions = 0, []
    for rhs in product(*(DEPOSITS[edges[i][1]] for i in selected)):
        tested += 1
        solution = [sum(c*b for c, b in zip(row, rhs)) for row in inverse]
        values = [sum(c*b for c, b in zip(row, solution)) for row in rows]
        if all(v in DEPOSITS[d] for v, (r, d) in zip(values, edges)):
            solutions.append(dict(a=str(solution[0]),
                                  potentials=list(map(str, solution[1:])),
                                  output_deposits=list(map(int, values))))
    differences = None
    for d in DEPTHS:
        current = {Fraction(x-y, 3**d) for x in DEPOSITS[d] for y in DEPOSITS[d]}
        differences = current if differences is None else differences & current
    need(differences == {Fraction(0), Fraction(2,9), Fraction(-2,9),
                         Fraction(1,3), Fraction(-1,3),
                         Fraction(5,9), Fraction(-5,9)},
         'complete potential-difference intersection')
    found = {(Fraction(s['a']), tuple(map(Fraction, s['potentials']))) for s in solutions}
    need(found == set(EXPECTED), 'complete seven-map classification')
    histories = literal_checks()
    result = dict(depths=DEPTHS, deposit_sets=DEPOSITS, edges=edges, rows=rows,
                  selected_rows=selected, tested=tested,
                  possible_potential_differences=list(map(str, sorted(differences))),
                  solutions=solutions, positive_literal_histories=histories,
                  time_shifts=[dict(a=str(a), potentials=list(map(str,b)), shift=s)
                               for (a,b),s in EXPECTED.items()])
    (HERE / 'previous_depth_profile.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()

"""Reversed weighted moment formulation and the scope of zero-contact columns."""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from slack import cs, word

def run(kind, N, M, checkD):
    data = json.loads((HERE / f'rectangular_{kind}_{N}_{M}.json').read_text())
    f = cs.word_coefficients(word(kind), M + 1)
    coeff = [F(f.get(j, 0) * 2 ** j, 3 ** j) for j in range(M)]
    partial = []
    acc = F(1)
    for x in coeff:
        acc += x
        partial.append(acc)
    records = []
    for rec in data['records']:
        D = rec['degree']
        r = M - D
        silent = [k for k in range(D + 1) if all((f.get(k + j, 0) == 0 for j in range(1, r)))]
        out = dict(kind=kind, N=M, degree=D, contact_deficit=r, silent_columns=len(silent), first_silent=silent[:4], checked_moments=D == checkD)
        if D == checkD:
            for lift in rec['lifts']:
                p = list(map(F, lift['coefficients']))
                x = [p[i] * 2 ** i * 3 ** (D - i) for i in range(D + 1)]
                u = x[::-1]
                a, b = map(int, lift['image'])
                require(sum(u) == a and sum((u[k] * partial[k] for k in range(D + 1))) == b, 'sum(u) == a and sum((u[k] * partial[k] for k in range(D + 1))) == b')
                for j in range(1, r):
                    require(sum((u[k] * coeff[k + j] for k in range(D + 1))) == 0, 'sum((u[k] * coeff[k + j] for k in range(D + 1))) == 0')
                if not silent:
                    require(min(u) < 0 < max(u), 'min(u) < 0 < max(u)')
                    require(sum((abs(t) for t in u)) > abs(a), 'sum((abs(t) for t in u)) > abs(a)')
        records.append(out)
        print(kind, M, D, 'deficit', r, 'silent', len(silent), flush=True)
    return records
if __name__ == '__main__':
    result = []
    for case in (('tm', 40, 80, 50), ('tm', 40, 190, -1), ('burst', 120, 170, 106), ('seed27', 20, 40, 25), ('seed16063', 24, 80, 50)):
        result += run(*case)
    (HERE / 'moment.json').write_text(json.dumps(result, indent=2) + '\n')

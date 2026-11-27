"""Exact contact innovations with the FINAL source inside every summand."""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from metric_blocks import fm, frac, dump, metric, chart_matrix
from slack import DB, G, J, word

def tr(A):
    return sum((frac(A[i, i]) for i in range(A.nrows())))

def run(kind, N, M):
    w = word(kind)
    a, b = (DB.setup(w, N), DB.setup(w, M))
    require(a and b, 'a and b')
    ap, _ = G.guarded_chart(a)
    bp, _ = G.guarded_chart(b)
    Ha, _, _, _ = metric(b['f'], a['n'], N)
    Hr, H0, E, rows = metric(b['f'], b['n'], N)
    Hb, _, _, _ = metric(b['f'], b['n'], M)
    contacts = list(range(max(N, b['n'] + 1), M))
    delta = fm([[sum((P[i] * b['f'].get(L - i, 0) for i in range(len(P)))) for L in contacts] for P, B in rows])
    Z = H0.solve(E)
    R = delta.transpose() * Z * Hr
    S = delta.transpose() * H0.solve(delta) - R * Hr.inv() * R.transpose()
    X, Y = (chart_matrix(ap), chart_matrix(bp))
    A = X.transpose() * Ha * X
    Ai = A.inv()
    U = R * Y
    exact = tr(Ai * (U.transpose() * S.solve(U)))
    require(exact == tr(Ai * (Y.transpose() * (Hb - Hr) * Y)), 'exact == tr(Ai * (Y.transpose() * (Hb - Hr) * Y))')
    diag = F(0)
    for i in range(S.nrows()):
        ui = fm([[frac(U[i, 0]), frac(U[i, 1])]])
        diag += tr(Ai * (ui.transpose() * ui)) / frac(S[i, i])
    work = [[frac(S[i, j]) for j in range(S.ncols())] for i in range(S.nrows())]
    rhs = [[frac(U[i, j]) for j in range(2)] for i in range(U.nrows())]
    records = []
    for i, L in enumerate(contacts):
        pivot = work[i][i]
        require(pivot > 0, 'pivot > 0')
        ui = fm([rhs[i]])
        term = tr(Ai * (ui.transpose() * ui)) / pivot
        require(term >= 0, 'term >= 0')
        records.append(dict(contact=L, conditional_variance=str(pivot), unconditional_variance=str(frac(S[i, i])), variance_ratio=str(pivot / frac(S[i, i])), residual=[str(t) for t in rhs[i]], joint_term=str(term), fraction=str(term / exact)))
        for j in range(i + 1, len(contacts)):
            k = work[j][i] / pivot
            rhs[j] = [rhs[j][v] - k * rhs[i][v] for v in range(2)]
            for h in range(j, len(contacts)):
                val = work[j][h] - k * work[i][h]
                work[j][h] = work[h][j] = val
    require(sum((F(r['joint_term']) for r in records)) == exact, "sum((F(r['joint_term']) for r in records)) == exact")
    pairs = []
    for i in range(S.nrows()):
        for j in range(i):
            corr = frac(S[i, j]) ** 2 / (frac(S[i, i]) * frac(S[j, j]))
            require(corr < 1, 'corr < 1')
            pairs.append((corr, i, j))
    corr, i, j = max(pairs)
    top = sorted(records, key=lambda r: F(r['joint_term']), reverse=True)[:5]
    result = dict(kind=kind, oldN=N, newN=M, exact_correction=str(exact), diagonal_surrogate=str(diag), correction_over_diagonal=str(exact / diag), max_correlation_squared=str(corr), correlated_contacts=[contacts[i], contacts[j]], records=records, top_contacts=[r['contact'] for r in top])
    (HERE / ('innovations_' + kind + '_' + str(N) + '_' + str(M) + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print('correction/diagonal', float(exact / diag), 'log2', J.lg(exact / diag), flush=True)
    print('1-max correlation squared', float(1 - corr), 'contacts', contacts[i], contacts[j], flush=True)
    print('top contact fractions', [(r['contact'], float(F(r['fraction']))) for r in top], flush=True)
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))

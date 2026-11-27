"""Independent rectangular Schur formula in reversed weighted coordinates."""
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
    return frac(A[0, 0] + A[1, 1])

def run(kind, N, M, D):
    data = json.loads((HERE / f'rectangular_{kind}_{N}_{M}.json').read_text())
    rec = next((r for r in data['records'] if r['degree'] == D))
    w = word(kind)
    a, b = (DB.setup(w, N), DB.setup(w, M))
    require(a and b, 'a and b')
    ap, _ = G.guarded_chart(a)
    bs = [F(b['f'].get(j, 0) * 2 ** j, 3 ** j) for j in range(M)]
    beta = []
    total = F(1)
    for k in range(D + 1):
        total += bs[k]
        beta.append(total)
    V = fm([[1, beta[k]] for k in range(D + 1)])
    A = fm([[bs[k + l] for l in range(1, M - D)] for k in range(D + 1)])
    Hr = (V.transpose() * V).inv()
    R = A.transpose() * V * Hr
    S = A.transpose() * A - R * Hr.inv() * R.transpose()
    require(S.det() > 0, 'S.det() > 0')
    correction = R.transpose() * S.solve(R)
    H = Hr + correction
    expected = fm([[F(v) for v in row] for row in rec['metric']])
    require(H == expected, 'H == expected')
    Ha, _, _, _ = metric(b['f'], a['n'], N)
    X = chart_matrix(ap)
    G0 = X.transpose() * Ha * X
    Q = 1 << b['H']
    U = [[int(v) for v in c] for c in rec['U']]
    Y = fm([[F(U[j][0], Q) for j in range(2)], [F(Q * U[j][1] - b['rho'] * U[j][0], Q) for j in range(2)]])
    W = R * Y
    tau0 = tr(G0.inv() * (Y.transpose() * Hr * Y))
    tauc = tr(G0.inv() * (W.transpose() * S.solve(W)))
    tau = tau0 + tauc
    require(tau == tr(G0.inv() * (Y.transpose() * H * Y)), 'tau == tr(G0.inv() * (Y.transpose() * H * Y))')
    C = F(rec['full_operator'])
    require(C * C <= (D + 1) * tau, 'C * C <= (D + 1) * tau')
    diag = F(0)
    for i in range(W.nrows()):
        wi = fm([[frac(W[i, 0]), frac(W[i, 1])]])
        diag += tr(G0.inv() * (wi.transpose() * wi)) / frac(S[i, i])
    out = dict(kind=kind, oldN=N, newN=M, degree=D, contact_count=S.nrows(), surviving_evaluation_kernel_dimension=2 * D - M, tau=str(tau), tau0=str(tau0), tauc=str(tauc), diagonal_surrogate=str(diag), correction_over_diagonal=str(tauc / diag), log_trace_bound=J.lg(tau) / 2, log_l1_upper=J.lg((D + 1) * tau) / 2, actual_log_l1=J.lg(C), full_identity_checked=True)
    (HERE / f'moment_schur_{kind}_{N}_{M}_{D}.json').write_text(json.dumps(out, indent=2) + '\n')
    print(kind, N, M, D, 'logtrace', out['log_trace_bound'], 'l1 upper', out['log_l1_upper'], 'actual', out['actual_log_l1'], 'correction/diagonal', float(tauc / diag), flush=True)
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))

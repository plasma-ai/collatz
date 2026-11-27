"""Exact Schur-metric composition with the full source refinement.

The block identity is derived for the P-only coefficient norm.
Its separated contact price is compared with the complete source operator.
"""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
from math import ceil
from flint import fmpq, fmpq_mat
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from slack import DB, G, V, J, cs, word

def fm(rows):
    return fmpq_mat([[fmpq(F(x).numerator, F(x).denominator) for x in row] for row in rows])

def frac(x):
    return F(int(x.numerator), int(x.denominator))

def dump(A):
    return [[str(frac(A[i, j])) for j in range(A.ncols())] for i in range(A.nrows())]

def psd(A):
    require(A.nrows() == A.ncols() == 2, 'A.nrows() == A.ncols() == 2')
    require(A[0, 1] == A[1, 0], 'A[0, 1] == A[1, 0]')
    return A[0, 0] >= 0 and A[1, 1] >= 0 and (A.det() >= 0)

def upper(A, B):
    """Smallest integer e with B <= 2^(2e) A; exact predicate."""
    e = 0

    def ok(k):
        t = F(2) ** (2 * k)
        return psd(A * fmpq(t.numerator, t.denominator) - B)
    while not ok(e):
        e += 1
    while ok(e - 1):
        e -= 1
    return e

def metric(f, D, L):
    rows = []
    if L <= D + 1:
        for i in range(D + 1):
            rows.append(([int(j == i) for j in range(D + 1)], [f.get(j - i, 0) for j in range(D + 1)]))
    else:
        base = cs.module(f, L)
        for P, B in base:
            deg = cs.degree((P, B))
            for j in range(D - deg + 1):
                rows.append(([0] * j + [int(P[i]) for i in range(D - j + 1)], [0] * j + [int(B[i]) for i in range(D - j + 1)]))
    weights = [2 ** i * 3 ** (D - i) for i in range(D + 1)]
    BW = fm([[c * w for c, w in zip(P, weights)] for P, B in rows])
    H0 = BW * BW.transpose()
    ev = []
    for P, B in rows:
        a = cs.dot(P, weights)
        ev.append((a, a + cs.dot(B, weights)))
    E = fm(ev)
    require(E.rank() == 2 and H0.rank() == len(rows), 'E.rank() == 2 and H0.rank() == len(rows)')
    Z = H0.solve(E)
    H = (E.transpose() * Z).inv()
    require(psd(H) and H.det() > 0, 'psd(H) and H.det() > 0')
    return (H, H0, E, rows)

def chart_matrix(S):
    U = J.cols_to_mat(S['U'])
    Q = 1 << S['H']
    return fm([[F(U[0][j], Q) for j in range(2)], [F(Q * U[1][j] - S['rho'] * U[0][j], Q) for j in range(2)]])

def run(kind, N, M):
    w = word(kind)
    a = DB.setup(w, N)
    b = DB.setup(w, M)
    require(a and b, 'a and b')
    ap, _ = G.guarded_chart(a)
    bp, _ = G.guarded_chart(b)
    Ha, _, _, _ = metric(b['f'], a['n'], N)
    Hr, H0, E, rows = metric(b['f'], b['n'], N)
    rank_relaxed = len(rows)
    Hb, _, _, _ = metric(b['f'], b['n'], M)
    require(psd(Ha - Hr), 'isometric q-shift gives quotient contraction')
    require(psd(Hb - Hr), 'contact inclusion gives quotient expansion')
    relevant = list(range(max(N, b['n'] + 1), M))
    delta = fm([[sum((P[i] * b['f'].get(L - i, 0) for i in range(len(P)))) for L in relevant] for P, B in rows])
    require(len(relevant) == len(rows) - 2 and delta.rank() == len(relevant), 'len(relevant) == len(rows) - 2 and delta.rank() == len(relevant)')
    Z = H0.solve(E)
    R = delta.transpose() * Z * Hr
    covariance = delta.transpose() * H0.solve(delta) - R * Hr.inv() * R.transpose()
    require(covariance.det() > 0, 'covariance.det() > 0')
    correction = R.transpose() * covariance.solve(R)
    require(Hb == Hr + correction, 'Hb == Hr + correction')
    one = []
    if M - N <= 8:
        H = Hr
        for L in range(N, M):
            H, H0, E, rows = metric(b['f'], b['n'], L)
            new, _, _, _ = metric(b['f'], b['n'], L + 1)
            delta = fm([[sum((P[i] * b['f'].get(L - i, 0) for i in range(len(P)))) - (B[L] if L < len(B) else 0)] for P, B in rows])
            Z = H0.solve(E)
            r = delta.transpose() * Z * H
            s = (delta.transpose() * H0.solve(delta) - r * H.inv() * r.transpose())[0, 0]
            if s == 0:
                require(r == fm([[0, 0]]) and new == H, 'r == fm([[0, 0]]) and new == H')
                continue
            require(s > 0, 's > 0')
            require(new == H + r.transpose() * r / s, 'new == H + r.transpose() * r / s')
            factor = frac(new.det() / H.det())
            one.append(dict(L=L, s=str(frac(s)), determinant_ratio=str(factor)))
    A = chart_matrix(ap)
    B = chart_matrix(bp)
    old = A.transpose() * Ha * A
    released = B.transpose() * Hr * B
    unchanged = B.transpose() * Ha * B
    final = B.transpose() * Hb * B

    def trace(A):
        return frac(A[0, 0] + A[1, 1])
    tau0 = trace(old.inv() * released)
    tau_correction = trace(old.inv() * (B.transpose() * correction * B))
    tau = trace(old.inv() * final)
    require(tau == tau0 + tau_correction and tau0 > 0 and (tau_correction >= 0), 'tau == tau0 + tau_correction and tau0 > 0 and (tau_correction >= 0)')
    require(psd(old * fmpq(tau.numerator, tau.denominator) - final), 'psd(old * fmpq(tau.numerator, tau.denominator) - final)')
    rel = old.inv() * final
    require(frac(rel.det()) <= tau * tau / 4, 'frac(rel.det()) <= tau * tau / 4')
    e_full = upper(old, final)
    e_source = upper(old, unchanged)
    e_release = upper(Ha, Hr)
    e_contact = upper(Hr, Hb)
    detprice = frac(Hb.det() / Hr.det())
    require(psd(Hr * fmpq(detprice.numerator, detprice.denominator) - Hb), 'psd(Hr * fmpq(detprice.numerator, detprice.denominator) - Hb)')
    require(e_full <= e_source + e_release + e_contact, 'e_full <= e_source + e_release + e_contact')
    data = V.record('metric_' + kind, a, b, {})
    result = dict(kind=kind, oldN=N, newN=M, oldH=a['H'], newH=b['H'], rank_relaxed=rank_relaxed, full_L2_upper_exponent=e_full, source_L2_upper_exponent=e_source, release_L2_upper_exponent=e_release, contact_L2_upper_exponent=e_contact, separated_L2_upper_exponent=e_source + e_release + e_contact, log_contact_determinant_price=J.lg(detprice) / 2, contact_determinant_ratio=str(detprice), tau=str(tau), tau_released=str(tau0), tau_correction=str(tau_correction), log_trace_cost=J.lg(tau) / 2, correction_trace_fraction=str(tau_correction / tau), contact_covariance_rank=covariance.nrows(), old_metric=dump(Ha), released_metric=dump(Hr), new_metric=dump(Hb), exact_rank_one_updates=one, full_l1=data)
    print(kind, N, M, 'full L2 <= 2^', e_full, 'separated <=2^', result['separated_L2_upper_exponent'], 'contact determinant price', round(J.lg(detprice) / 2, 6), flush=True)
    print('complete trace cost', round(J.lg(tau) / 2, 6), 'correction fraction', float(tau_correction / tau), flush=True)
    (HERE / ('metric_' + kind + '_' + str(N) + '_' + str(M) + '.json')).write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))

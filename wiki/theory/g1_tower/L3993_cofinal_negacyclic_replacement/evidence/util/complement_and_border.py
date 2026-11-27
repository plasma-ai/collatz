"""First test of the actual coupled complement and small limiting border."""
from checks import require
from pathlib import Path
import json, math
from flint import fmpz, fmpz_mat, fmpq_mat, fmpq
from negacyclic_inverse import aligned, negacyclic, minval, inv_scaled_modular, matrix_mod, vp
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def limiting_border(B):
    Fi = fmpq_mat(negacyclic(B)).inv()
    j = [sum((Fi[i, k] for k in range(B)), fmpq(0)) for i in range(B)]
    h = sum(j, fmpq(0)) - fmpq(1, 5)
    inds = [B - 1 - i for i in range(3)]
    R = fmpq_mat(4, 4)
    for i in range(3):
        for k in range(3):
            R[i, k] = Fi[inds[i], inds[k]]
        R[i, 3] = R[3, i] = j[inds[i]]
    R[3, 3] = h
    det = R.det()
    return dict(B=B, residual=str(det), valuation=vp(det.p) - vp(det.q) if det else None, inverse_loss=max((-vp(R.inv()[i, k].p) + vp(R.inv()[i, k].q) for i in range(4) for k in range(4) if R.inv()[i, k])) if det else None)

def complement(B):
    row, X, k, R = aligned(2 * B, precision=240 * B + 512, full=True)
    mu = row['mu']
    g = k - mu
    require(all((x % fmpz(3) ** g == 0 for rr in X.tolist() for x in rr)), 'all((x % fmpz(3) ** g == 0 for rr in X.tolist() for x in rr))')
    X = fmpz_mat(X.nrows(), X.ncols(), [x // fmpz(3) ** g for rr in X.tolist() for x in rr])
    R -= g
    n = 3 * B
    E = fmpz_mat(n, n, [X[i, j] for i in range(n) for j in range(n)])
    F = fmpz_mat(n, B, [X[i, n + j] for i in range(n) for j in range(B)])
    C = fmpz_mat(B, B, [X[n + i, n + j] for i in range(B) for j in range(B)])
    c = minval(C, R)
    f = minval(F, R)
    prec = min(R - c, 112 * B + 256)
    require(R - c >= prec and R - f >= prec, 'R - c >= prec and R - f >= prec')
    q = fmpz(3) ** prec
    C0 = fmpz_mat(B, B, [x // fmpz(3) ** c % q for rr in C.tolist() for x in rr])
    print('complement state', B, 'full_mu', mu, 'c', c, 'f', f, flush=True)
    CI, kc, rem, piv = inv_scaled_modular(C0, prec)
    extra = max(0, c + kc - 2 * f)
    scale = mu + extra
    Q = fmpz(3) ** min(rem, R - f)
    FV = fmpz_mat(n, B, [x // fmpz(3) ** f % Q for rr in F.tolist() for x in rr])
    Y = matrix_mod(fmpz(3) ** extra * E - fmpz(3) ** (extra + 2 * f - c - kc) * FV * CI * FV.transpose(), Q)
    low = minval(Y, min(rem, R - f))
    print('complement precision', B, 'kc', kc, 'rem', rem, 'extra', extra, 'low', low, flush=True)
    require(low < min(rem, R - f), 'low < min(rem, R - f)')
    ans = scale - low
    if B in (8, 16, 32, 64):
        require(ans == {8: 0, 16: 0, 32: 0, 64: 4}[B], 'ans == {8: 0, 16: 0, 32: 0, 64: 4}[B]')
    return dict(B=B, d=n, b=4 * B + 1, full_mu=mu, complement_min=c, cross_min=f, normalized_complement_smith=piv, mu=ans, precision_after_inverse=rem, sufficient=ans < 40 * B + 7)
if __name__ == '__main__':
    out = {'residuals': [], 'complements': []}
    for B in (4, 8, 16, 32, 64, 128):
        row = limiting_border(B)
        out['residuals'].append(row)
        print(row, flush=True)
    for B in (8, 16, 32, 64):
        row = complement(B)
        out['complements'].append(row)
        print(row, flush=True)
        (OUTPUT / 'complement_and_border.json').write_text(json.dumps(out, indent=2))

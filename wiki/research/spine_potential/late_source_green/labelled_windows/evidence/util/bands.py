"""Band census of half-descent late heads (finite diagnostic).
For n in [2^k,2^(k+1)), h=k, shortcut T, lambda_t=3^o_t/2^t, s=1/4:
  late(n)=sum_{h<=t<sigma(n)} lambda_t^s  (sigma: first t>=1 with T^t n<=n/2)
Reports per band: max two-window exponent log2(lambda_t)/k over h<=t<2h in head,
max over head of log2(lambda)/k, max late/n^(1/4), 2^(-5k/4)*sum late,
and the largest state seen before the half descent."""
import numpy as np
L3, L2 = np.log(3.0), np.log(2.0)
def band(k):
    n = np.arange(1 << k, 1 << (k + 1), dtype=np.int64)
    y = n.copy(); o = np.zeros_like(n); idx = np.arange(n.size)
    late = np.zeros(n.size); mx2 = np.full(n.size, -np.inf); mxall = np.full(n.size, -np.inf)
    t = 0; h = k; big = 0
    while idx.size:
        ll = (o * L3 - t * L2) / L2  # log2 lambda_t
        if t >= h:
            late[idx] += np.exp2(ll / 4)
            np.maximum.at(mxall, idx, ll)
            if t < 2 * h:
                np.maximum.at(mx2, idx, ll)
        if int(y.max()) > (2**63-2)//3:
            raise ArithmeticError("pre-step overflow guard")
        if t >= 20000:
            raise ArithmeticError("head horizon guard")
        odd = (y & 1).astype(bool)
        y = np.where(odd, (3 * y + 1) >> 1, y >> 1); o = o + odd
        big = max(big, int(y.max()))
        if big > (1 << 61): raise SystemExit('overflow risk')
        t += 1
        keep = 2 * y > n[idx]
        idx, y, o = idx[keep], y[keep], o[keep]
    nf = n.astype(float)
    r = late / nf ** 0.25
    j = int(np.argmax(r))
    fin2 = mx2[np.isfinite(mx2)]
    print(f"k={k} E2={fin2.max()/k if fin2.size else float('nan'):.4f} "
          f"Eall={mxall[np.isfinite(mxall)].max()/k:.4f} "
          f"maxLate/n^.25={r[j]:.4f}@{int(n[j])} "
          f"U={2.0**(-1.25*k)*late.sum():.4e} "
          f"frac_late={np.isfinite(mx2).mean():.4e} maxstate_log2={np.log2(big):.2f}", flush=True)
def run():
    for k in range(4, 23):
        band(k)

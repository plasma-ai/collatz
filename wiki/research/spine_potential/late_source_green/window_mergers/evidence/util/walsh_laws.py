"""Floating calendar-truncation tests, retaining exact integer paths.

Sources are cut off explicitly. Missing larger-source arrivals are not claimed
zero. On bands below the source cutoff the generation-zero term is complete.
"""

import json
import sys
import numpy as np

S = 0.25
C0, C1 = 0.5**S, 1.5**S
PHI = (C0 + C1) / 2
KAP = (C0 - C1) / (C0 + C1)


def fwht(a):
    a = a.copy()
    d = 1
    while d < len(a):
        b = a.reshape(-1, 2, d)
        a = np.stack([b[:, 0] + b[:, 1], b[:, 0] - b[:, 1]], axis=1).reshape(-1)
        d *= 2
    return a


def run(K, HM):
    Ts = [0, 8, 12, 16, 20, 24, 32, 48, 64, 96, 160, 256]
    laws = {h: np.zeros((len(Ts), 1 << h)) for h in range(6, HM + 1)}
    g1 = {h: np.zeros(1 << h) for h in range(6, HM + 1)}
    x = np.arange(1, 1 << (K + 1), dtype=np.int64)
    original = x.copy()
    u = x + 1
    a = np.ones(len(x))
    while True:
        d = u % 3 == 0
        if not d.any():
            break
        a[d] *= 2
        u[d] //= 3
    w = a / (x.astype(float) + 1) ** 1.25
    time = np.zeros_like(x)
    for gen in range(200):
        keep = (x > 2) & (time <= max(Ts))
        x, w, time, original = x[keep], w[keep], time[keep], original[keep]
        if not len(x):
            break
        H = np.floor(np.log2(x.astype(float))).astype(np.int64)
        H[(np.int64(1) << H) > x] -= 1
        y = x.copy()
        o = np.zeros_like(x)
        q = np.zeros_like(x)
        if int(H.max()) >= 62:
            raise RuntimeError('parity representation guard')
        for k in range(int(H.max())):
            active = H > k
            odd = active & ((y & 1) != 0)
            even = active & ~odd
            if odd.any() and y[odd].max() > (np.iinfo(np.int64).max - 1) // 3:
                raise RuntimeError('integer overflow guard')
            q[odd] |= np.int64(1) << k
            y[odd] = (3 * y[odd] + 1) // 2
            y[even] //= 2
            o += odd
        for h in laws:
            sel = H == h
            if not sel.any():
                continue
            if gen == 1:
                g1[h] += np.bincount(q[sel], weights=w[sel], minlength=1 << h)
            for ti, T in enumerate(Ts):
                st = sel & (time <= T)
                if st.any():
                    laws[h][ti] += np.bincount(q[st], weights=w[st], minlength=1 << h)
        if gen == 1:
            for kk in [8, 12, 16, K]:
                sel = (original >= (1 << kk)) & (original < (1 << (kk + 1)))
                if not sel.any():
                    continue
                hm = int(H[sel].max())
                ss = sel & (H == hm)
                if len(x[ss]) != 1:
                    raise RuntimeError(('top atom claim', kk, len(x[ss])))
                print(
                    json.dumps(
                        dict(
                            test='single_source_band_g1_top',
                            K=kk,
                            H=hm,
                            m=int(original[ss][0]),
                            x=int(x[ss][0]),
                            S_abs=(1 + abs(KAP)) ** hm,
                            absolute_contraction_bound=C1**hm,
                            actual_ratio=float(
                                np.exp((o[ss][0] * np.log(3) - hm * np.log(2)) * S)
                            ),
                        )
                    ),
                    flush=True,
                )
        w *= np.exp((o * np.log(3) - H * np.log(2)) * S)
        time += H
        x = y
    else:
        raise RuntimeError('generation cap')
    for h in laws:
        wt = np.array([int(i).bit_count() for i in range(1 << h)])
        kl = KAP**wt
        ka = abs(KAP) ** wt
        for tag, aa in [('generation1', g1[h])] + [
            (f'time_{t}', laws[h][i]) for i, t in enumerate(Ts)
        ]:
            mass = float(aa.sum())
            if mass == 0:
                continue
            ah = fwht(aa)
            signed = float(PHI**h * np.dot(kl, ah) / mass)
            absolute = float(np.dot(ka, np.abs(ah)) / mass)
            print(
                json.dumps(
                    dict(
                        test='walsh_cutoff',
                        source_max=(1 << (K + 1)) - 1,
                        H=h,
                        cutoff=tag,
                        mass=mass,
                        rho=signed,
                        S_abs=absolute,
                        absolute_ratio=absolute * PHI**h,
                    )
                ),
                flush=True,
            )


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]))

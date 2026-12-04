'Diagnostic signed Syracuse pairings; no floating output is a certificate.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

import json
import math
import sys
from pathlib import Path
import numpy as np
from residue_arrays import block, tail

def source_data(h, sign):
    s = np.arange(1, 1 << h, 2, dtype=np.int64)
    r = s.copy()
    k = np.zeros_like(s)
    for _ in range(h):
        odd = r & 1
        r = np.where(odd, (3 * r + sign) // 2, r // 2)
        k += odd
    return (s + (1 << h), r, k)

def test(h, sign, ks):
    x, r, k = source_data(h, sign)
    rows = []
    for kk in ks:
        P = 3 ** kk
        rr = r[k == kk]
        xx = x[k == kk]
        N = len(rr)
        z = np.arange(P, 2 * P, dtype=np.int64)
        e, v, y = tail(z, sign)
        survive = y * P >= (1 << h) * z
        u, D, end, _ = block(y, sign)
        g = np.sqrt(3.0 ** (kk + e + u) / 2.0 ** (h + v + D))
        f = np.where(survive, g, 0.0)
        hist = np.bincount(rr, minlength=P)
        mh = np.fft.fft(hist)
        fh = np.fft.fft(f)
        terms = (mh * fh.conj()).real / P
        ref = N * float(f.mean())
        proxy = float(f[rr].sum())
        ey, vy, yy = tail(P + rr, sign)
        uu, DD, _, _ = block(yy, sign)
        native = float(np.where(yy >= xx, np.sqrt(3.0 ** (kk + ey + uu) / 2.0 ** (h + vy + DD)), 0.0).sum())
        row = {'h': h, 'sign': sign, 'k': kk, 'N': N, 'P': P, 'native': native, 'proxy': proxy, 'reference': ref, 'strip': native - proxy, 'pairing': float(terms[1:].sum()), 'parseval_error': float(terms.sum()) - proxy, 'magnitude_total': float(np.abs(mh[1:] * fh[1:]).sum() / P), 'support': int(np.count_nonzero(hist)), 'multiplicity': int(hist.max())}
        row['large_spectra'] = {}
        for delta in (0.0, 0.1, 0.2, 0.3):
            mask = np.abs(mh) > N ** (0.5 + delta)
            mask[0] = False
            row['large_spectra'][str(delta)] = {'count': int(mask.sum()), 'signed': float(terms[mask].sum()), 'absolute': float(np.abs(mh[mask] * fh[mask]).sum() / P), 'fraction_f_energy': float((np.abs(fh[mask]) ** 2).sum() / (np.abs(fh[1:]) ** 2).sum()) if np.any(fh[1:]) else None}
        row['conductor'] = {}
        for c in range(1, kk + 1):
            step = 3 ** (kk - c)
            ix = np.arange(step, P, step)
            ix = ix[ix // step % 3 != 0]
            row['conductor'][str(c)] = {'signed': float(terms[ix].sum()), 'absolute': float(np.abs(mh[ix] * fh[ix]).sum() / P), 'mu_max': float(np.abs(mh[ix]).max() / N)}
        row['binary'] = {}
        maxm = min(20, P.bit_length() + 1)
        for m in range(1, maxm + 1):
            b = np.bincount(rr % (1 << m), minlength=1 << m)
            ft = np.abs(np.fft.fft(b)) / N
            row['binary'][str(m)] = {'max': float(ft[1:].max()), 'odd_max': float(ft[1::2].max()), 'occupied': int(np.count_nonzero(b)), 'max_load': int(b.max()), 'entropy_ceiling': math.log2(N)}
        rows.append(row)
        print(h, sign, kk, N, 'Q/R', native / ref if ref else None, 'strip', native - proxy, 'abs/R', row['magnitude_total'] / ref if ref else None, 'support', row['support'], 'multiplicity', row['multiplicity'], flush=True)
    return rows
if __name__ == '__main__':
    rows = []
    for h in (16, 18, 20):
        rows.extend(test(h, 1, range(math.ceil(h / math.log2(3)) - 1, min(13, h) + 1)))
    rows.extend(test(18, -1, (11, 12, 13)))
    Path(sys.argv[1]).write_text(json.dumps(rows, indent=2))

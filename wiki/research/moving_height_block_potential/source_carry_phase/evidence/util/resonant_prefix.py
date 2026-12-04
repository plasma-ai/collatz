'Finite-prefix carry characters; floating spectral outputs are diagnostics.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, pi, cos, sin, isqrt
from pathlib import Path
import json
import sys
from spectral import source_data
from residue_arrays import block, tail
from paired_residue import carry
import numpy as np

def prefix_states(m):
    """(source residue, count, exact inverse carry), forced first bit odd."""
    states = []
    for s in range(1, 1 << m, 2):
        n = s
        c = 0
        u = 0
        for i in range(m):
            if n & 1:
                n = (3 * n + 1) // 2
                c = 3 * c + (1 << i)
                u += 1
            else:
                n //= 2
        require((1 << m) * n == 3 ** u * s + c, '(1 << m) * n == 3 ** u * s + c')
        states.append((s, u, F(c, 3 ** u)))
    require(len(states) == 1 << m - 1, 'len(states) == 1 << m - 1')
    return states

def tail_mean_bound(h, k, m):
    """Rigorous finite rational bound, including p<=3/4."""
    require(1 <= m <= h and h > 1, '1 <= m <= h and h > 1')
    p = F(k - 1, h - 1)
    r = 2 * (1 - F(2, 3) * p)
    return F(2, 9) * sum((r ** j for j in range(m - 1, h - 1)), F(0))

def prefix_character(h, k, m, d, l, states=None):
    """Predict E exp(-2*pi*i*l*(s+q)/2^d) from the first m bits."""
    require(d <= m <= h, 'd <= m <= h')
    if states is None:
        states = prefix_states(m)
    N = comb(h - 1, k - 1)
    val = 0j
    mass = 0
    for s, u, q in states:
        left = k - u
        if not 0 <= left <= h - m:
            continue
        w = comb(h - m, left)
        mass += w
        phase = l * (F(s, 1) + q) / 2 ** d % 1
        angle = -2 * pi * float(phase)
        val += w / N * complex(cos(angle), sin(angle))
    require(mass == N, 'mass == N')
    error = F(44, 7) * F(abs(l), 1 << d) * tail_mean_bound(h, k, m)
    return (val, error)

def exact_small():
    rows = []
    for h in range(4, 13):
        for k in range(1, h + 1):
            N = comb(h - 1, k - 1)
            qs = [F(carry((0,) + ps, k), 3 ** k) for ps in combinations(range(1, h), k - 1)]
            for m in (1, min(4, h), h):
                mean = F(0)
                fractional_upper = F(0)
                for ps in combinations(range(1, h), k - 1):
                    pos = (0,) + ps
                    q = F(carry(pos, k), 3 ** k)
                    pref = tuple((i for i in pos if i < m))
                    qm = F(carry(pref, len(pref)), 3 ** len(pref))
                    require(qm <= q, 'qm <= q')
                    mean += q - qm
                    rem = q - qm
                    if rem:
                        scale = 1 << 64
                        lo = isqrt(rem.numerator * scale * scale // rem.denominator)
                        require(F(lo, scale) ** 2 <= rem < F(lo + 1, scale) ** 2, 'F(lo, scale) ** 2 <= rem < F(lo + 1, scale) ** 2')
                        fractional_upper += F(lo + 1, scale)
                mean /= N
                fractional_upper /= N
                bound = tail_mean_bound(h, k, m)
                require(mean <= bound, 'mean <= bound')
                for d in range(min(m, 2) + 1):
                    pred, err = prefix_character(h, k, m, d, 1)
                    x, r, kk = source_data(h, 1)
                    rr = r[kk == k]
                    a = 1 << h - d
                    angle = -2 * pi * (a * rr % 3 ** k) / 3 ** k
                    direct = complex(np.exp(1j * angle).mean())
                    require(abs(direct - pred) <= float(err) + 2e-11, 'abs(direct - pred) <= float(err) + 2e-11')
                row = dict(h=h, k=k, m=m, mean_tail=str(mean), bound=str(bound))
                if F(k - 1, h - 1) >= F(3, 4):
                    fb = F(33, 70) * sum((F(483, 500) ** j for j in range(m - 1, h - 1)), F(0))
                    require(fractional_upper <= fb, 'fractional_upper <= fb')
                    row.update(fractional_mean_upper=str(fractional_upper), fractional_bound=str(fb))
                rows.append(row)
    return rows

def unbounded_prefix_test(h, k, m=16):
    require(F(k - 1, h - 1) >= F(19, 20), 'F(k - 1, h - 1) >= F(19, 20)')
    states = prefix_states(m)
    out = []
    for d, l in ((0, 1), (1, 1), (2, 1), (4, 1), (4, 3)):
        pred, err = prefix_character(h, k, m, d, l, states)
        uniform_error = F(110, 21) * F(abs(l), 1 << d) * F(11, 15) ** (m - 1)
        require(err <= uniform_error, 'err <= uniform_error')
        out.append(dict(d=d, l=l, real=pred.real, imag=pred.imag, error=str(err), uniform_error=str(uniform_error)))
    return dict(h=h, k=k, m=m, characters=out)

def spectral_test(h, k, depth=6, harmonics=4):
    P = 3 ** k
    x, r, kk = source_data(h, 1)
    rr = r[kk == k]
    xx = x[kk == k]
    N = len(rr)
    z = np.arange(P, 2 * P, dtype=np.int64)
    e, v, y = tail(z, 1)
    survive = y * P >= (1 << h) * z
    u, D, _, _ = block(y, 1)
    ff = np.where(survive, np.sqrt(3.0 ** (k + e + u) / 2.0 ** (h + v + D)), 0.0)
    hist = np.bincount(rr, minlength=P)
    mh = np.fft.fft(hist)
    fh = np.fft.fft(ff)
    terms = (mh * fh.conj()).real / P
    ref = N * float(ff.mean())
    if not ref:
        return dict(h=h, k=k, empty=True)
    mask = np.zeros(P, dtype=bool)
    band = []
    for d in range(min(depth, h) + 1):
        for l in range(1, harmonics + 1):
            a = l * (1 << h - d) % P
            if a == 0 or mask[a]:
                continue
            mask[a] = mask[P - a] = True
            band.append(dict(d=d, l=l, a=a, mu_real=mh[a].real / N, mu_imag=mh[a].imag / N, f_relative_abs=abs(fh[a]) / fh[0].real, pair_over_reference=float((terms[a] + terms[P - a]) / ref)))
    comp = ~mask
    comp[0] = False
    out = dict(h=h, k=k, N=N, P=P, reference=ref, proxy=float(ff[rr].sum()), total_signed_over_reference=float(terms[1:].sum() / ref), band_signed_over_reference=float(terms[mask].sum() / ref), band_absolute_over_reference=float(np.abs(mh[mask] * fh[mask]).sum() / (P * ref)), complement_signed_over_reference=float(terms[comp].sum() / ref), complement_absolute_over_reference=float(np.abs(mh[comp] * fh[comp]).sum() / (P * ref)), complement_mu_max=float(np.abs(mh[comp]).max() / N), band=band)
    shifted = np.zeros(P, dtype=bool)
    c = min(k, 3)
    for off in range(0, P, 3 ** (k - c)):
        shifted[off] = True
        for a in np.flatnonzero(mask):
            shifted[(off + a) % P] = True
    other = ~shifted
    out['translated_bank'] = dict(count=int(shifted.sum()), signed_including_principal_over_reference=float(terms[shifted].sum() / ref), absolute_including_principal_over_reference=float(np.abs(mh[shifted] * fh[shifted]).sum() / (P * ref)), complement_signed_over_reference=float(terms[other].sum() / ref), complement_absolute_over_reference=float(np.abs(mh[other] * fh[other]).sum() / (P * ref)), complement_mu_max=float(np.abs(mh[other]).max() / N))
    require(abs(float(terms.sum()) - out['proxy']) < 1e-08 * max(1, out['proxy']), "abs(float(terms.sum()) - out['proxy']) < 1e-08 * max(1, out['proxy'])")
    print('PAIR', h, k, 'band', out['band_signed_over_reference'], 'translated remaining magnitude', out['translated_bank']['complement_absolute_over_reference'], flush=True)
    return out
if __name__ == '__main__':
    out = {'exact': exact_small()}
    print('PASS exact finite-prefix weights and rational carry tail bounds', flush=True)
    out['unbounded_examples'] = [unbounded_prefix_test(20 * m, 19 * m + 1) for m in (4, 5, 10, 50)]
    out['spectral'] = [spectral_test(h, k) for h, k in ((10, 9), (12, 11), (14, 13), (16, 13), (18, 13), (20, 13))]
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
    print('PASS prefix character construction and diagnostic spectral pairings')

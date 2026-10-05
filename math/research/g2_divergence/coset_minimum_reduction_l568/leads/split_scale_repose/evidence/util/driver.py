#!/usr/bin/env python3
"""Driver for the split-scale re-pose at the 46075 row.  Exact block
(integers): the unit identity u == -G^{-1} 3^r (3^Delta - 2^S) mod 2^{2S},
the dlog decomposition u = epsilon * 3^s in (Z/2^{2S})* with
s == Delta + r - dlog_3(G) (mod 2^{S-2}), and Lemma W's premise (u_1 odd,
h -> u_1 h mod 2^S a bijection on one consecutive block of 2^S integers,
counted directly).  Measured block (float, numpy): the split-scale
factors at prefix H = floor(2^{2S}/q) -- lambda_pi (mean |Ahat_1| over the
full modulus), the twisted correlation sum T = sum_{h<=H} |Lhat(u h)| *
|Ahat_1(u_1 h)| against fair share H*lambda^2, the untwisted T0 (u = 1),
the bottom- and top-factor means, and the correlation ratio rho.  Writes
a JSON certificate; the verifier owns the recorded-figure comparison."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

PATTERN = (1, 2, 2, 2, 2, 2)   # pi = 122222: L=6, Delta=11, S=17, G=1, r=0
CHUNK = 1 << 14


def geometry() -> dict:
    length, delta = len(PATTERN), sum(PATTERN)
    s = length + delta
    f1, acc = [], 0
    for d in PATTERN:
        acc += 1 + d
        f1.append(acc - 1)
    g = 1
    m = (3**delta - 2**s) // g
    return {"L": length, "delta": delta, "S": s, "G": g, "M": m, "r": 0,
            "q": m, "F1": f1}


def dlog3_component(v: int, nbits: int) -> tuple[int, int]:
    """Decompose v = epsilon * 3^s in (Z/2^nbits)* = {+-1} x <3>, where
    <3> = {x == 1 or 3 mod 8}.  Exact bit-lift; verified by
    reconstruction before returning."""
    mod = 1 << nbits
    if v % 8 in (1, 3):
        epsilon, t = 1, v % mod
    else:
        epsilon, t = -1, (-v) % mod
    s = 0
    if t % 8 == 3:
        s, t = 1, (t * pow(3, -1, mod)) % mod
    # now t = 9^m with v_2(9^{2^i} - 1) = 3 + i: lift m bit by bit
    m = 0
    for i in range(max(nbits - 3, 0)):
        if t % (1 << min(4 + i, nbits)) != 1:
            m += 1 << i
            t = (t * pow(pow(9, 1 << i, mod), -1, mod)) % mod
    s += 2 * m
    assert (epsilon * pow(3, s, mod)) % mod == v % mod
    return epsilon, s


def a1_words(geo: dict) -> np.ndarray:
    s = geo["S"]
    free = [b for b in range(s) if b not in set(geo["F1"])]
    words = np.zeros(1 << len(free), dtype=np.int64)
    idx = np.arange(words.size)
    for i, b in enumerate(free):
        words |= ((idx >> i) & 1).astype(np.int64) << b
    return words


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", required=True)
    args = ap.parse_args()
    geo = geometry()
    s, delta, q, g, r = geo["S"], geo["delta"], geo["q"], geo["G"], geo["r"]
    n = 1 << (2 * s)
    u = (-q) % n
    u1 = u % (1 << s)

    # exact block
    unit_identity = u == (-pow(g, -1, n) * 3**r * (3**delta - 2**s)) % n
    eps, s_dlog = dlog3_component(u, 2 * s)
    _, dlog_g = dlog3_component(g, s)
    low_mod = 1 << (s - 2)
    dlog_law = s_dlog % low_mod == (delta + r - dlog_g) % low_mod
    block = [(u1 * h) % (1 << s) for h in range(1, (1 << s) + 1)]
    lemma_w_bijection = u1 % 2 == 1 and len(set(block)) == 1 << s

    # measured block
    words = a1_words(geo)
    indicator = np.zeros(1 << s, dtype=np.float64)
    indicator[words] = 1.0
    ahat1 = np.abs(np.fft.fft(indicator))       # |Ahat_1(g)| for g mod 2^S
    lam = float(ahat1.mean())
    big_h = n // q
    two_pi_over_n = 2.0 * np.pi / n

    def factor_sums(unit: int) -> tuple[float, float, float]:
        """(T, sum|Lhat|, sum|Ahat_1|) over h = 1..H for this unit."""
        u1_loc = unit % (1 << s)
        t_sum = l_sum = a_sum = 0.0
        for start in range(1, big_h + 1, CHUNK):
            h = np.arange(start, min(start + CHUNK, big_h + 1), dtype=np.int64)
            g_top = (unit * h) % n
            phases = np.exp(1j * two_pi_over_n
                            * (g_top[:, None] * words[None, :] % n))
            lhat = np.abs(phases.sum(axis=1))
            bottom = ahat1[(u1_loc * h) % (1 << s)]
            t_sum += float((lhat * bottom).sum())
            l_sum += float(lhat.sum())
            a_sum += float(bottom.sum())
        return t_sum, l_sum, a_sum

    t_tw, l_tw, a_tw = factor_sums(u)
    t_un, _, _ = factor_sums(1)
    fair = big_h * lam * lam
    cert = {
        "geometry": {k: v for k, v in geo.items() if k != "F1"},
        "F1": geo["F1"], "u": u, "u1": u1, "H": big_h,
        "unit_identity": unit_identity,
        "epsilon": eps, "s_dlog": s_dlog, "s_dlog_low": s_dlog % low_mod,
        "dlog_law": dlog_law, "dlog_rhs": (delta + r - dlog_g) % low_mod,
        "lemma_w_bijection": lemma_w_bijection,
        "lambda_pi": lam,
        "T_twisted": t_tw, "T_untwisted": t_un, "fair": fair,
        "T_ratio": t_tw / fair, "T0_ratio": t_un / fair,
        "bottom_mean": a_tw / big_h, "top_mean": l_tw / big_h,
        "rho": t_tw * big_h / (l_tw * a_tw),
    }
    Path(args.certificate).write_text(json.dumps(cert, indent=2, sort_keys=True))
    print("driver: certificate written")
    for k in ("unit_identity", "dlog_law", "lemma_w_bijection", "lambda_pi",
              "T_ratio", "T0_ratio", "bottom_mean", "top_mean", "rho",
              "s_dlog_low"):
        print(f"  {k} = {cert[k]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

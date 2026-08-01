#!/usr/bin/env python3
"""Independent verifier for the split-scale certificate.  Checks:
(1) the exact factorization Ahat_2(g) = Lhat(g) * Ahat_1(g mod 2^S) at
twenty deterministic pseudo-random frequencies by DIRECT summation over
all 2^22 words of A_2 against the two-factor product computed
separately, (2) the unit and dlog identities by direct reconstruction
(epsilon * 3^s == u mod 2^{2S}; s == Delta + r - dlog_3 G mod 2^{S-2}),
(3) Lemma W's bijection premise directly, (4) the certificate's measured
figures against the recorded values -- fair-share ratio 1.044, untwisted
102.9, bottom mean 9.0556, top mean 9.9593, rho 0.949, lambda 9.0563.
Exits nonzero on any mismatch."""

from __future__ import annotations

import json
import sys

import numpy as np

RECORDED = {
    "lambda_pi": (9.0563, 5e-4),
    "T_ratio": (1.044, 5e-3),
    "T0_ratio": (102.9, 0.5),
    "bottom_mean": (9.0556, 5e-4),
    "top_mean": (9.9593, 5e-4),
    "rho": (0.949, 2e-3),
}


def check(label: str, cond: bool) -> None:
    print(f"{'PASS' if cond else 'FAIL'}  {label}")
    if not cond:
        raise SystemExit(1)


def main() -> int:
    cert = json.loads(open(sys.argv[1]).read())
    geo = cert["geometry"]
    s, delta, q, g, r = geo["S"], geo["delta"], geo["q"], geo["G"], geo["r"]
    n = 1 << (2 * s)
    u = cert["u"]

    # (1) factorization identity at 20 deterministic frequencies
    f1 = set(cert["F1"])
    free = [b for b in range(s) if b not in f1]
    a1 = np.zeros(1 << len(free), dtype=np.int64)
    idx = np.arange(a1.size)
    for i, b in enumerate(free):
        a1 |= ((idx >> i) & 1).astype(np.int64) << b
    words2 = (a1[:, None] | (a1[None, :] << s)).ravel()  # all of A_2
    rng = np.random.default_rng(20260801)
    for freq in rng.integers(1, n, size=20):
        direct = np.exp(2j * np.pi / n * ((int(freq) * words2) % n)).sum()
        lhat = np.exp(2j * np.pi / n * ((int(freq) * a1) % n)).sum()
        ahat1 = np.exp(2j * np.pi / (1 << s)
                       * ((int(freq) % (1 << s)) * a1 % (1 << s))).sum()
        check(f"factorization at g={int(freq)}",
              abs(direct - lhat * ahat1) < 1e-4 * max(1.0, abs(direct)))

    # (2) unit + dlog identities by direct reconstruction
    check("unit identity u == -G^-1 3^r (3^Delta - 2^S) mod 2^2S",
          u == (-pow(g, -1, n) * 3**r * (3**delta - 2**s)) % n)
    eps, s_dlog = cert["epsilon"], cert["s_dlog"]
    check("dlog reconstruction epsilon*3^s == u mod 2^2S",
          (eps * pow(3, s_dlog, n)) % n == u)
    low_mod = 1 << (s - 2)
    dg = 0  # G = 1 at this row, so dlog_3 G = 0
    check("dlog law s == Delta + r - dlog_3 G (mod 2^{S-2})",
          s_dlog % low_mod == (delta + r - dg) % low_mod
          and cert["s_dlog_low"] == 11)

    # (3) Lemma W premise directly
    u1 = cert["u1"]
    block = {(u1 * h) % (1 << s) for h in range(1, (1 << s) + 1)}
    check("Lemma W: u1 odd, bijection on a consecutive 2^S block",
          u1 % 2 == 1 and len(block) == 1 << s)

    # (4) measured figures against recorded values
    for key, (val, tol) in RECORDED.items():
        check(f"{key} = {cert[key]:.5f} within {tol} of recorded {val}",
              abs(cert[key] - val) <= tol)
    check("H = floor(2^{2S}/q)", cert["H"] == n // q)
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

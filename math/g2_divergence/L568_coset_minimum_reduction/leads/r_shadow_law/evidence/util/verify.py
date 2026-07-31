#!/usr/bin/env python3
"""Independent exact verifier for the FD-3 certificate."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate", type=Path)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text())
    d, dp, p = 7153, 13, 1705
    inv = pow(dp, -1, d)
    vals = []
    x = inv
    for _ in range(p):
        vals.append(x)
        x = 2 * x % d
    hlog = {y: i for i, y in enumerate(vals)}
    labels = [(q, b, q * 3**b, hlog[q * 3**b * inv % d]) for q in (1,13,139) for b in range(12)]
    fresh = []
    for y in (25,47,73,75):
        off = hlog[y]
        candidates = []
        for q,b,w,base in labels:
            t = (off-base) % p
            u = w * 2**t
            s, rem = divmod(dp*y-u, d)
            assert rem == 0
            r = s % dp
            lam = (s-r)//dp
            candidates.append((abs(lam),t,w,q,b,r,lam))
        z=min(candidates,key=lambda a:a[:3])
        fresh.append((y,off,z[3],z[4],z[1],z[0].bit_length(),z[5]))
    saved = [
        (w["value"],w["offset"],w["q"],w["beta"],w["t"],w["abs_lambda_bits"],w["r"])
        for w in data["witnesses"]
    ]
    dnext=5_077_565
    multiplier=(-dp*pow(dnext,-1,d))%d
    coherence = all(
        (-dp*y*pow(dnext,-1,d))%d == multiplier*y%d
        for y in range(d)
    )
    r0=(-3*2**67*pow(d,-1,dp))%dp
    z=pow(2,p,dp)
    orbit={r0*pow(z,j,dp)%dp for j in range(12)}
    checks=[
        ("verdict",data["verdict"]=="FD3_RECORD_REPRODUCED"),
        ("witness recomputation",fresh==saved),
        ("witness offsets",[x[1] for x in fresh]==[261,1690,779,973]),
        ("witness bits",[x[5] for x in fresh]==[21,29,53,22]),
        ("zero-section count",data["zero_section_witness_minima"]==3),
        ("replica multiplier",z==data["replica"]["z"]==2),
        ("generic nonzero orbit",orbit==set(range(1,13))),
        ("coherence multiplier",multiplier==data["coherence"]["fixed_multiplier_mod_D"]),
        ("coherence unit",math.gcd(multiplier,d)==1),
        ("coherence identity all residues",coherence),
        ("pair counts",data["r_shadow_pairs_checked"]==data["coherence"]["label_offset_pairs_checked"]==61380),
    ]
    for label,ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {label}")
    good=all(ok for _,ok in checks)
    print(f"VERIFIER={'PASS' if good else 'FAIL'} checks={len(checks)}")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())

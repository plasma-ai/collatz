"""First test of a mixed-scale canonical exclusion: two low and one high.

Real separation uses outward integer intervals. Prime-adic nonvanishing is a
complete modular scan in C. No floating-point decision enters the certificate.
"""

from shared_exact import need, OUTPUT, UTIL
from bisect import bisect_left, bisect_right
from itertools import combinations
from pathlib import Path
import json
import pickle
import struct
import subprocess
import sys
import time


def run(path):
    start = time.monotonic()
    with path.open("rb") as stream:
        d, low, hs, residues, mantissa, info = pickle.load(stream)
    lows = [i for i in low if hs[i] < 60]
    highs = [i for i, h in enumerate(hs) if h >= 400]
    nbits, mlo, mhi = mantissa
    db = d.bit_length()
    dm = d >> (db - 128)
    intervals = []
    for i in highs:
        m = (mhi[i] << 64) + mlo[i]
        e = nbits[i] - db - hs[i]
        need(e in (0, 1), "mixed_triangles: e in (0, 1)")
        lo = (m << (80 + e)) // (dm + 1)
        hi = (((m + 1) << (80 + e)) + dm - 1) // dm
        need(hi - lo <= 2, "mixed_triangles: hi - lo <= 2")
        intervals.append((lo, hi, i))
    intervals.sort()
    keys = [lo for lo, _, _ in intervals]
    M = 3**39
    M2 = 1 << 128
    patterns = []
    identities = []
    real_failures = []
    for i, j in combinations(lows, 2):
        if hs[i] == hs[j]:
            continue
        if hs[i] > hs[j]:
            i, j = j, i
        a = hs[j] - hs[i]
        R = (1 << a) - 1
        C = (1 << a) * (low[i] - low[j])
        E = low[j] - (low[i] << a)
        rho = (((1 << a) * (low[j] - low[i])) << 80) // (R * (d << hs[j]))
        left = bisect_left(keys, rho - (1 << 16) - 2)
        right = bisect_right(keys, rho + (1 << 16) + 2)
        if left != right:
            real_failures.append((i, j, [intervals[t][2] for t in range(left, right)]))
        A3 = ((C % M) * pow(pow(2, hs[j], M), -1, M)) % M
        E2 = E % M2
        patterns.append((R, A3, E % M, E2 & ((1 << 64) - 1), E2 >> 64))
        identities.append((i, j))
    print(
        json.dumps(
            {
                "real_patterns": len(patterns),
                "high_labels": len(highs),
                "real_failures": real_failures[:10],
                "seconds": time.monotonic() - start,
            }
        ),
        flush=True,
    )
    base = OUTPUT / "mixed_triangles"
    binary = base.with_name(base.name + "_scan")
    inp = base.with_suffix(".bin")
    with inp.open("wb") as fp:
        fp.write(struct.pack("<3Q", len(patterns), len(highs), M))
        for row in patterns:
            fp.write(struct.pack("<5Q", *row))
        powers = [1]
        for _ in range(max(hs)):
            powers.append(2 * powers[-1] % M)
        for i in highs:
            n2, n3 = residues[i]
            fp.write(
                struct.pack(
                    "<4Q",
                    powers[hs[i]],
                    n3 % M,
                    n2 & ((1 << 64) - 1),
                    (n2 >> 64) & ((1 << 64) - 1),
                )
            )
    subprocess.run(
        ["cc", "-O3", "-std=c11", str(UTIL / (base.name + ".c")), "-o", str(binary)],
        check=True,
    )
    result = subprocess.run(
        [str(binary), str(inp)], check=True, capture_output=True, text=True
    )
    scan = json.loads(result.stdout)
    # The certificate is conditional on all three exact tests passing.
    certified = not real_failures and scan["zero_mod2_128"] == scan["zero_mod3_39"] == 0
    out = dict(
        source=info,
        low_threshold=60,
        high_threshold=400,
        real_interval_precision=80,
        real_separation_exponent=-64,
        real_failures=real_failures,
        modular_scan=scan,
        certified=certified,
        seconds=time.monotonic() - start,
    )
    base.with_suffix(".json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out), flush=True)

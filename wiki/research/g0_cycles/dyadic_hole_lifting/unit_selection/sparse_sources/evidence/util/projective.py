"""All one-low/two-high triangles via exact 3-adic projective slopes.

For low i and high j,k, B=(2^(h_j-h_i)-1)(n_k-n_i)
 -(2^(h_k-h_i)-1)(n_j-n_i).  Primitive projective slopes bound v3(B)
simultaneously for every high pair; only equal-height pairs are omitted.
"""

from shared_exact import need, OUTPUT, UTIL
from pathlib import Path
from itertools import combinations
import json
import pickle
import struct
import subprocess
import sys
import time

from pair_bounds import forward_bounds

HERE = OUTPUT
M = 3**39
P = 3**29


def run(path):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    lows = [i for i in low if hs[i] < 60]
    highs = [i for i, h in enumerate(hs) if h >= 400]
    w = json.loads(
        path.with_name(path.stem.removesuffix("_source") + ".json").read_text()
    )
    v2s = forward_bounds(w)
    forward_ok = all(v2s[i] < hs[i] - 59 for i in highs)
    margin2 = min(hs[i] - v2s[i] for i in highs)
    nbits, mlo, mhi = mantissa
    db = d.bit_length()
    dm = d >> (db - 128)
    intervals = []
    for i in highs:
        m = (mhi[i] << 64) + mlo[i]
        e = nbits[i] - db - hs[i]
        need(e in (0, 1), "projective: e in (0, 1)")
        lo = (m << (80 + e)) // (dm + 1)
        hi = (((m + 1) << (80 + e)) + dm - 1) // dm
        intervals.append((lo, hi, i))
    intervals.sort()
    min_gap = min(b[0] - a[1] for a, b in zip(intervals, intervals[1:]))
    real_ok = min_gap > 1 << 16
    print(
        json.dumps(
            {
                "stage": "bounds",
                "forward_ok": forward_ok,
                "minimum_height_minus_v2": margin2,
                "real_min_gap_units_2_80": min_gap,
                "real_ok": real_ok,
                "seconds": time.monotonic() - start,
            }
        ),
        flush=True,
    )
    base = HERE / "projective"
    inp = base.with_suffix(".bin")
    with inp.open("wb") as fp:
        fp.write(struct.pack("<5Q", len(lows), len(highs), max(hs), M, P))
        for i in lows:
            fp.write(struct.pack("<3Q", i, hs[i], residues[i][1] % M))
        for i in highs:
            fp.write(struct.pack("<3Q", i, hs[i], residues[i][1] % M))
    binary = base.with_name(base.name + "_scan")
    subprocess.run(
        ["cc", "-O3", "-std=c11", str(UTIL / (base.name + ".c")), "-o", str(binary)],
        check=True,
    )
    collisions = base.with_name(base.name + "_collisions.bin")
    scan = json.loads(
        subprocess.check_output([str(binary), str(inp), str(collisions)], text=True)
    )
    bound3 = 2 * scan["max_content"] + 28
    refined_max = refined_pairs = max_group = 0
    failures = []
    modulus = 3**96
    with collisions.open("rb") as fp:
        while header := fp.read(16):
            i, count = struct.unpack("<2Q", header)
            ids = struct.unpack("<" + str(count) + "Q", fp.read(8 * count))
            max_group = max(max_group, count)
            den = {j: (pow(2, hs[j] - hs[i], modulus) - 1) % modulus for j in ids}
            num = {j: (residues[j][1] - residues[i][1]) % modulus for j in ids}
            for j, k in combinations(ids, 2):
                if hs[j] == hs[k]:
                    continue
                refined_pairs += 1
                determinant = (den[j] * num[k] - den[k] * num[j]) % modulus
                if not determinant:
                    failures.append((i, j, k))
                    continue
                v = 0
                while determinant % 3 == 0:
                    determinant //= 3
                    v += 1
                refined_max = max(refined_max, v)
    bound3 = max(bound3, refined_max)
    exponent2 = margin2 - 66
    lower_exceeds_one = exponent2 >= 0 and (1 << exponent2) > 3**bound3
    out = dict(
        source=info,
        low_labels=len(lows),
        high_labels=len(highs),
        low_height_bound=60,
        high_height_bound=400,
        forward_valuation_bound_passed=forward_ok,
        minimum_height_minus_v2=margin2,
        real_min_gap_units_2_80=min_gap,
        real_separation_passed=real_ok,
        projective_scan=scan,
        valuation3_bound=bound3,
        refinement=dict(
            pairs=refined_pairs,
            max_group=max_group,
            max_valuation=refined_max,
            unresolved=failures,
        ),
        norm_lower_bound=dict(power2=exponent2, power3=bound3),
        certified=forward_ok and real_ok and lower_exceeds_one and not failures,
        seconds=time.monotonic() - start,
    )
    base.with_suffix(".json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out), flush=True)

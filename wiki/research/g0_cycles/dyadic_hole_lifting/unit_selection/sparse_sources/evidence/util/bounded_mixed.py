"""Exact target-set sieve for a low pair plus a two-low/one-high triangle.

All finite sets retain the actual triangle gcd. A zero modular value is
reported as unresolved, never silently counted as a nonstrict certificate.
"""

from shared_exact import need, OUTPUT, UTIL
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import pickle
import struct
import subprocess
import sys
import time

HERE = OUTPUT
MASK = (1 << 64) - 1
M2 = 1 << 128
M3 = 3**39
DIRECTIONS = [(p, q) for p in range(1, 4) for q in range(-3, 4) if q and gcd(p, q) == 1]
INV2 = {q: pow(q, -1, M2) for q in (-3, -1, 1, 3)}
INV3 = {q: pow(q, -1, M3) for q in (-2, -1, 1, 2)}


def mix(x):
    x ^= x >> 30
    x = x * 0xBF58476D1CE4E5B9 & MASK
    x ^= x >> 27
    x = x * 0x94D049BB133111EB & MASK
    return x ^ (x >> 31)


def tables(keys, wide, fp):
    size = 1
    while size < 2 * len(keys):
        size *= 2
    values = [None] * size
    for key in sorted(keys):
        code = mix((key & MASK) ^ mix(key >> 64)) if wide else mix(key)
        slot = code & (size - 1)
        while values[slot] is not None:
            slot = (slot + 1) & (size - 1)
        values[slot] = key
    fp.write(struct.pack("<Q", size))
    for key in values:
        if wide:
            fp.write(
                struct.pack(
                    "<3Q",
                    0 if key is None else key & MASK,
                    0 if key is None else key >> 64,
                    key is not None,
                )
            )
        else:
            fp.write(struct.pack("<2Q", 0 if key is None else key, key is not None))


def targets(i, j, g, low, hs, partners):
    out = [set() for _ in range(4)]
    # One modular reduction for each large literal difference is enough.
    for t in (i, j):
        for s in partners[t]:
            delta = g * ((low[t] - low[s]) << (hs[j] - hs[t]))
            delta2, delta3 = delta & (M2 - 1), delta % M3
            for p, q in DIRECTIONS:
                z2, z3 = p * delta2 % M2, p * delta3 % M3
                if q & 1:
                    out[0].add((-z2 * INV2[q]) % M2)
                elif z2 % 2 == 0:
                    out[1].add((-(z2 // 2) * (q // 2)) % (M2 // 2))
                if q % 3:
                    out[2].add((-z3 * INV3[q]) % M3)
                elif z3 % 3 == 0:
                    out[3].add((-(z3 // 3) * (q // 3)) % (M3 // 3))
    return out


def run(path):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    lows = [i for i in low if hs[i] < 60]
    highs = [i for i, h in enumerate(hs) if h >= 400]
    partners = {i: [j for j in lows if i != j and hs[i] == hs[j]] for i in lows}
    patterns = []
    presentations = 0
    for i, j in combinations(lows, 2):
        if hs[i] == hs[j]:
            continue
        if hs[i] > hs[j]:
            i, j = j, i
        if not partners[i] and not partners[j]:
            continue
        a = hs[j] - hs[i]
        R = (1 << a) - 1
        C = (1 << a) * (low[i] - low[j])
        E = low[j] - (low[i] << a)
        A3 = ((C % M3) * pow(pow(2, hs[j], M3), -1, M3)) % M3
        row = (a, hs[j], R, A3, E % M3, E % M2 & MASK, (E % M2) >> 64)
        patterns.append((i, j, row))
        presentations += (
            len(highs) * len(DIRECTIONS) * (len(partners[i]) + len(partners[j]))
        )
    base = HERE / "bounded_mixed"
    input_path = base.with_suffix(".bin")
    profile_count = 0
    target_count = [0] * 4
    with input_path.open("wb") as fp:
        fp.write(struct.pack("<3Q", len(patterns), len(highs), M3))
        for patno, (i, j, row) in enumerate(patterns):
            fp.write(struct.pack("<7Q", *row))
            a = row[0]
            ds = sorted({gcd(a, b) for b in range(a)})
            fp.write(struct.pack("<Q", len(ds)))
            fp.write(
                struct.pack(
                    "<" + str(a) + "Q", *(ds.index(gcd(a, b)) for b in range(a))
                )
            )
            for k in ds:
                profile_count += 1
                ts = targets(i, j, (1 << k) - 1, low, hs, partners)
                for typ, vals in enumerate(ts):
                    target_count[typ] += len(vals)
                    tables(vals, typ < 2, fp)
            if (patno + 1) % 1000 == 0:
                print(
                    json.dumps(
                        {
                            "stage": "profiles",
                            "patterns_done": patno + 1,
                            "seconds": time.monotonic() - start,
                        }
                    ),
                    flush=True,
                )
        powers = [1]
        for _ in range(max(hs)):
            powers.append(2 * powers[-1] % M3)
        for i in highs:
            n2, n3 = residues[i]
            fp.write(
                struct.pack(
                    "<6Q",
                    i,
                    hs[i],
                    powers[hs[i]],
                    n3 % M3,
                    n2 & MASK,
                    (n2 >> 64) & MASK,
                )
            )
    print(
        json.dumps(
            {
                "stage": "prepared",
                "patterns": len(patterns),
                "profiles": profile_count,
                "targets": target_count,
                "presentations": presentations,
                "bytes": input_path.stat().st_size,
                "seconds": time.monotonic() - start,
            }
        ),
        flush=True,
    )
    binary = base.with_name(base.name + "_scan")
    subprocess.run(
        ["cc", "-O3", "-std=c11", str(UTIL / (base.name + ".c")), "-o", str(binary)],
        check=True,
    )
    scan = subprocess.run(
        [str(binary), str(input_path)], capture_output=True, text=True, check=True
    )
    result = json.loads(scan.stdout)
    result["witnesses"] = [
        dict(
            low_labels=list(patterns[p][:2]),
            high_label=k,
            prime=prime,
            height_gcd=(1 << gcd(patterns[p][2][0], hs[k] - patterns[p][2][1])) - 1,
        )
        for p, k, prime in result["witnesses"]
    ]
    out = dict(
        source=info,
        low_height_bound=60,
        high_height_bound=400,
        patterns=len(patterns),
        high_labels=len(highs),
        profiles=profile_count,
        targets=target_count,
        presentations=presentations,
        modular_scan=result,
        prime_bounds_passed=(result["hits2"] == result["hits3"] == 0),
        seconds=time.monotonic() - start,
    )
    base.with_suffix(".json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out), flush=True)

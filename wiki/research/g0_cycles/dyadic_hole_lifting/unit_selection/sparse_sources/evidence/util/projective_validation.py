"""Direct projective slope identities and deliberate collision replay."""

from shared_exact import need, OUTPUT, UTIL
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json
import random
import struct
import subprocess
import sys

from projective import M, P, HERE

from shared_exact import load, cycle, flog


def val(n):
    need(n, "projective_validation: n")
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def run():
    _, _, d, ns, _ = cycle(load("W1"))
    hs = [flog(n, d) for n in ns]
    rng = random.Random(39129)
    identities = 0
    for _ in range(3000):
        i, j, k = sorted(rng.sample(range(len(ns)), 3), key=lambda t: hs[t])
        if not hs[i] < hs[j] < hs[k]:
            continue
        a, b = hs[j] - hs[i], hs[k] - hs[j]
        B = (
            (1 << (a + b)) * (ns[i] - ns[j])
            + ns[j]
            - (ns[i] << a)
            + ((1 << a) - 1) * ns[k]
        )
        Dj, Dk = (1 << a) - 1, (1 << (a + b)) - 1
        Nj, Nk = ns[j] - ns[i], ns[k] - ns[i]
        need(B == Dj * Nk - Dk * Nj, "projective_validation: B == Dj * Nk - Dk * Nj")
        cjs = [min(val(Dj), val(Nj)), min(val(Dk), val(Nk))]
        coords = []
        for D, N, c in zip((Dj, Dk), (Nj, Nk), cjs):
            D //= 3**c
            N //= 3**c
            chart = D % 3 == 0
            unit, other = (N, D) if chart else (D, N)
            coords.append((chart, other * pow(unit, -1, M) % M))
        if B:
            if coords[0][0] != coords[1][0]:
                need(val(B) == sum(cjs), "projective_validation: val(B) == sum(cjs)")
            elif coords[0][1] != coords[1][1]:
                need(
                    val(B) == sum(cjs) + val(coords[0][1] - coords[1][1]),
                    "projective_validation: val(B) == sum(cjs) + val(coords[0][1] - coords[1][1])",
                )
        identities += 1
    lows = [(0, 10, 17), (1, 11, 23)]
    high = [(j + 2, 400 + j, rng.randrange(M)) for j in range(400)]
    # This entire subgroup has the same exact projective slope at low 0.
    for j in range(12):
        h = 1000 + j
        high.append((500 + j, h, (17 + 37 * (pow(2, h - 10, M) - 1)) % M))
    # Equal-height collisions alone must not be counted as unsafe triangles.
    high.extend([(700, 1200, 111), (701, 1200, 111)])
    expected_bad = expected_same = maxc = 0
    for _, h0, n0 in lows:
        groups = defaultdict(list)
        for idx, h, n in high:
            D = (pow(2, h - h0, M) - 1) % M
            N = (n - n0) % M
            c = 0
            while D % 3 == 0 and N % 3 == 0:
                D //= 3
                N //= 3
                c += 1
            maxc = max(maxc, c)
            chart = D % 3 == 0
            unit, other = (N, D) if chart else (D, N)
            groups[chart, other * pow(unit, -1, P) % P].append(h)
        expected_bad += sum(len(set(g)) > 1 for g in groups.values())
        expected_same += sum(len(g) > 1 and len(set(g)) == 1 for g in groups.values())
    inp = HERE / "projective_validation.bin"
    with inp.open("wb") as fp:
        fp.write(
            struct.pack("<5Q", len(lows), len(high), max(h for _, h, _ in high), M, P)
        )
        for row in lows + high:
            fp.write(struct.pack("<3Q", *row))
    binary = HERE / "projective_scan"
    subprocess.run(
        ["cc", "-O3", "-std=c11", str(UTIL / "projective.c"), "-o", str(binary)],
        check=True,
    )
    scan = json.loads(subprocess.check_output([str(binary), str(inp)], text=True))
    need(
        scan["bad_groups"] == expected_bad > 0,
        "projective_validation: scan['bad_groups'] == expected_bad > 0",
    )
    need(
        scan["same_height_collision_groups"] == expected_same > 0,
        "projective_validation: scan['same_height_collision_groups'] == expected_same > 0",
    )
    need(
        scan["max_content"] == maxc,
        "projective_validation: scan['max_content'] == maxc",
    )
    out = dict(
        exact_source_identities=identities,
        synthetic_high_points=len(high),
        deliberate_different_height_collisions=expected_bad,
        same_height_collisions=expected_same,
        passed=True,
    )
    (HERE / "projective_validation.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))

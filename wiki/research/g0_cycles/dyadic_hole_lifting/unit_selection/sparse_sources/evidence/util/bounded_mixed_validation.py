"""Replay determinant/primitive division and modular targets against direct integer arithmetic."""

from shared_exact import need, OUTPUT, UTIL
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import random
import struct
import subprocess
import sys

from bounded_mixed import DIRECTIONS, M2, M3, MASK, targets, tables, HERE

from shared_exact import load, cycle, flog, strip


def run():
    _, _, d, ns0, xs = cycle(load("W1"))
    ns = dict(enumerate(ns0))
    hs = [flog(n, d) for n in ns0]
    partners = {i: [j for j in ns if i != j and hs[i] == hs[j]] for i in ns}
    rng = random.Random(29703)
    identities = 0
    for _ in range(2000):
        i, j, k = sorted(rng.sample(range(len(xs)), 3), key=lambda t: hs[t])
        if not hs[i] < hs[j] < hs[k]:
            continue
        choices = [(t, s) for t in (i, j) for s in partners[t]]
        if not choices:
            continue
        t, s = rng.choice(choices)
        p, q = rng.choice(DIRECTIONS)
        a, b = hs[j] - hs[i], hs[k] - hs[j]
        g = (1 << gcd(a, b)) - 1
        ls = {v: 1 << (hs[k] - hs[v]) for v in (i, j, k, s)}
        cs = [ls[j] - ls[k], ls[k] - ls[i], ls[i] - ls[j]]
        need(gcd(*cs) == g, "bounded_mixed_validation: gcd(*cs) == g")
        vec = {v: q * c // g for v, c in zip((i, j, k), cs)}
        vec[t] += p
        vec[s] = -p
        actual_gcd = gcd(*vec.values())
        need(strip(actual_gcd) == 1, "bounded_mixed_validation: strip(actual_gcd) == 1")
        actual = sum(c * ls[v] * ns[v] for v, c in vec.items())
        C = (1 << a) * (ns[i] - ns[j])
        E = ns[j] - (ns[i] << a)
        B = (C << b) + E + ((1 << a) - 1) * ns[k]
        delta = g * ((ns[t] - ns[s]) << (hs[j] - hs[t]))
        need(
            actual * g == (q * B + p * delta) << b,
            "bounded_mixed_validation: actual * g == q * B + p * delta << b",
        )
        # On a small test modulus, compare all targets, including zero cases.
        ts = targets(i, j, g, ns, hs, partners)
        for B0 in (B, 0, 1, 2, 3, -(p * delta) // q):
            predicted2 = B0 % M2 in ts[0] or B0 % (M2 // 2) in ts[1]
            predicted3 = B0 % M3 in ts[2] or B0 % (M3 // 3) in ts[3]
            direct2 = direct3 = False
            for anchor in (i, j):
                for partner in partners[anchor]:
                    delta0 = g * ((ns[anchor] - ns[partner]) << (hs[j] - hs[anchor]))
                    for pp, qq in DIRECTIONS:
                        Z = qq * B0 + pp * delta0
                        direct2 |= Z % M2 == 0
                        direct3 |= Z % M3 == 0
            need(
                predicted2 == direct2 and predicted3 == direct3,
                "bounded_mixed_validation: predicted2 == direct2 and predicted3 == direct3",
            )
        identities += 1
        if identities == 120:
            break
    # Drive exactly the C representation, with deliberate targets at every
    # gcd class; one ordinary random row and one inserted hit per class.
    a, h2 = 6, 20
    R = (1 << a) - 1
    A3, E3, E2 = 17, 11, 5
    ds = sorted({gcd(a, b) for b in range(a)})
    profiles = [[set() for _ in range(4)] for _ in ds]
    highs = []
    expected2 = expected3 = 0
    for t in range(900):
        h = 400 + t
        n2 = rng.randrange(M2)
        n3 = rng.randrange(M3)
        row = (t, h, pow(2, h, M3), n3, n2 & MASK, n2 >> 64)
        highs.append(row)
        if t % 17 == 0:
            profile = profiles[ds.index(gcd(a, h - h2))]
            b2 = (E2 + R * n2) % M2
            b3 = (A3 * row[2] + R * n3 + E3) % M3
            typ2, typ3 = (t // 17) % 2, 2 + (t // 17) % 2
            profile[typ2].add(b2 % (M2 // (1 << typ2)))
            profile[typ3].add(b3 % (M3 // (3 ** (typ3 - 2))))
    for row in highs:
        _, h, w3, n3, nlo, nhi = row
        prof = profiles[ds.index(gcd(a, h - h2))]
        b2 = (E2 + R * ((nhi << 64) + nlo)) % M2
        b3 = (A3 * w3 + R * n3 + E3) % M3
        expected2 += b2 in prof[0] or b2 % (M2 // 2) in prof[1]
        expected3 += b3 in prof[2] or b3 % (M3 // 3) in prof[3]
    inp = HERE / "bounded_mixed_validation.bin"
    with inp.open("wb") as fp:
        fp.write(struct.pack("<3Q", 1, len(highs), M3))
        fp.write(struct.pack("<7Q", a, h2, R, A3, E3, E2, 0))
        fp.write(struct.pack("<Q", len(ds)))
        fp.write(struct.pack("<6Q", *(ds.index(gcd(a, b)) for b in range(a))))
        for profile in profiles:
            for typ, values in enumerate(profile):
                tables(values, typ < 2, fp)
        for row in highs:
            fp.write(struct.pack("<6Q", *row))
    binary = HERE / "bounded_mixed_scan"
    subprocess.run(
        ["cc", "-O3", "-std=c11", str(UTIL / "bounded_mixed.c"), "-o", str(binary)],
        check=True,
    )
    scan = json.loads(subprocess.check_output([str(binary), str(inp)], text=True))
    need(
        scan["hits2"] == expected2 > 0 and scan["hits3"] == expected3 > 0,
        "bounded_mixed_validation: scan['hits2'] == expected2 > 0 and scan['hits3'] == expected3 > 0",
    )
    out = dict(
        determinant_and_target_cases=identities,
        c_rows=len(highs),
        deliberate_hits2=expected2,
        deliberate_hits3=expected3,
        passed=True,
    )
    (HERE / "bounded_mixed_validation.json").write_text(
        json.dumps(out, indent=2) + "\n"
    )
    print(json.dumps(out))

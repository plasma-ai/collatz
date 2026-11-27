"""Regenerate the complete bounded coefficient census, then check it in Python."""

import csv
from pathlib import Path
import shutil
import subprocess

from exact import F, H, O, P, U, Z, at, carry, comp, compositions, decode, inv, lm, prefixes, ray, require, sub


def census(record, output):
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    lp = lm(P)
    for q0 in compositions(16, 10):
        c0, prefix_maps = carry(q0), prefixes(q0)
        z0 = F(c0, 6487)
        slope_bound = min(O[0] / (lp[0] * s) for s, _ in prefix_maps)
        for j in range(1, 8):
            floor = at(lm(U * j), Z)
            bound = min([slope_bound] + [(at(O, floor) - s * z0 - t) / (s * lp[0] * (floor - Z)) for s, t in prefix_maps])
            if bound <= 0:
                continue
            require(bound < F(11, 5), "finite complete slope bound")
            require(max(abs(bound.numerator), bound.denominator, c0) < 2**63, "census input integer width")
            rows.append((j, c0, bound.numerator, bound.denominator))
    inputs, candidates, binary = output / "bounds.txt", output / "candidates.csv", output / "chart_census"
    inputs.write_text("".join(" ".join(map(str, row)) + "\n" for row in rows))
    compiler = shutil.which("c++")
    require(compiler is not None, "a C++17 compiler is required for the complete census")
    source = Path(__file__).with_name("chart_census.cpp")
    subprocess.run([compiler, "-std=c++17", "-O2", str(source), "-o", str(binary)], check=True, capture_output=True, text=True)
    result = subprocess.run([str(binary.resolve()), str(inputs.resolve()), str(candidates.resolve())], check=True, capture_output=True, text=True)
    observed = [tuple(map(int, row.split())) for row in result.stdout.splitlines()]
    expected_tested = [2649099, 7394878, 15356786, 25700566, 37390172, 49353033, 60981203]
    expected_literal = [8614, 4138, 2558, 1797, 1277, 1046, 977]
    require(observed == [(j, expected_tested[j - 1], expected_literal[j - 1]) for j in range(1, 8)], "complete coefficient and literal counts")
    counts = {j: dict(literal=0, P_safe=0, both_safe=0, weak_both=0, weak_rotations=0) for j in range(1, 8)}
    rotations = {lm(P[:i]): i for i in range(7)}
    rotations.update({inv(lm(((2,) + P)[-i:])): -i for i in range(1, 12)})
    require(len(rotations) == 18, "eighteen distinct phase charts")
    j1_candidates, weak = set(), []
    with candidates.open() as stream:
        for row in csv.DictReader(stream):
            j, c0, a, c = (int(row[key]) for key in ("j", "c0", "qnum", "qexp"))
            q = F(a, 3**c)
            k = (c0 - 6487 * q) / H
            chart = (k, q + 5 * k)
            source = U * j + P
            value = chart[0] * carry(source) + chart[1] * (2**sum(source) - 3**len(source))
            q0, qj = decode(c0, 10, 16), decode(value, len(source), sum(source))
            require(q0 is not None and qj is not None and carry(qj) == value, "Python redecodes every literal candidate")
            if j == 1:
                j1_candidates.add((c0, a, c))
            counts[j]["literal"] += 1
            floor = at(lm(U * j), Z)
            pg = [sub(O, comp(f, comp(chart, lp))) for f in prefixes(q0)]
            if not all(ray(g, floor, strict=False) for g in pg):
                continue
            p_strict = all(ray(g, floor) for g in pg)
            counts[j]["P_safe"] += p_strict
            jg = [sub(comp(O, lm(U * j)), comp(f, chart)) for f in prefixes(qj)]
            if not all(ray(g, strict=False) for g in jg):
                continue
            counts[j]["weak_both"] += 1
            counts[j]["weak_rotations"] += chart in rotations
            counts[j]["both_safe"] += p_strict and all(ray(g) for g in jg)
            weak.append({"j": j, "T": list(map(str, chart)), "rotation_steps": rotations.get(chart)})
            if chart in rotations:
                original = source + P * (10 * j)
                target = qj + q0 * (10 * j)
                require(any(target == original[i:] + original[:i] for i in range(len(original))), "complete target is a source rotation")
    require({str(j): values for j, values in counts.items()} == record["counts"], "complete strict and weak ray classification")
    require(weak == record["weak_certificates"], "all weak chart certificates")
    # A different enumeration at j=1 pairs actual literal words, without a
    # smooth-coefficient search. It cross-checks the entire candidate set.
    target_carries = [carry(w) for w in compositions(19, 12)]
    require(len(set(target_carries)) == 31824, "all j=1 literal target carries")
    independent = set()
    pairs = 0
    for j, c0, bn, bd in rows:
        if j != 1:
            continue
        for c1 in target_carries:
            pairs += 1
            kn = 7153 * c0 + 6487 * c1
            if kn % 59 or kn * bd > 59049 * H * bn:
                continue
            a, c = 8 * c0 - c1, 10
            while c and a % 3 == 0:
                a //= 3
                c -= 1
            independent.add((c0, a, c))
    require(pairs == 3978000 and independent == j1_candidates, "independent complete j=1 literal-pair check")

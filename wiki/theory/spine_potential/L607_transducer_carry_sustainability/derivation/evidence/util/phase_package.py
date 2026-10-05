#!/usr/bin/env python3
"""Mutation-controlled evidence for the 123.1 realized-factor package.

All arithmetic bearing on the certificates and finite residual searches is
exact.  The only transcendental quantity used (the rotation slope) is enclosed
by rational atanh-series bounds.  The driver writes to --out-dir (default:
``output`` beside this file), and the normal run launches isolated mutations.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

STAMP = "123.1"
R = Fraction(3, 2)
TARGETS = ("121", "2222", "2221222", "1221221221")
EXPECTED_121 = [6, 10, 16, 24, 26, 40]
EXPECTED_LONG = [
    306, 312, 314, 456, 458, 460, 472, 688, 692, 696,
    698, 708, 1040, 1044, 1048, 1050, 1056, 1058, 1064,
    1568, 1576, 1578, 1584, 1588, 2304, 2368, 2384,
    2388, 3584, 5376,
]
EXPECTED_MF12 = ["11", "121", "2222", "2221222", "1221221221"]

MUTATION_EXPECTED = {
    "drop_plus_one": "P1_PHASE_ENGINE",
    "inflate_121_drift": "P3_121_CERTIFICATE",
    "lower_2222_fence": "P4_2222_GLOBAL",
    "lower_2221222_fence": "P5_2221222_GLOBAL",
    "lower_long_height": "P6_LONG_FACTOR",
    "delete_121_exception": "P3_121_EXACT",
    "fake_sturmian_word": "P7_THROUGH12_COROLLARY",
    "shift_relation_threshold": "P8_EXACT_RELATION_PROBE",
}


def build_boundaries(count: int) -> list[int | None]:
    ns: list[int | None] = [None, 1]
    while len(ns) <= count:
        ns.append((3 * ns[-1] + 1) // 2)  # type: ignore[operator]
    return ns


NS = build_boundaries(360)


def ell(x: int) -> int:
    assert x > 0
    lo, hi = 1, len(NS) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if NS[mid] <= x:  # type: ignore[operator]
            lo = mid
        else:
            hi = mid - 1
    return lo


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def even_return(x: int) -> tuple[int, int]:
    assert x > 0 and x % 2 == 0
    y = x // 2
    h = v2(y + 1)
    z = pow(3, h) * (y + 1) // pow(2, h) - 1
    assert z > 0 and z % 2 == 0
    return z, h


def trace(x: int, m: int):
    rows = []
    for _ in range(m):
        k = ell(x)
        e = ell(x // 2)
        d = k - e
        nxt, h = even_return(x)
        rows.append((x, k, e, d, h, nxt))
        x = nxt
    return rows


def occurrence_sources(word: str, bound: int) -> tuple[list[int], dict[int, list[tuple]]]:
    found, traces = [], {}
    for x in range(2, bound, 2):
        tr = trace(x, len(word))
        if "".join(str(row[3]) for row in tr) == word:
            found.append(x)
            traces[x] = tr
    return found, traces


def fstr(q: Fraction) -> str:
    return f"{q.numerator}/{q.denominator}"


class Ledger:
    def __init__(self):
        self.rows: dict[str, dict] = {}

    def check(self, name: str, passed: bool, **details):
        self.rows[name] = {"passed": bool(passed), **details}
        print(f"{name}={'PASS' if passed else 'FAIL'} {json.dumps(details, sort_keys=True)}")

    def ok(self) -> bool:
        return all(row["passed"] for row in self.rows.values())


def check_p1(led: Ledger, mutation: str | None = None):
    failures = []
    odd_failures = []
    checked = 0
    for x in range(2, 50001, 2):
        z, h = even_return(x)
        k, e = ell(x), ell(x // 2)
        d = k - e
        height_ok = ell(z) == k - d + h
        if mutation == "drop_plus_one":
            corr = Fraction(1)
        else:
            corr = 1 + Fraction(2, x) * (1 - R ** (-h))
        value_ok = Fraction(z) == (R ** h) * Fraction(x, 2) * corr
        if not (height_ok and value_ok and d in (1, 2)):
            failures.append((x, z, h, k, e, d, height_ok, value_ok))
            if len(failures) >= 5:
                break
        checked += 1
    for x in range(1, 50000, 2):
        y = (3 * x + 1) // 2
        if ell(y) != ell(x) + 1:
            odd_failures.append((x, y, ell(x), ell(y)))
            if len(odd_failures) >= 5:
                break
    led.check(
        "P1_PHASE_ENGINE",
        not failures and not odd_failures,
        even_sources_checked=checked,
        phase_failures=failures,
        odd_append_one_failures=odd_failures,
    )


def check_p3_certificate(led: Ledger, mutation: str | None = None):
    required = Fraction(256, 243)
    last = Fraction(64, 61) if mutation == "inflate_121_drift" else Fraction(62, 61)
    upper = Fraction(95, 93) * Fraction(71, 70) * last
    led.check(
        "P3_121_CERTIFICATE",
        upper < required,
        upper=fstr(upper),
        required=fstr(required),
        n10=NS[10], n11=NS[11], n12=NS[12],
    )


def check_p3_exact(led: Ledger, mutation: str | None = None):
    bound = NS[14]
    got, traces = occurrence_sources("121", bound)
    if mutation == "delete_121_exception" and got:
        got = got[:-1]
    max_min_output = max((min(r[2] for r in tr) for tr in traces.values()), default=-1)
    led.check(
        "P3_121_EXACT",
        got == EXPECTED_121 and max_min_output < 10,
        search_even_sources=f"2 <= x < n14={bound}",
        sources=got,
        actual_trace_source_count=len(traces),
        max_min_output_height=max_min_output,
        residual_start_height_upper=13,
    )


def check_p4(led: Ledger, mutation: str | None = None):
    required = Fraction(2187, 2048)
    upper = Fraction(15, 14) if mutation == "lower_2222_fence" else Fraction(18, 17)
    got, _ = occurrence_sources("2222", NS[7])
    led.check(
        "P4_2222_GLOBAL",
        upper < required and got == [],
        upper=fstr(upper), required=fstr(required),
        residual_even_sources=(NS[7] - 1) // 2,
        residual_occurrences=got,
        first_output_height_fence=5,
    )


def check_p5(led: Ledger, mutation: str | None = None):
    required = Fraction(531441, 524288)
    upper = Fraction(71, 70) if mutation == "lower_2221222_fence" else Fraction(93, 92)
    got, _ = occurrence_sources("2221222", NS[11])
    led.check(
        "P5_2221222_GLOBAL",
        upper < required and got == [],
        upper=fstr(upper), required=fstr(required),
        residual_even_sources=(NS[11] - 1) // 2,
        residual_occurrences=got,
        first_output_height_fence=9,
    )


def check_p6(led: Ledger, mutation: str | None = None):
    h = 13 if mutation == "lower_long_height" else 14
    required = Fraction(2**27, 3**17)
    upper = Fraction(NS[h] + 1, NS[h]) ** 10
    got, traces = occurrence_sources("1221221221", NS[30])
    max_min_output = max(min(row[2] for row in tr) for tr in traces.values())
    led.check(
        "P6_LONG_FACTOR",
        upper < required and got == EXPECTED_LONG and max_min_output < 14,
        upper=fstr(upper), required=fstr(required),
        output_height_used=h,
        search_even_sources=f"2 <= x < n30={NS[30]}",
        occurrence_count=len(got), sources=got,
        max_min_output_height=max_min_output,
        residual_start_height_upper=29,
    )


def ln_bounds(num: int, den: int, terms: int = 55) -> tuple[Fraction, Fraction]:
    """Rational bounds from ln(z)=2 atanh((z-1)/(z+1)), z>1."""
    u = Fraction(num - den, num + den)
    p = u
    s = Fraction(0)
    for j in range(terms):
        s += p / (2 * j + 1)
        p *= u * u
    lower = 2 * s
    tail = 2 * p / (2 * terms + 1) / (1 - u * u)
    return lower, lower + tail


def floorq(x: Fraction) -> int:
    return x.numerator // x.denominator


def certified_rotation_languages(maxlen: int = 12) -> tuple[dict[int, set[str]], tuple[Fraction, Fraction]]:
    l2lo, l2hi = ln_bounds(2, 1)
    lrlo, lrhi = ln_bounds(3, 2)
    alo = 2 - l2hi / lrlo
    ahi = 2 - l2lo / lrhi
    assert 0 < alo < ahi < 1
    amid = (alo + ahi) / 2
    languages: dict[int, set[str]] = {}
    for m in range(1, maxlen + 1):
        boxes = [(Fraction(0), Fraction(0))]
        for j in range(1, m + 1):
            ja, jb = j * alo, j * ahi
            assert floorq(ja) == floorq(jb)
            c = floorq(ja) + 1
            boxes.append((c - jb, c - ja))
        boxes.sort(key=lambda ab: (ab[0] + ab[1]) / 2)
        assert boxes[0] == (0, 0)
        for a, b in boxes:
            assert 0 <= a <= b < 1
        for left, right in zip(boxes, boxes[1:]):
            assert left[1] < right[0]
        samples = []
        for left, right in zip(boxes, boxes[1:]):
            samples.append((left[1] + right[0]) / 2)
        samples.append((boxes[-1][1] + 1) / 2)
        words = set()
        for q in samples:
            floors = []
            for i in range(m + 1):
                lo, hi = q + i * alo, q + i * ahi
                assert floorq(lo) == floorq(hi)
                floors.append(floorq(lo))
            bits = [floors[i + 1] - floors[i] for i in range(m)]
            assert all(b in (0, 1) for b in bits)
            words.add("".join("1" if b else "2" for b in bits))
        assert len(words) == m + 1
        languages[m] = words
    return languages, (alo, ahi)


def minimal_forbidden(langs: dict[int, set[str]], maxlen: int) -> list[str]:
    out = []
    for m in range(1, maxlen + 1):
        prev = langs.get(m - 1, {""})
        for mask in range(1 << m):
            w = "".join("1" if (mask >> i) & 1 else "2" for i in range(m))
            if w not in langs[m] and w[:-1] in prev and w[1:] in prev:
                out.append(w)
    return sorted(out, key=lambda w: (len(w), w))


def check_p7(led: Ledger, mutation: str | None = None):
    langs, (alo, ahi) = certified_rotation_languages(12)
    mf = minimal_forbidden(langs, 12)
    if mutation == "fake_sturmian_word":
        langs[3].add("121")
        mf = minimal_forbidden(langs, 12)
    counts = {m: len(ws) for m, ws in langs.items()}
    led.check(
        "P7_THROUGH12_COROLLARY",
        mf == EXPECTED_MF12 and counts == {m: m + 1 for m in range(1, 13)},
        minimal_forbidden_through_12=mf,
        factor_counts=counts,
        alpha_interval_width=fstr(ahi - alo),
        four_targets_absent={w: w not in langs[len(w)] for w in TARGETS},
    )


def preimage(lo: int, hi: int) -> tuple[int, int]:
    return (3 * lo + 1) // 2, (3 * (hi + 1) + 1) // 2 - 1


def r_iter(x: int, j: int) -> int:
    for _ in range(j):
        x = 2 * x // 3
    return x


def exact_relation(k: int, ell_max: int, shift_threshold: bool = False):
    states = list(range(NS[k], NS[k + 1]))
    edges = set()
    intervals = {u: (u, u) for u in states}
    for height in range(k + 1, ell_max + 1):
        for u in states:
            lo, hi = intervals[u] = preimage(*intervals[u])
            threshold = 2 * NS[height - 1] + (2 if shift_threshold else 0)
            for d, a, b in ((1, max(lo, threshold), hi),
                            (2, lo, min(hi, threshold - 1))):
                if height - d < k:
                    continue
                a += a & 1
                b -= b & 1
                if a > b:
                    continue
                j = height - d - k
                v0, v1 = r_iter(a // 2, j), r_iter(b // 2, j)
                for v in range(v0, v1 + 1):
                    edges.add((u, str(d), v))
    trans = {}
    for u, a, v in edges:
        trans.setdefault((u, a), set()).add(v)
    admitted = {}
    for w in TARGETS:
        cur = set(states)
        for a in w:
            cur = {v for u in cur for v in trans.get((u, a), ())}
        admitted[w] = bool(cur)
    return states, edges, admitted


def check_p8(led: Ledger, mutation: str | None = None):
    expected = {
        6: {"states": 6, "edges": 12, "admitted": {"121": False, "2222": True, "2221222": True, "1221221221": True}},
        8: {"states": 14, "edges": 28, "admitted": {"121": False, "2222": False, "2221222": True, "1221221221": True}},
        13: {"states": 105, "edges": 210, "admitted": {w: False for w in TARGETS}},
        14: {"states": 158, "edges": 316, "admitted": {w: False for w in TARGETS}},
        20: {"states": 1798, "edges": 3596, "admitted": {w: False for w in TARGETS}},
    }
    profiles = {}
    good = True
    for k in expected:
        states, edges, admitted = exact_relation(k, 300, mutation == "shift_relation_threshold")
        profiles[k] = {"states": len(states), "edges": len(edges), "admitted": admitted}
        good &= profiles[k] == expected[k]
    led.check("P8_EXACT_RELATION_PROBE", good, heights=f"k+1..300", profiles=profiles)


def run_selected(led: Ledger, mutation: str | None):
    if mutation == "drop_plus_one":
        check_p1(led, mutation); return
    if mutation == "inflate_121_drift":
        check_p3_certificate(led, mutation); return
    if mutation == "delete_121_exception":
        check_p3_exact(led, mutation); return
    if mutation == "lower_2222_fence":
        check_p4(led, mutation); return
    if mutation == "lower_2221222_fence":
        check_p5(led, mutation); return
    if mutation == "lower_long_height":
        check_p6(led, mutation); return
    if mutation == "fake_sturmian_word":
        check_p7(led, mutation); return
    if mutation == "shift_relation_threshold":
        check_p8(led, mutation); return
    check_p1(led)
    check_p3_certificate(led)
    check_p3_exact(led)
    check_p4(led)
    check_p5(led)
    check_p6(led)
    check_p7(led)
    check_p8(led)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).with_name("output"))
    ap.add_argument("--mutation", choices=sorted(MUTATION_EXPECTED))
    ap.add_argument("--skip-mutations", action="store_true")
    args = ap.parse_args()
    out = args.out_dir.resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    led = Ledger()
    run_selected(led, args.mutation)
    mutations = {}
    if not args.mutation and not args.skip_mutations:
        for name, predicate in MUTATION_EXPECTED.items():
            mout = out / "mutation_runs" / name
            cmd = [sys.executable, str(Path(__file__).resolve()), "--out-dir", str(mout),
                   "--mutation", name, "--skip-mutations"]
            cp = subprocess.run(cmd, text=True, capture_output=True)
            receipt = cp.returncode != 0 and f"{predicate}=FAIL" in (cp.stdout + cp.stderr)
            mutations[name] = {
                "expected_predicate": predicate,
                "exit_code": cp.returncode,
                "named_failure_seen": receipt,
            }
            (mout / "stdout.log").write_text(cp.stdout)
            (mout / "stderr.log").write_text(cp.stderr)
            print(f"MUTATION_{name}={'PASS' if receipt else 'FAIL'} "
                  f"exit={cp.returncode} expected={predicate}")
    status = led.ok() and all(x["named_failure_seen"] for x in mutations.values())
    report = {
        "stamp": STAMP,
        "status": "PASS" if status else "FAIL",
        "python": sys.version,
        "predicates": led.rows,
        "mutations": mutations,
    }
    (out / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    (out / "python_version.txt").write_text(sys.version + "\n")
    (out / "output.txt").write_text("\n".join(
        [f"STAMP={STAMP}", f"STATUS={report['status']}"] +
        [f"{k}={'PASS' if v['passed'] else 'FAIL'}" for k, v in led.rows.items()]
    ) + "\n")
    print(f"STATUS={'PASS' if status else 'FAIL'} out_dir={out}")
    return 0 if status else 1


if __name__ == "__main__":
    raise SystemExit(main())

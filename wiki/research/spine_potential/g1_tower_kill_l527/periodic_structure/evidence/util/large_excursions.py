"""Exact first tests for block-clock counting and one/two large-drop repairs."""

import json
from math import gcd
from pathlib import Path


from checks import check


def run_sum(q, a, t):
    return (q ** t - a ** t) // (q - a)


check(3 ** 256 > 720 * 256 ** 44, "One-drop depth anchor")
check(2 ** (256 ** 2) > 721 * 256 ** 42, "One-drop period anchor")
check(256 * 3 > 256 + 44, "Depth monotonicity margin")

fixtures = (
    (3, 1, (2,), (1,)),
    (3, -1, (1, 2), (5, 7)),
    (3, -1, (1, 1, 1, 2, 1, 1, 4), (17, 25, 37, 55, 41, 61, 91)),
    (5, 1, (1, 4), (1, 3)),
    (5, 1, (1, 1, 5), (13, 33, 83)),
    (5, 1, (1, 3, 3), (17, 43, 27)),
)
counting = 0
for q, sign, word, banks in fixtures:
    low, high = min(banks), max(banks)
    growth = q if sign == 1 else q - 1
    r = 0
    while growth ** r * low < high ** 2:
        r += 1
    seen = set()
    for j, m in enumerate(banks):
        prefix = tuple(word[(j + i) % len(word)] for i in range(r))
        check((1 << sum(prefix)) * high >= growth ** r * low, "Block clock lower bound")
        check((1 << sum(prefix)) >= high, "Too short an integer cylinder")
        check(prefix not in seen, "Duplicate long prefix in one bank interval")
        seen.add(prefix)
        counting += 1

root = Path(__file__).resolve().parents[1]
packet = json.loads((root / "assets" / "clocks.json").read_text())
clocks = set()
for rec in packet["records"]:
    for row in rec["candidates"]:
        clocks.add((rec["base"], rec["depth"], rec["sign"], row["N"], row["t"]))
clocks.add((3, 1, -1, 11, 7))  # The prescribed seven-bank control.

records, hits = [], []
word_cases = 0
for base, d, sign, n, t in sorted(clocks):
    if t > 128:
        records.append({"base": base, "d": d, "sign": sign, "N": n, "t": t, "skipped": "t > 128"})
        continue
    q = base ** d
    delta = (1 << n) - q ** t
    check(sign * delta > 0, "Clock sign")
    denominator = abs(delta)
    for h in (1, 2, 4):
        excess = n - h * t
        if excess < 0:
            continue
        a = 1 << h
        sums = [0] + [run_sum(q, a, j) for j in range(1, t + 1)]
        one_s = sums[t]
        one = one_s % denominator == 0
        if one:
            check(((1 << excess) - 1) % denominator == 0, "One-drop cofactor necessity")
            w = [h] * (t - 1) + [h + excess]
            hits.append({"kind": "one", "base": base, "d": d, "sign": sign,
                         "N": n, "t": t, "h": h, "word": w, "source": one_s // denominator})
        tested, matches, gcd_rejections = 0, 0, 0
        for r in range(1, t):
            s = t - r
            u = q ** s * sums[r]
            v = a ** r * sums[s]
            g = gcd(v, denominator)
            # Strong divisibility of the run sums is checked separately.
            check(gcd(sums[r], sums[s]) == sums[gcd(r, s)], "Run-sum strong divisibility")
            if u % g:
                gcd_rejections += 1
                continue
            modulus = denominator // g
            target = (-u // g) * pow(v // g, -1, modulus) % modulus if modulus > 1 else 0
            power = 2 % modulus if modulus > 1 else 0
            for e in range(1, excess):
                tested += 1
                word_cases += 1
                closed = power == target
                numerator = u + (v << e)
                check(closed == (numerator % denominator == 0), "Discrete-log closure equivalence")
                if closed:
                    matches += 1
                    w = [h] * (r - 1) + [h + e] + [h] * (s - 1) + [h + excess - e]
                    source = numerator // denominator
                    bank = source
                    for k in w:
                        z = q * bank + sign
                        check((z & -z).bit_length() - 1 == k, "Two-drop valuation")
                        bank = z >> k
                        check(bank > 0 and gcd(bank, 2 * q) == 1, "Two-drop bank")
                    check(bank == source, "Two-drop integer closure")
                    hits.append({"kind": "two", "base": base, "d": d, "sign": sign,
                                 "N": n, "t": t, "h": h, "r": r, "e": e,
                                 "word": w, "source": source})
                power = (2 * power) % modulus if modulus > 1 else 0
        records.append({"base": base, "d": d, "sign": sign, "N": n, "t": t,
                        "h": h, "excess": excess, "one_drop_hit": one,
                        "two_drop_tests": tested, "two_drop_hits": matches,
                        "gcd_rejected_splits": gcd_rejections})

summary = {"scope": "Retained exact clocks plus prescribed negative-three seven-cycle; t<=128 and h in 1,2,4. Both drops have positive excess.",
           "block_counting_checks": counting, "tested_cases": sum("skipped" not in r for r in records),
           "skipped_clocks": sum("skipped" in r for r in records), "two_drop_word_cases": word_cases,
           "hits": hits}
(root / "output" / "large_excursions.json").write_text(json.dumps({"summary": summary, "records": records}, indent=2) + "\n")
check(any(row["base"] == 5 and row["source"] == 13 and row["kind"] == "one" for row in hits), "Lost one-drop five control")
check(any(row["base"] == 5 and row["source"] == 17 and row["kind"] == "two" for row in hits), "Lost two-drop five control")
check(any(row["base"] == 3 and row["sign"] == -1 and row["source"] == 17 and row["kind"] == "two" for row in hits), "Lost two-drop negative-three control")
print(json.dumps({key: value for key, value in summary.items() if key != "hits"}, indent=2), flush=True)
print("Exact retained hits:", len(hits), "(all written to the JSON); controls passed.", flush=True)

check(summary["tested_cases"] == 161, "Complete retained excursion domain")
check(summary["two_drop_word_cases"] == 2714969, "Exact two-drop split coverage")
check(summary["skipped_clocks"] == 46 and len(hits) == 12, "Declared skips and controls")

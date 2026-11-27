"""Exact closure decoder for all floor-safe prefix corrections at selected clocks.

The clock list is reused from the exact retained clock selection, not a new orbit census. Each tested
case covers (B+1)^(t-1) prefix choices without enumerating these words.
"""

import json
from math import gcd
from pathlib import Path


from checks import check


def decode_case(q, sign, n, t, h, source_cap=20000):
    k = n // t
    b = k - h
    if b < 0:
        return {"skipped": "empty floor-safe strip"}
    a = [(n * i + t - 1) // t for i in range(t + 1)]
    weights = [(1 << a[i]) * q ** (t - 1 - i) for i in range(t)]
    base_s = sum(weights)
    delta = (1 << n) - q ** t
    check(sign * delta > 0, "Wrong clock sign")
    denominator = abs(delta)
    max_s = weights[0] + (1 << b) * (base_s - weights[0])
    lo = (base_s + denominator - 1) // denominator
    hi = max_s // denominator
    modulus = 1 << a[1]
    residue = weights[0] * pow(denominator, -1, modulus) % modulus
    first = lo + (residue - lo) % modulus
    count = max(0, (hi - first) // modulus + 1)
    record = {"h": h, "B": b, "N": n, "t": t,
              "bank_interval": [lo, hi], "entry_modulus": modulus,
              "entry_residue": residue, "candidate_sources": count}
    if count > source_cap:
        return record | {"skipped": "source count exceeds first-test cap"}
    solutions = []
    failures = {"nonunit": 0, "coefficient": 0, "negative": 0, "final": 0}
    coeff_to_e = {(1 << j) - 1: j for j in range(b + 1)}
    for source in range(first, hi + 1, modulus):
        if gcd(source, q) > 1:
            failures["nonunit"] += 1
            continue
        target = source * denominator - base_s
        exponents = [0]
        good = True
        for i in range(1, t):
            check(target % (1 << a[i]) == 0, "Unaccounted binary carry")
            gap = a[i + 1] - a[i]
            check(gap > b, "Nonunique coefficient decoder")
            coeff = (target >> a[i]) * pow(q ** (t - 1 - i), -1, 1 << gap) % (1 << gap)
            if coeff not in coeff_to_e:
                failures["coefficient"] += 1
                good = False
                break
            target -= coeff * weights[i]
            if target < 0:
                failures["negative"] += 1
                good = False
                break
            exponents.append(coeff_to_e[coeff])
        if good and target:
            failures["final"] += 1
            good = False
        if not good:
            continue
        exponents.append(0)
        word = [a[i + 1] + exponents[i + 1] - a[i] - exponents[i] for i in range(t)]
        check(min(word) >= h, "Decoder lost floor")
        m = source
        banks = []
        for v in word:
            banks.append(m)
            z = q * m + sign
            check(z > 0 and (z & -z).bit_length() - 1 == v, "Wrong exact valuation")
            m = z >> v
            check(gcd(m, 2 * q) == 1, "Not a natural unit")
        check(m == source, "No integer closure")
        solutions.append({"source": source, "word": word, "banks": banks})
    return record | {"failures": failures, "solutions": solutions}


root = Path(__file__).resolve().parents[1]
packet = json.loads((root / "assets" / "clocks.json").read_text())
records = []
hits = []
for subject in packet["records"]:
    q = subject["base"] ** subject["depth"]
    sign = subject["sign"]
    for case in subject["candidates"]:
        n, t = case["N"], case["t"]
        if t > 5000:
            records.append({"base": subject["base"], "depth": subject["depth"],
                            "sign": sign, "N": n, "t": t, "skipped": "t > 5000"})
            continue
        for h in (1, 2, 4, 8):
            if n // t < h:
                continue
            record = {"base": subject["base"], "depth": subject["depth"], "sign": sign}
            record.update(decode_case(q, sign, n, t, h))
            records.append(record)
            for solution in record.get("solutions", []):
                hits.append({key: record[key] for key in ("base", "depth", "sign", "h", "B", "N", "t")} | solution)

summary = {"scope": "All floor-safe prefix strips on the retained the exact retained clock selection clock list; t<=5000, h in 1,2,4,8, at most 20000 entry sources per case.",
           "records": len(records), "tested": sum("skipped" not in r for r in records),
           "entry_sources": sum(r.get("candidate_sources", 0) for r in records),
           "skipped": sum("skipped" in r for r in records), "hits": hits}
(root / "output" / "prefix_strips.json").write_text(json.dumps({"summary": summary, "records": records}, indent=2) + "\n")
print(json.dumps(summary, indent=2), flush=True)
check(any(h["base"] == 5 and h["depth"] == 1 and h["source"] == 3 for h in hits), "Lost five-map two-cycle")
check(any(h["base"] == 5 and h["depth"] == 1 and h["source"] == 43 for h in hits), "Lost five-map three-cycle")
check(any(h["base"] == 3 and h["sign"] == -1 and h["source"] == 7 for h in hits), "Lost negative-three two-cycle")
print("Decoder controls passed.", flush=True)

check(summary["tested"] == 345, "Complete retained strip domain")
check(summary["entry_sources"] == 241, "Exact source candidate count")
check(summary["skipped"] == 5, "Only the five declared large clocks skipped")
check(all(r.get("skipped") == "t > 5000" for r in records if "skipped" in r),
      "No source interval was truncated")

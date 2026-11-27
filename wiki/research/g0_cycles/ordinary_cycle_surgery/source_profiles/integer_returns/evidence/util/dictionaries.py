"""Exact deterministic replay of the three finite source-first dictionaries."""
import json
from pathlib import Path

from . import fixed_clock as actual


BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'assets'
CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def v2(n):
    need(n > 0, "positive valuation argument")
    return (n & -n).bit_length() - 1


def family(e, c, anchors, low, high, height):
    xs, _ = actual.cycle(e, c)
    loops = {}
    for anchor in anchors:
        for k0 in range(low, high + 1):
            k = k0
            ks, hs, ys = [], [], []
            for i, exponent in enumerate(e):
                u = anchor * xs[i] + c * k
                if u <= 0:
                    break
                h = v2(u)
                if h > height:
                    break
                numerator = 3 * k - anchor + 2**h
                if numerator % 2**exponent:
                    break
                successor = numerator // 2**exponent
                if not low <= successor <= high:
                    break
                ks.append(k)
                hs.append(h)
                ys.append(u // 2**h)
                k = successor
            else:
                if k != k0:
                    continue
                f = [a + hs[(i + 1) % len(e)] - hs[i] for i, a in enumerate(e)]
                need(min(f) >= 1, "literal exponent legality")
                need(ys == actual.cycle(f, c)[0], "native target independently reconstructed")
                if max(f) > 2:
                    loops[(anchor, tuple(ks), tuple(hs))] = (f, ys)
    return loops


def remainder(polynomial, divisor):
    values = list(polynomial)
    need(divisor[-1] == 1, "monic divisor")
    while len(values) >= len(divisor):
        factor = values[-1]
        shift = len(values) - len(divisor)
        for i, coefficient in enumerate(divisor):
            values[i + shift] -= factor * coefficient
        values.pop()
    return values


def main():
    counts = {}
    configurations = [
        ("dictionary_anchor_seven.json", [7], 0, 32, 5),
        ("dictionary_positive.json", list(range(1, 32, 2)), 0, 64, 7),
        ("dictionary_signed.json", list(range(1, 32, 2)), -64, 64, 7),
    ]
    for name, anchors, low, high, height in configurations:
        data = json.loads((HERE / name).read_text())
        need(data["N"] == high and data["H"] == height, "retained dictionary limits")
        need(len(data["sources"]) == 30, "all thirty retained source words")
        count = 0
        for row in data["sources"]:
            need(set(row["word"]) <= {1, 2}, "binary source of rank descent")
            loops = family(row["word"], row["c"], anchors, low, high, height)
            witness = row["witness"]
            need(bool(loops) == bool(witness), "complete deterministic existence check")
            if witness:
                key = (witness["anchor"], tuple(witness["k"]), tuple(witness["h"]))
                need(key in loops, "retained witness belongs to recomputed dictionary")
                word, states = loops[key]
                need(word == witness["word"] and states == witness["states"],
                     "exact retained target word and states")
                count += 1
        counts[name] = count
    need(list(counts.values()) == [19, 23, 26], "reported finite dictionary successes")

    spectral = json.loads((HERE / "cofactor_factor.json").read_text())
    e, c = spectral["word"], spectral["c"]
    xs, determinant = actual.cycle(e, c)
    need(xs == spectral["source_states"], "actual cofactor source reconstructed")
    prefix, weights = 1, []
    for exponent in e:
        weights.append(prefix)
        prefix *= 2**exponent
    cofactor = [w * x for w, x in zip(weights, xs)]
    need(cofactor == spectral["cofactor"], "actual scaled cofactor reconstructed")
    q = spectral["factor"]
    need(not any(remainder(list(reversed(weights)), q)), "source has common spectral factor")
    cofactor_remainder = remainder(list(reversed(cofactor)), q)
    need(cofactor_remainder == spectral["remainder"], "retained exact cofactor remainder")
    need(not any(cofactor_remainder), "cofactor has common spectral factor")
    modulus = [-2**sum(e)] + [0] * (len(e) - 1) + [1]
    need(not any(remainder(modulus, q)), "factor survives the twisted cyclic modulus")
    need(determinant == 686321335, "retained source determinant")
    print(json.dumps(counts, sort_keys=True))
    print(f"PASS {CHECKS + actual.CHECKS} active exact checks; finite dictionaries and cofactor only")


if __name__ == "__main__":
    main()

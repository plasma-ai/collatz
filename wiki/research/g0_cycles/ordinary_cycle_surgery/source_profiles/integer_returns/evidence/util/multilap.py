"""Reconstruct the exact native three-lap witness; no cached verdict is used."""
import json
from fractions import Fraction
from pathlib import Path


CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def v2(n):
    need(n > 0, "positive valuation argument")
    return (n & -n).bit_length() - 1


def period(word):
    return next(
        p for p in range(1, len(word) + 1)
        if len(word) % p == 0 and word == word[:p] * (len(word) // p)
    )


def states(word, c):
    rho, power = 0, 1
    for e in word:
        rho = 3 * rho + power
        power *= 2**e
    determinant = power - 3**len(word)
    need(determinant > 0, "positive determinant")
    x = Fraction(c * rho, determinant)
    initial = x
    result = []
    for e in word:
        need(x > 0 and x.denominator == 1 and x.numerator % 2 == 1,
             "positive odd integral cycle state")
        result.append(int(x))
        x = (3 * x + c) / 2**e
    need(x == initial, "closed cycle seam")
    return result


def main():
    path = Path(__file__).resolve().parents[1]/'assets/multilap_cycle.json'
    witness = json.loads(path.read_text())
    e, c = witness["source"], witness["forcing"]
    source = states(e, c)
    b = sum(e) - len(e)
    scale = 2**b
    starts = witness["clock_starts"]
    need(len(starts) == 3 and len(set(starts)) == 3, "genuine three-cycle")
    u = starts[0]
    us, hs = [], []
    for lap in range(3):
        need(u == starts[lap], "recorded source-clock boundary")
        for i, exponent in enumerate(e):
            need(source[i] <= u <= scale * source[i], "canonical size interval")
            need((u - source[i]) % c == 0, "native anchor-one residue")
            h = v2(u)
            need(h <= b, "canonical height bound")
            numerator = 3 * u + c * 2**h
            need(numerator % 2**exponent == 0, "integral source-clock edge")
            us.append(u)
            hs.append(h)
            u = numerator // 2**exponent
    need(u == starts[0], "full three-lap seam")
    f = [e[i % len(e)] + hs[(i + 1) % len(hs)] - h
         for i, h in enumerate(hs)]
    need(min(f) >= 1, "positive literal exponents")
    target = [u // 2**h for u, h in zip(us, hs)]
    need(hs == witness["h"], "all retained heights reconstructed")
    need(f == witness["word"], "all retained exponents reconstructed")
    need(target == witness["states"], "all retained states reconstructed")
    need(target == states(f, c), "target reconstructed independently from its word")
    ps, pt = period(e), period(f)
    source_rank = [sum(e[:ps]) - ps, sum(v > 1 for v in e[:ps])]
    target_rank = [sum(f[:pt]) - pt, sum(v > 1 for v in f[:pt])]
    need(source_rank == witness["source_rank"], "primitive source rank")
    need(pt == witness["primitive_period"] == 54, "primitive target period")
    need(target_rank == witness["primitive_rank"], "primitive target rank")
    need(target_rank > source_rank, "multi-lap target increases original rank")
    print(f"PASS {CHECKS} active exact checks; native rank {source_rank} -> {target_rank}")


if __name__ == "__main__":
    main()

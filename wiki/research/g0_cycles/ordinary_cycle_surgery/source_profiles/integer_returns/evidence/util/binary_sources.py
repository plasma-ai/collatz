"""Separate product enumeration replays the finite binary-source coverage."""
import json
from itertools import product
from math import gcd
from pathlib import Path

from .minimum import cycle


BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'assets'
CHECKS = 0


def need(condition, reason):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(reason)


def main():
    data = json.loads((HERE/"binary_sources.json").read_text())
    cells = {(row["K"], row["A"]): row for row in data["cells"]}
    words, checked = 0, set()
    for K in range(3, data["limit"]+1):
        for e in product([1, 2], repeat=K):
            A = sum(e)
            D = 2**A-3**K
            if D <= 0 or A >= 2*K:
                continue
            if any(all(e[i] == e[i % q] for i in range(K))
                   for q in range(1, K) if K % q == 0):
                continue
            words += 1
            source_rho = sum(3**(K-1-i)*2**sum(e[:i]) for i in range(K))
            G = gcd(D, source_rho)
            target = cells[K, A]["witnesses"][str(G)]
            need(len(target) == K and sum(target) == A, "complete original target counts")
            need(max(target) >= 3, "strict nonbinary target")
            target_rho = sum(3**(K-1-i)*2**sum(target[:i]) for i in range(K))
            need(target_rho % G == 0, "full native target admission")
            key = K, A, G
            if key not in checked:
                ys = cycle(target, D//G)
                need(all(y.denominator == 1 and y.numerator % 2 and y > 0 for y in ys),
                     "every phase is an actual positive odd native integer")
                checked.add(key)
    result = {"binary_indexed_sources": words, "modulus_groups": len(checked),
              "explicit_checks": CHECKS, "max_K": data["limit"]}
    (BASE/"output/binary_sources.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()

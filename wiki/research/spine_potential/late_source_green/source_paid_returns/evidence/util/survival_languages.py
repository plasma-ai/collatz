"""Small exact first tests of ordinary survival and aligned block prefixes.

The census is bounded and makes no asymptotic claim. Python integers avoid
overflow. Every original threshold is retained until its first actual exit.
"""
from collections import Counter
import json
from pathlib import Path
import sys

from joint_likelihood import window
from moment_checks import block_data


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def require(value, reason):
    if not value:
        raise ValueError(reason)


def band(h):
    ordinary, sampled = Counter(), Counter()
    for z in range(2**h, 2**(h+1)):
        x = z
        for t in range(1, 10001):
            x = step(x)
            if 2*x <= z:
                ordinary[t] += 1
                break
        else:
            raise ValueError("unresolved ordinary boundary")
        x = z
        for g in range(1, 1001):
            x, _, _ = window(x)
            if 2*x <= z:
                sampled[g] += 1
                break
        else:
            raise ValueError("unresolved sampled boundary")
    def survivors(counts):
        n = 2**h
        result = [n]
        for t in range(1, max(counts)+1):
            n -= counts[t]
            result.append(n)
        require(result[-1] == 0, "complete finite band")
        return result
    return dict(H=h, ordinary=survivors(ordinary), sampled=survivors(sampled))


def language(pair, depth=8):
    length = len(pair[0])
    Q = 2**length
    blocks = []
    for word in pair:
        P, q, C, _ = block_data(word)
        require(q == Q, "equal block lengths")
        blocks.append(((-C*pow(P, -1, Q)) % Q, P, C))
    cases = Counter()
    maxima = {}
    stack = [(0, 0, 1, 0)]
    while stack:
        n, a, P, C = stack.pop()
        mod = Q**n
        if n:
            z = mod+a
            x = (P*z+C)//mod
            require((P*z+C) % mod == 0, "actual complete prefix")
            extra = 0
            while extra < 100:
                row = next((b for b in blocks if x % Q == b[0]), None)
                if row is None:
                    break
                _, p, c = row
                require((p*x+c) % Q == 0, "actual continuation guard")
                x = (p*x+c)//Q
                extra += 1
            require(extra < 100, "unresolved language prefix")
            cases[n] += 1
            if n not in maxima or extra > maxima[n][0]:
                maxima[n] = (extra, z)
        if n < depth:
            image = (P*a+C)//mod
            require((P*a+C) % mod == 0, "source residue integrality")
            for residue, p, c in blocks:
                lift = ((residue-image)*pow(P, -1, Q)) % Q
                stack.append((n+1, a+mod*lift, P*p, p*C+mod*c))
    require(all(cases[n] == 2**n for n in range(1, depth+1)), "complete aligned words")
    return dict(words=pair, depth=depth, cases=dict(cases),
                witnesses={n:dict(extra=e, z=str(z)) for n, (e,z) in maxima.items()})


def main():
    bands = [band(h) for h in range(8, 13)]
    pairs = [("1101110", "1110110"), ("110", "101"),
             ("11110111000", "11110110100")]
    result = dict(bands=bands, languages=[language(pair) for pair in pairs])
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()

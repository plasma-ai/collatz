"""Exhaustive bounded odd-denominator calibration."""

from math import gcd
from common import require


def rational_scan():
    S = 2000000
    denoms = list(range(1, 100, 2))
    outputs = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        depth = 1
        while q**depth <= 99 * S:
            depth += 1
        M = q**depth
        weights = [-(p - q) * q**j * pow(p, -j - 1, M) % M for j in range(depth)]
        residues = [(0, 0)]
        for j, a in enumerate(weights):
            residues += [((s + a) % M, mask | 1 << j) for s, mask in residues[:]]
        survivors = []
        for s, mask in residues:
            for d in denoms:
                A = d * s % M
                if not 1 <= A <= d * S or gcd(A, d) != 1:
                    continue
                B = A
                digits = []
                for i in range(1000):
                    e = -B * pow(d, -1, q) % q
                    if e > 1:
                        break
                    numerator = p * B + (p - q) * d * e
                    require(numerator % q == 0, "numerator % q == 0")
                    B = numerator // q
                    digits.append(e)
                    if i < depth:
                        require(e == mask >> i & 1, "e == mask >> i & 1")
                else:
                    raise RuntimeError(
                        "long surviving candidate needs individual examination"
                    )
                require(len(digits) >= depth, "len(digits) >= depth")
                survivors.append(
                    dict(
                        numerator=A,
                        denominator=d,
                        length=len(digits),
                        digits="".join(map(str, digits)),
                        next_digit=e,
                        last_numerator=B,
                    )
                )
        survivors.sort(key=lambda x: (-x["length"], x["denominator"], x["numerator"]))
        result = dict(
            p=p,
            q=q,
            source_upper=S,
            odd_denominator_upper=99,
            initial_depth=depth,
            enumerated_cylinders=len(residues),
            survivors_at_initial_depth=len(survivors),
            maximum_length=survivors[0]["length"] if survivors else None,
            maximum_upper_if_none=depth - 1 if not survivors else None,
            longest=survivors[:20],
        )
        outputs.append(result)
        print(
            "rational",
            p,
            q,
            "initial",
            depth,
            "count",
            len(survivors),
            "max",
            result["maximum_length"],
            flush=True,
        )
    return outputs

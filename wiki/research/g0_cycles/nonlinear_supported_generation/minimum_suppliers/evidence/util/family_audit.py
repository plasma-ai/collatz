"""Audit the 'only rotations' assertion on the actual c,c'<=4 panel.

The slope-class shortcut discards the whole unit slope class before inspection.
Here every free map is retained; a rotation is identified by its affine
formula T_2^k (0<=k<=c) or T_1^{-k} (0<=k<=c'), not its slope alone.
"""

from storage import output_path
from fractions import Fraction as Q
from pathlib import Path
import json
from finite_cover import carry, det, compositions
from suppliers import affine, compose


def inv(w, y):
    return (2 ** sum(w) * y - carry(w)) / 3 ** len(w)


def free(q):
    d = q.denominator
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d == 1


def main():
    found = {}
    unclassified = []
    for c in range(1, 5):
        for cp in range(1, 5):
            b = (2,) * c + (1,) * cp
            n, A = (len(b), sum(b))
            yc = inv((2,) * c, Q(-1))
            rotations = {affine((2,) * k) for k in range(c + 1)}
            rotations |= {(Q(2, 3) ** k, Q(2, 3) ** k - 1) for k in range(cp + 1)}
            for v in compositions(n, A):
                for i in range(n + 1):
                    for j in range(i, n + 1):
                        p, r, q = (v[:i], v[i:j], v[j:])
                        e1, e2 = (inv(p, Q(1)), inv(p + r, Q(-1)))
                        lam = (e2 - e1) / (yc - 1)
                        mu = e1 - lam
                        if lam <= 0 or not free(lam) or (not free(mu)):
                            continue
                        if lam * carry(b) + mu * det(b) != carry(v):
                            continue
                        H = (lam, mu)
                        found[tuple(map(str, H))] = True
                        if H not in rotations:
                            unclassified.append(
                                dict(c=c, cp=cp, H=list(map(str, H)), p=p, r=r, q=q)
                            )
    result = dict(
        distinct_maps=len(found),
        maps=[list(k) for k in sorted(found)],
        nonrotations=unclassified,
    )
    output_path('family_audit.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
    return result


if __name__ == '__main__':
    main()

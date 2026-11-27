"""Separate equal-exponent reductions from genuinely mixed inverse pairs."""
from __future__ import annotations

import json
from fractions import Fraction

from quotient_graph_probe import HERE, OUTPUT, source, require
from nonbinary_predecessor_repair import fibres
from quotient_two_prime_tree import core
from nonbinary_predecessor_probe import step


def main():
    w = json.loads((HERE/'nonbinary_predecessor_word.json').read_text())['word']
    c, xs, D = source(w)
    zs, labels, _ = fibres(xs, c)
    levels = [(e-w[(j-1) % len(w)])//2 for j, e in labels]
    best = None
    tested = 0
    for i, u in enumerate(zs):
        for j in range(i):
            if levels[i] == levels[j] or labels[i][1] == labels[j][1]:
                continue
            d = core(u-zs[j])
            tested += 1
            if best is None or d < best[0]:
                best = d, i, j
    d, i, j = best
    delta = abs(zs[i]-zs[j])
    a = (delta & -delta).bit_length()-1
    delta >>= a
    b = 0
    while delta % 3 == 0:
        delta //= 3
        b += 1
    require(delta == d, 'paid mixed-pair normalization')
    out = dict(tested_pairs=tested, labels=[labels[i], labels[j]],
               levels=[levels[i], levels[j]], v2=a, v3=b,
               exact_ratio=str(Fraction(d, c)), subunit=d < c)
    z = d
    word = []
    path = [float(Fraction(z, c))]
    for _ in range(32):
        if z < c:
            break
        z, e = step(z, c)
        word.append(e)
        path.append(float(Fraction(z, c)))
    out['excursion'] = dict(exponents=word, normalized_path=path,
                            exact_endpoint=str(Fraction(z, c)), subunit=z < c)
    (OUTPUT / "predecessor_mixed_pair_result.json").write_text(json.dumps(out, indent=2)+'\n')
    print({k:v for k,v in out.items() if k not in ('exact_ratio', 'excursion')}, float(Fraction(d, c)))
    print('Excursion', word, path, 'subunit', z < c)


if __name__ == '__main__':
    main()

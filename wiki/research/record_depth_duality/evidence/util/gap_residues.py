"""Complete small residue and recurrence checks for the critical gap language."""
from __future__ import annotations

from .gap_cocycle import back, classes, gap, trace
from .guarded_cf import driver, factors
from .native import require


def run():
    count = 0
    for k in range(1, 10):
        for lo, hi, word in factors(3, k):
            require(
                driver(3, k, lo) == driver(3, k, (lo + hi) / 2) == word,
                'exact phase boundary convention',
            )
            residues = classes(word)
            brute = {d for d in range(3**k) if trace(d, word)[1]}
            require(
                residues == brute and len(residues) == 3 ** word.count(2),
                'native domain equals signed direct sum',
                k,
                word,
            )
            count += 1
    require(count == 54, 'all critical factors through length nine')
    for d in range(10000):
        for e in (1, 2):
            p = back(d, e)
            if p is not None:
                require(gap(p, e) == d, 'native inverse')
            z = gap(d, e)
            if z is not None:
                require(back(z, e) == d, 'native reverse identity')
    qs = (1, 1, 2, 5, 12, 41, 53, 306)
    for k in range(1, 31):
        j = max(j for j in range(len(qs) - 1) if qs[j] <= k)
        r = k + qs[j] + qs[j + 1] - 1
        needed = {w for _, _, w in factors(3, k)}
        require(
            all(
                {w[i : i + k] for i in range(r - k + 1)} == needed
                for _, _, w in factors(3, r)
            ),
            'complete recurrence upper test',
            k,
        )
        require(
            any(
                {w[i : i + k] for i in range(r - k)} != needed
                for _, _, w in factors(3, r - 1)
            ),
            'sharp recurrence lower test',
            k,
        )
    minima = []
    for _, _, w in factors(3, 5):
        mu = min(d or 3**5 for d in classes(w))
        minima.append((w, mu))
    require(
        min(mu for _, mu in minima) == 2 and max(mu for _, mu in minima) == 15,
        'length-five extremal minima',
    )
    require(
        sorted(mu for w, mu in minima if w == w[::-1]) == [2, 3],
        'palindrome need not be a hardest factor',
    )
    for d0, expected in ((68132050, 60), (76648556, 62), (114972834, 63)):
        lengths = []
        for _, _, w in factors(3, 120):
            states, ok = trace(d0, w)
            require(not ok, 'long-survivor witness exits')
            lengths.append(len(states) - 1)
        require(max(lengths) == expected, 'all-phase finite witness duration', d0)
    return {'residue_factors': count, 'recurrence_lengths': 30}

"""Finite logarithmic proposals; every mathematical witness needs exact replay.

This generator supplies no absence or completeness theorem. Its floating point
ordering is only a discovery device, never a certificate premise.
"""
from math import exp, floor, log, log1p
from checks import prefixes

def candidates(cone, word, target):
    K = len(word)
    A, H = sum(word), prefixes(target)
    logrho = A * log(2) - K * log(3)
    phases = [(H(i) * log(2) - i * log(3)) / logrho for i in range(K)]
    target_order = sorted(range(K), key=lambda i: phases[i] % 1)
    seen = set()
    for epsilon in (None, 0, 1 / 32, 1 / 8, 1 / 2, 2, 8):
        if epsilon is None:
            anchors = [j / K for j in range(K)]
        else:
            anchors = [(cone.S(j) * log(2) - j * log(3)
                        + log1p(epsilon * exp(j * A * log(2) / K - cone.S(j) * log(2)))) / logrho
                       for j in range(K)]
        source_order = sorted(range(K), key=lambda j: anchors[j] % 1)
        for rotation in range(K):
            order = target_order[rotation:] + target_order[:rotation]
            perm = [0] * K
            for j, i in zip(source_order, order):
                perm[j] = i
            diffs = [phases[i] - anchors[j] for j, i in enumerate(perm)]
            cuts = sorted({0.0, 1.0} | {(d + 0.5) % 1 for d in diffs})
            for left, right in zip(cuts, cuts[1:]):
                center = (left + right) / 2
                laps = [floor(d - center + 0.5) for d in diffs]
                carries = tuple(j - i + K * n for j, (i, n) in enumerate(zip(perm, laps)))
                shift = -(min(carries) // K) * K
                carries = tuple(c + shift for c in carries)
                if carries in seen:
                    continue
                seen.add(carries)
                yield carries

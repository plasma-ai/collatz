"""Exact finite graph checks; no asymptotic inference."""

from collections import Counter

from util.energy import fibres


def row(A):
    _, _, old, minima = fibres(A, 3, 1)
    labels, _, _, upper_minima = fibres(2 * A, 3, 1)
    k = (2 * A).bit_length()

    def weight(m):
        j = m.bit_length() - 1
        return 9**j * 8 ** (k - j)

    initial, output, groups = (Counter(), Counter(), Counter())
    for b, count in old.items():
        initial[b % 81] += weight(minima[b]) * count**2
        if labels[b] >= 2 * A:
            groups[labels[b]] += count
    for b, count in groups.items():
        output[b % 81] += weight(upper_minima[b]) * count**2
    return {
        "A": A,
        "coefficients": [40 * output[r] - 97 * initial[r] for r in range(2, 81, 3)],
    }

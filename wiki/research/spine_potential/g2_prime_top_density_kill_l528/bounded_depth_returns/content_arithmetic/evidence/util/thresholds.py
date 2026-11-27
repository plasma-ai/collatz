"""Exact constants in the hierarchical probability and deep-return estimates."""

from util.obligations import require
import random


def run():
    """Run the declared deterministic finite checks."""
    K = 1792
    rng = random.Random(528404)
    tests = []
    for m in range(1, 13):
        km = 512**m
        cut = 40 * (7 * km - K) // 41
        tests.extend((max(1, cut + j) for j in range(-4, 5)))
    for _ in range(3000):
        tests.append(rng.randrange(1, 512 ** rng.randrange(1, 13)))
    for t in tests:
        L = K + (t + 39) // 40
        H = t + L
        km = 0
        k = 512
        while 7 * k < H:
            km = k
            k *= 512
        prev = km // 512 if km > 512 else 0
        require(L >= 56 * prev + 14, 'L >= 56 * prev + 14')
        require(14 * (L // 7 - 4 * prev) >= L, '14 * (L // 7 - 4 * prev) >= L')
    require(4 * 4481**2 < 2**32, '4 * 4481 ** 2 < 2 ** 32')
    require(3**5 < 2**8, '3 ** 5 < 2 ** 8')
    for t in range(1, 100):
        k = 4 * t + 16
        for L in (1, 2, 7, 18, 28, 48, 88, 1000):
            bound5 = 2 * k * L - 8 * L - 3 * t - 20
            require(bound5 >= 5 * t + 4, 'bound5 >= 5 * t + 4')
    return {
        'hierarchical_cutoff_cases': len(tests),
        'deep_original_seed_bounds': 99 * 8,
        'probability_constant_K': K,
    }

"""Exact finite matched U/W segments for the natural-value diagnostics."""

U = "10110110"
W = "10110110110"


def affine(word):
    m = a = gamma = 0
    for digit in word:
        if digit == "1":
            gamma = 3 * gamma + 2 ** m
            a += 1
        m += 1
    return m, a, gamma


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def segment(k, rng, s=24, delta=12, top_length=6):
    prefix = "".join(rng.choice([U, W]) for _ in range(6))
    sigma = prefix + "".join(U if rng.random() < 0.3 else W for _ in range(k))
    m, a, gamma = affine(sigma)
    modulus = 2 ** m
    residue = (-gamma * pow(3, -a, modulus)) % modulus
    offset = (3 ** a * residue + gamma) // modulus
    match_modulus = 2 ** s
    rho = ((offset - residue) * pow((modulus - 3 ** a) % match_modulus,
                                    -1, match_modulus)) % match_modulus
    n_prime = 2 * m + s + delta
    free_length = n_prime - top_length - s
    top = rng.randrange(2 ** (top_length - 1), 2 ** top_length)
    free = rng.randrange(2 ** free_length)
    t = top * 2 ** (n_prime - top_length) + match_modulus * free + rho
    x0 = residue + modulus * t
    x1 = offset + 3 ** a * t
    if x0 % match_modulus != x1 % match_modulus:
        raise RuntimeError("matched-segment construction failed")
    return sigma, x0, x1, m


def V_both(n):
    word = bin(n)[3:]
    total_parity = (word.count("1") + 1) % 2
    prefix_parity = 1
    count = 0
    for digit in word:
        suffix_parity = (total_parity - prefix_parity - int(digit)) % 2
        if prefix_parity == suffix_parity == 0 and digit == "0":
            count += 1
        prefix_parity ^= int(digit)
    return count

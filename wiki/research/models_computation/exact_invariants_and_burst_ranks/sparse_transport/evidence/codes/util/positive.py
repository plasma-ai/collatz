"""First test of positive integer approximants; no infinite height bound is asserted."""

from .common import require as check
from .windows import run_path


def seed_residue(bits):
    modulus = 2**bits
    total, term, exponent, i = 1, 1, 0, 0
    while True:
        k = 20 + i + (-1) ** i
        exponent += k + 11
        if exponent >= bits:
            return total % modulus
        term = term * 2 ** (k + 11) * pow(3**k, -1, modulus) % modulus
        total += term
        i += 1


def positive_pair(residue, modulus):
    """Produce a positive pair from convergents and balanced intermediate ones.

    This returns the least maximum coordinate among this explicit finite
    candidate list. No claim of optimality among all integer pairs is used.
    """
    candidates = [(1, residue), (modulus, 0)]
    p0, p1, a0, a1 = 0, 1, 1, 0
    num, den = residue, modulus
    while den:
        quotient, remainder = divmod(num, den)
        b0, b1 = a0 * residue - p0 * modulus, a1 * residue - p1 * modulus
        indices = {1, quotient}
        # On an intermediate segment A(t) and B(t) are affine. Include
        # the two neighboring integers at coordinate equality and at B=0.
        for numerator, denominator in [(b0 - a0, a1 - b1), (-b0, b1)]:
            if denominator:
                k = numerator // denominator
                indices.update((k - 1, k, k + 1))
        for k in indices:
            if 1 <= k <= quotient:
                a, b = a0 + k * a1, b0 + k * b1
                if a > 0 and b >= 0:
                    candidates.append((a, b))
        p0, p1 = p1, p0 + quotient * p1
        a0, a1 = a1, a0 + quotient * a1
        num, den = den, remainder
    return min(candidates, key=lambda pair: max(pair))


def run_suite():
    rows = []
    expected = {128: 64, 256: 128, 512: 251, 1024: 513, 2048: 1024}
    for bits in (128, 256, 512, 1024, 2048):
        modulus = 2**bits
        residue = seed_residue(bits)
        a, b = positive_pair(residue, modulus)
        check(a > 0 and b >= 0, "positive form signs")
        check((a * residue - b) % modulus == 0, "positive form exact congruence")
        height = max(a, b).bit_length()
        check(height == expected[bits], "retained positive form height")
        code, exponent, i = [], 0, 0
        while exponent < bits:
            k = 20 + i + (-1) ** i
            code.append(k)
            exponent += k + 11
            i += 1
        z0, original_rank, _ = run_path(code, full_words=False)
        integer_form = (16679 - 2048 * z0) * a - 16679 * b
        check(integer_form < 0, "positive forms exclude the negative source target")
        check(integer_form % modulus == 0, "same-source finite certificate congruence")
        check(abs(integer_form) >= modulus, "same-source finite height obstruction")
        # A fixed negative rational control must not exhibit an unbounded
        # surplus: 7B+5A is a nonzero multiple of the same modulus.
        negative = -5 * pow(7, -1, modulus) % modulus
        ac, bc = positive_pair(negative, modulus)
        check(ac > 0 and bc >= 0, "negative rational control signs")
        check((7 * bc + 5 * ac) % modulus == 0, "negative rational control congruence")
        check(7 * bc + 5 * ac >= modulus, "negative rational nonzero obstruction")
        control_height = max(ac, bc).bit_length()
        check(bits - control_height < 4, "negative rational surplus stays bounded")
        check(bits - control_height == 3, "retained negative-control height")
        rows.append(
            {
                "bits": bits,
                "height_bits": height,
                "margin": bits - height,
                "negative_control_margin": bits - control_height,
                "finite_original_rank_bits": original_rank.bit_length(),
            }
        )
    return rows

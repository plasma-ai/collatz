"""Exact finite futures without constructing the family integer."""

from .core import need


def future_mod(a, bits=128):
    """Exact completed future until exit, or None at the precision limit."""
    modulus = 1 << (bits + 1)
    num = 7 * (pow(3, 3 * a + 2, modulus) - 1) % modulus
    need(num % 2 == 0, "even numerator")
    z = (num // 2) * pow(11, -1, 1 << bits) % (1 << bits)
    return future_residue(z, bits)


def future_residue(z, bits):
    time = 0
    word = []
    while bits >= 4:
        d = (z & -z).bit_length() - 1 if z else bits
        if d not in (2, 3):
            return {
                "time": time,
                "word": word,
                "exit_depth": d,
                "initial_in_D": bool(word),
            }
        if bits < d + 5:
            return None
        y = (3**d * z + (1 << d)) >> (d + 1)
        bits -= d + 1
        y %= 1 << bits
        e = (y & -y).bit_length() - 1 if y else bits
        if e not in (2, 3):
            return {"time": time, "word": word, "exit_depth": e, "initial_in_D": True}
        time += d + 1
        word.append(d)
        z = y
    return None

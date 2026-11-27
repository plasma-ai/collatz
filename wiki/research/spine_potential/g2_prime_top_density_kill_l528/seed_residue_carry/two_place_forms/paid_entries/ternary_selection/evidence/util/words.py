"""Exact deterministic checks for the stated ordinary-word domains."""

from .checks import require


def affine(tape, a=3, b=1):
    o = c = 0
    for t, bit in enumerate(tape):
        if int(bit):
            c = a * c + b * 2**t
            o += 1
    return (o, c)


def actual(n, length, a=3, b=1):
    bits = []
    for _ in range(length):
        bit = n % 2
        bits.append(str(bit))
        n = (a * n + b) // 2 if bit else n // 2
    return ("".join(bits), n)


def admissible(tape):
    o = 0
    for t, bit in enumerate(tape, 1):
        o += int(bit)
        if 3**o <= 2**t:
            return False
    return True


def witness(x, cap, o, length):
    """One paid inverse into x modulo 3**cap, or a complete bounded negative.

    Exact representative x may be used too. No lookup tables or float bounds.
    Stored path lists reverse accelerated exponents.
    """
    p3 = [3**j for j in range(cap + 1)]
    mod = p3[cap]
    stack = [(x % mod, 0, 0, ())]
    nodes = 0
    while stack:
        z, k, dsum, path = stack.pop()
        nodes += 1
        if p3[k] << length > 3**o << dsum:
            return dict(odd=k, steps=dsum, reverse_exponents=path, nodes=nodes)
        rem = cap - k
        if rem == 0 or z % 3 == 0:
            continue
        if p3[cap] << length <= 3**o << dsum + rem:
            continue
        d = 1 if z % 3 == 2 else 2
        while p3[cap] << length > 3**o << dsum + d + rem - 1:
            y = ((z << d) - 1) // 3
            require(((z << d) - 1) % 3 == 0, "((z << d) - 1) % 3 == 0")
            stack.append((y % p3[rem - 1], k + 1, dsum + d, path + (d,)))
            d += 2
    return None


def zero_witness(tape, excess):
    o, c = affine(tape)
    cap = o + excess
    mod = 3**cap
    x = c * pow(2 ** len(tape), -1, mod) % mod
    return witness(x, cap, o, len(tape))


def word_from_reverse(exponents):
    return "".join(("1" + "0" * (d - 1) for d in reversed(exponents)))

"""Independent source residues from every literal shortcut letter."""


def require(condition, text):
    if not condition:
        raise RuntimeError(text)


def literal_source(bits):
    modulus = 1 << bits
    A, C, t = 1, 0, 0

    def apply(word):
        nonlocal A, C, t
        for bit in word:
            if bit == "1":
                C = (3 * C + (1 << t)) % modulus
                A = 3 * A % modulus
            t += 1

    apply("1110")
    i = 0
    while t < bits:
        apply("1" * (7 + 5 * i + i.bit_count() % 2) + "0" + "11010" * (5 + i))
        i += 1
    return -C * pow(A, -1, modulus) % modulus


def evaluate(c, x, mod):
    value = 0
    for a in reversed(c):
        value = (value * x + a) % mod
    return value

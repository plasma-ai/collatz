"""Exact first tests of the small-offset and digit-lift suppliers."""
K = 1551848006402113504948370330097145984603738386486617026684794267558205
A, B = (3 ** 266, 2 ** 422)

def data(word, a=A, b=B):
    p = q = 1
    s = 0
    for x in word:
        ax, bx = (a * 3 ** x, b * 2 ** x)
        p, q, s = (ax * p, bx * q, ax * s + bx * q)
    return (p, q, s)

def twoclass(word, k=K, a=A, b=B):
    e0 = b.bit_length() - 1
    e = e0 + word[-1] + 1
    z = 1 << e - 1
    for x in reversed(word[:-1]):
        z = (z - k) * pow(a * 3 ** x, -1, 1 << e) % (1 << e) << e0 + x
        e += e0 + x
    return (z, e)

"""Word numerators and incoming normalized residue representatives."""


def N(word):
    num, total = 0, 0
    for exponent in word:
        num = 3 * num + 2**total
        total += exponent
    return num


def crt(r243, r13):
    return r243 + 243 * ((r13 - r243) * pow(243, -1, 13) % 13)


zstar = {'P': crt(0, 10), 'Q': crt(pow(2048, -1, 243), 10)}

"""Finite local terminal identities; no earlier original-source provenance is inferred."""

from .common import native, require


def v3(x):
    if not x:
        raise ValueError('finite v3 requires a nonzero input')
    x, out = abs(x), 0
    while x % 3 == 0:
        x //= 3
        out += 1
    return out


def dlog2_mod3(target, precision):
    modulus, order = 3**precision, 2 * 3**(precision - 1)
    x = 0 if target % 3 == 1 else 1
    period = 2
    for e in range(2, precision + 1):
        choices = [x + j * period for j in range(3)
                   if pow(2, x + j * period, 3**e) == target % 3**e]
        require(len(choices) == 1, 'unique finite ternary logarithm lift')
        x = choices[0]
        period *= 3
    require(0 <= x < order and pow(2, x, modulus) == target % modulus,
            'exact finite ternary logarithm')
    return x


def backward_checks():
    precision, total, max_chain = 40, 0, 0
    for s in range(2, 7):
        D = 7 * 3**s - 2**(s + 4)
        modulus = 3**(precision - 1)
        mu = (dlog2_mod3(D, precision) - s - 4) % modulus
        require(v3(mu) == s - 1, 'terminal logarithmic-center valuation')
        count, m = 0, 3**(s - 1)
        while count < 40:
            if m % 2 and v3(m) == s - 1:
                w = (2**m + 1) // 3**(s - 1)
                k = 2**s * w - 1
                require(3**(s - 1) * w == 2**m + 1 and v3(w) == 1,
                        'integer local terminal parameter')
                if k % 9 == 2:
                    z = 2 * 3**((m + 1) // 2) + 2
                    require(native(k, 'O' * s + 'EO' * ((m - 1) // 2)) == z,
                            'literal local source terminal')
                    require(native(3 * k - 1, 'EE' + 'O' * (s - 2) + 'E' * (m - 1)) == 2,
                            'literal local head terminal')
                    S = v3(16 * k - 5) - 1
                    residue = (m - mu) % modulus
                    require(residue != 0 and S == v3(residue) - (s - 1),
                            'local valuation identity below its exact finite precision')
                    require(16 * k - 5 == (2**(m + s + 4) - D) // 3**(s - 1),
                            'exact integer predecessor numerator')
                    cur, chain = k, 0
                    while chain < 200:
                        S = v3(16 * cur - 5) - 1
                        if S < 2:
                            break
                        w0 = (16 * cur - 5) // 3**S
                        prev = 2**S * w0 - 1
                        if prev % 9 != 2:
                            break
                        require(native(prev, 'O' * S + 'EOEE') == 3 * cur - 1,
                                'actual backward-return source word')
                        require(native(3 * prev - 1, 'EE' + 'O' * (S - 2) + 'EEEO') == cur,
                                'actual backward-return companion word')
                        require(z < prev, 'tested preceding local parameter is paid')
                        cur, chain = prev, chain + 1
                    require(chain < 200, 'finite local backward-chain cap')
                    max_chain = max(max_chain, chain)
                    count += 1
                    total += 1
            m += 2 * 3**(s - 1)
    require(total == 200 and max_chain == 2, 'declared local terminal domain')
    require(native(11, 'OOEO') == 20 and native(32, 'EEEE') == 2,
            'a local terminal need not pay its own source parameter')
    return {'local_terminals': total, 'maximum_tested_return_chain': max_chain}

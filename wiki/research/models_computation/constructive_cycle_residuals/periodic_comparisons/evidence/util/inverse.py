"""Exact reduced comparison catalogue, including all-zero tails; no universal successful cap is claimed."""
from .checks import word_data, pattern_data, v2, check_certificate

def need(condition, message):
    if not condition:
        raise ValueError(message)

def decode(n, k, r, powers):
    if r < 0 or not 0 <= k <= n:
        return None
    minimum = powers[k] - 2 ** k
    if not minimum <= r <= minimum * 2 ** (n - k):
        return None
    bits = []
    for t in range(n):
        bit = r & 1
        bits.append(str(bit))
        if bit:
            if k == 0:
                return None
            r -= powers[k - 1]
            k -= 1
            if r < 0:
                return None
        r //= 2
        if k > n - t - 1:
            return None
    return ''.join(bits) if r == k == 0 else None

def candidates(word, n, powers):
    d, rho = word_data(word)
    period = sum(word)
    inverse_two = [pow(2 ** c, -1, d) for c in range(period)]
    for rot, source_rho in enumerate(rho):
        for k in range(0, n + 1):
            du = 2 ** n - powers[k]
            numerator = du * source_rho
            for c, inv in enumerate(inverse_two):
                residue = numerator * inv % d
                if not residue:
                    continue
                q = residue if residue % 2 else residue - d
                need(q % 2 and 0 < abs(q) < d, 'q % 2 and 0 < abs(q) < d')
                need((numerator - 2 ** c * q) % d == 0, '(numerator - 2 ** c * q) % d == 0')
                r = (numerator - 2 ** c * q) // d
                bits = decode(n, k, r, powers)
                if bits is None:
                    continue
                need(pattern_data(bits) == (du, r), 'pattern_data(bits) == (du, r)')
                need(v2(du * source_rho - d * r) == c, 'v2(du * source_rho - d * r) == c')
                yield dict(n=n, k=k, c=c, q=q, rot=rot, bits=bits)
        if n < period:
            seq = ''.join(('1' + '0' * (e - 1) for e in word[rot:] + word[:rot]))
            bits = seq[:n]
            du, r = pattern_data(bits)
            numerator = du * source_rho - d * r
            if numerator:
                c = v2(numerator)
                q = numerator // 2 ** c
                if c >= period and abs(q) < d:
                    yield dict(n=n, k=bits.count('1'), c=c, q=q, rot=rot, bits=bits)

def selftest():
    powers = [3 ** k for k in range(14)]
    for n in range(1, 13):
        for mask in range(2 ** n):
            bits = ''.join((str(mask >> j & 1) for j in range(n)))
            _, r = pattern_data(bits)
            need(decode(n, bits.count('1'), r, powers) == bits, "decode(n, bits.count('1'), r, powers) == bits")
    word = [1, 1, 1, 2, 3]
    hit = next(candidates(word, 33, [3 ** k for k in range(34)]))
    need(hit['bits'] == '111001100100110101110110011010111', "hit['bits'] == '111001100100110101110110011010111'")
    need(hit['q'] == -3 and hit['c'] == 3, "hit['q'] == -3 and hit['c'] == 3")
    need(3 ** 6 - 2 ** 6 <= 5152 <= 2 ** 4 * (3 ** 6 - 2 ** 6), '3 ** 6 - 2 ** 6 <= 5152 <= 2 ** 4 * (3 ** 6 - 2 ** 6)')
    need((2 ** 10 - 3 ** 6) * 227 - 13 * 5152 == -11, '(2 ** 10 - 3 ** 6) * 227 - 13 * 5152 == -11')
    need(decode(10, 6, 5152, powers) is None, 'decode(10, 6, 5152, powers) is None')
    for word in [[1, 1, 1, 2, 3], [1, 1, 1, 3, 2], [1, 1, 3], [1, 2, 2], [2], [1, 1, 1, 1, 7]]:
        d, rho = word_data(word)
        for n in range(1, 13):
            expected = set()
            for mask in range(0, 2 ** n):
                bits = ''.join((str(mask >> j & 1) for j in range(n)))
                du, r = pattern_data(bits)
                for rot, rr in enumerate(rho):
                    numerator = du * rr - d * r
                    if not numerator:
                        continue
                    c = v2(numerator)
                    if (c < sum(word) or n < sum(word)) and abs(numerator // 2 ** c) < d:
                        expected.add((rot, bits, c))
            got = {(h['rot'], h['bits'], h['c']) for h in candidates(word, n, powers)}
            need(got == expected, 'got == expected')
    for n in range(1, 8):
        images = {(bits.count('1'), pattern_data(bits)[1]) for mask in range(2 ** n) for bits in [''.join((str(mask >> j & 1) for j in range(n)))]}
        for k in range(n + 1):
            bound = 2 ** (n - k) * (3 ** k - 2 ** k)
            for r in range(bound + 1):
                need((decode(n, k, r, powers) is not None) == ((k, r) in images), '(decode(n, k, r, powers) is not None) == ((k, r) in images)')

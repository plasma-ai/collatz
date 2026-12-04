"""Full-denominator root and failed pair-partition tests for L10127.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite check, in a few seconds.
Integer/Fraction arithmetic is exact. Infinite assertions have written proofs.
Required inputs resolve relative to this file; no output file is written.
"""

from tools import Checker, evidence_parser

evidence_parser('Full-denominator root and failed pair-partition tests for L10127.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from math import gcd
A, B = (3 ** 266, 2 ** 422)
K = 1551848006402113504948370330097145984603738386486617026684794267558205

def bezout(a, b):
    old_r, r, old_u, u, old_v, v = (a, b, 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_u, u = (u, old_u - q * u)
        old_v, v = (v, old_v - q * v)
    require(old_r == 1, 'old_r == 1')
    return (old_u, old_v)

def word_data(bits):
    word = tuple(map(int, bits))
    m, n, count = (len(word), sum(word), 0)
    coefficients, heights = ([], [])
    for j in range(m):
        if j:
            count += word[-j]
        coefficients.append(2 ** (n - count) * 3 ** count)
        heights.append(m * count - n * j)
    p = sum((c * A ** j * B ** (m - 1 - j) for j, c in enumerate(coefficients)))
    d = B ** m * 2 ** n - A ** m * 3 ** n
    require(d > 0, 'd > 0')
    return (word, p, d, heights)
rows = []
for bits in ('00011', '0011011', '0' * 21 + '11'):
    word, p, d, heights = word_data(bits)
    m, n = (len(word), sum(word))
    require(gcd(m, n) == 1, 'gcd(m, n) == 1')
    u, v = bezout(m, n)
    x, y = (A * pow(B, -1, d) % d, 3 * pow(2, -1, d) % d)
    t = pow(y, u, d) * pow(x, -v, d) % d
    require(pow(t, m, d) == y and pow(t, -n, d) == x, 'pow(t, m, d) == y and pow(t, -n, d) == x')
    require(pow(t, 266 * m + n, d) == pow(2, 156, d), 'pow(t, 266*m+n, d) == pow(2, 156, d)')
    require(pow(t, 422 * m + n, d) == pow(3, 156, d), 'pow(t, 422*m+n, d) == pow(3, 156, d)')
    shift = min(heights)
    weighted = [pow(t, h - shift, d) for h in heights]
    total = sum(weighted) % d
    actual_gcd = gcd(d, p)
    require(gcd(d, total) == actual_gcd, 'gcd(d, total) == actual_gcd')
    require(gcd(d, K * total) == gcd(d, K * p), 'gcd(d, K*total) == gcd(d, K*p)')
    beta = tuple(reversed(word))
    zero_sum = sum((z for z, bit in zip(weighted, beta) if bit == 0)) % d
    one_sum = sum((z for z, bit in zip(weighted, beta) if bit == 1)) % d
    require(gcd(d, gcd(zero_sum, one_sum)) == actual_gcd, 'gcd(d, gcd(zero_sum, one_sum)) == actual_gcd')
    pair_sums = {}
    for j, value in enumerate(weighted):
        pair = str(beta[j]) + str(beta[(j + 1) % m])
        pair_sums[pair] = (pair_sums.get(pair, 0) + value) % actual_gcd
    require(actual_gcd > 1, 'actual_gcd > 1')
    require(pair_sums['11'] != 0 if '11' in pair_sums else True, 'pair_sums["11"] != 0 if "11" in pair_sums else True')
    rows.append({'m': m, 'n': n, 'raw_gcd': str(actual_gcd), 'selected_t_mod_raw_gcd': str(t % actual_gcd), 'one_letter_partition_sums_mod_gcd': [zero_sum % actual_gcd, one_sum % actual_gcd], 'two_letter_partition_sums_mod_gcd': pair_sums})
require([row['raw_gcd'] for row in rows] == ['7', '7', '49'], '[row["raw_gcd"] for row in rows] == ["7", "7", "49"]')
require(rows[0]['two_letter_partition_sums_mod_gcd']['11'] == 1, 'rows[0]["two_letter_partition_sums_mod_gcd"]["11"] == 1')
raise SystemExit(CHECKER.finish())

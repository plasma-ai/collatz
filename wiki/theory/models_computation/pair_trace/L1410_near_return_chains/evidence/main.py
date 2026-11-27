"""Exact finite certificates for L1410's near-return chains.

Checks the specified positive witnesses, not the infinite theorem.
All inputs are below; no files, floating logarithms or external data.
Uses Python integers and the repository Checker. Expected runtime: a few
seconds. From the repository root, run this file with uv run --no-sync python.
"""

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def valuation(x, prime):
    if x <= 0:
        raise ValueError("valuation requires a positive integer")
    count = 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def near_word(length):
    counts = [0]
    odd_count, power, two = 0, 1, 1
    for j in range(1, length + 1):
        two *= 2
        if power < two:
            odd_count += 1
            power *= 3
        counts.append(odd_count)
    counts[-1] -= 1
    return [counts[j + 1] - counts[j] for j in range(length)], counts


def realize(word):
    """Residue mod 2**len(word) following word, with its odd count and intercept.

    The final affine numerator determines the unique residue; the trajectory
    checks below verify the resulting prescribed prefixes directly.
    """
    intercept = odd_count = 0
    power, two = 1, 1
    for j, bit in enumerate(word):
        if bit:
            intercept = 3 * intercept + two
            power *= 3
            odd_count += 1
        two *= 2
    residue = -intercept * pow(power, -1, two) % two
    return residue, odd_count, intercept


def modular_chain(length, modulus, check):
    """Construct and verify the fixed-modulus extension, with exact endpoints."""
    binary_depth = ternary_depth = 0
    q = modulus
    while q % 2 == 0:
        binary_depth += 1
        q //= 2
    while q % 3 == 0:
        ternary_depth += 1
        q //= 3
    word, counts = near_word(length)
    _, odds, intercept = realize(word)
    power, two = 3**odds, 2**length
    used = 1
    if q > 1:
        aa, cc = 1, 0
        a = power * pow(two, -1, q) % q
        c = intercept * pow(two, -1, q) % q
        for used in range(1, q*q+1):
            aa, cc = a*aa % q, (a*cc+c) % q
            if (aa, cc) == (1, 0):
                break
        else:
            raise ValueError("affine period not found")
    check.check(f"modular chain parameters {length} {modulus}",
                max(used, binary_depth) <= length and odds == counts[-1])
    blocks = used+1
    dk, pk = two**blocks, power**blocks
    bk = intercept*(dk-pk)//(two-power)
    residue = -bk * pow(pk, -1, dk) % dk
    ternary = 3**max(ternary_depth, 1)
    fixed = intercept * pow(two-power, -1, ternary) % ternary
    j = (fixed-residue) * pow(dk, -1, ternary) % ternary
    j = j or ternary
    m = residue + dk*j
    y = m
    for block in range(used):
        start = y
        for t, bit in enumerate(word):
            check.check(f"modular prefix {length} {modulus} {block} {t}",
                        y % 2 == bit and (t == 0 or y > start))
            y = step(y)
        check.check(f"modular first descent {length} {modulus} {block}",
                    y < start and y*two > power*start)
    check.check(f"modular endpoint data {length} {modulus}",
                dk <= m < (ternary+1)*dk and (m-y) % modulus == 0
                and (m-y) % two == 0
                and (valuation(m+1,2), valuation(m+1,3),
                     valuation(y+1,2), valuation(y+1,3)) == (2,0,2,0))
    print("fixed modulus", modulus, "L", length, "k", used,
          "bits(m)", m.bit_length())


def chain(length, odds, blocks, used, check):
    label = f"L={length} K={blocks} k={used}"
    word, counts = near_word(length)
    check.check(f"word shape {label}",
                word[:3] == [1, 1, 0] and word[-2:] == [1, 0]
                and set(word) <= {0, 1} and counts[-1] == odds)
    check.check(f"expanding proper prefixes {label}",
                all(3**counts[j] > 2**j for j in range(1, length)))
    _, block_odds, intercept = realize(word)
    check.check(f"block intercept bound {label}",
                block_odds == odds and 3 * intercept <= length * 3**odds)
    residue, _, _ = realize(word * blocks)
    check.check(f"block residue nests {label}",
                residue % 2**length == realize(word)[0])
    for j in (1, 2):
        m = residue + 2**(blocks * length) * j
        if (m + 1) % 3:
            break
    check.check(f"size window {label}",
                2**(blocks * length) <= m < 3 * 2**(blocks * length))
    threshold = intercept // (2**length - 3**odds) + 1
    y = m
    for i in range(used):
        check.check(f"above threshold {label} {i}", y >= threshold)
        x = y
        for j, bit in enumerate(word):
            check.check(f"prefix {label} {i} {j}",
                        x % 2 == bit and (x == y if j == 0 else x > y))
            x = step(x)
        check.check(f"first descent and contraction {label} {i}",
                    x < y and x * 2**length > 3**odds * y)
        y = x
    check.check(f"endpoint valuation pairs {label}",
                (valuation(m + 1, 2), valuation(m + 1, 3),
                 valuation(y + 1, 2), valuation(y + 1, 3)) == (2, 0, 2, 0))
    check.check(f"low-bit agreement {label}",
                (m - y) % 2**((blocks - used) * length) == 0)
    print(label, "odds", odds, "total centered count", used * (2 * odds - length), "/ 2",
          "bits(m)", m.bit_length(), "v2(m-y)", valuation(m - y, 2))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    brackets = ((5, 8, 7, 11), (41, 65, 53, 84),
                (306, 485, 359, 569), (15601, 24727, 16266, 25781))
    for a, b, c, d in brackets:
        check.check(f"one-sided rational certificate {b}",
                    b * c - a * d == 1 and d > b
                    and 3**a < 2**b and 3**c > 2**d)
    for length, odds, blocks, used in ((8, 5, 2, 1), (8, 5, 3, 2), (8, 5, 9, 8),
                                       (65, 41, 2, 1), (65, 41, 4, 2),
                                       (65, 41, 8, 4), (485, 306, 2, 1),
                                       (485, 306, 6, 3), (24727, 15601, 2, 1)):
        chain(length, odds, blocks, used, check)
    for length, modulus in ((8,24), (65,5), (65,7), (65,27), (65,80),
                            (485,25), (485,35), (485,81), (24727,72)):
        modular_chain(length, modulus, check)
    print("Finite exact witnesses passed; the infinite conclusion uses the written proof.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())

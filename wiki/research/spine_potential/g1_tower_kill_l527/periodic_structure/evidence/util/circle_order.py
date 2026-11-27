"""Test the integer dyadic-circle ordering lemma and its rational boundary."""

from fractions import Fraction
from math import gcd
from random import Random


from checks import check


def level(m, low):
    j = 0
    while m >= (low << (j + 1)):
        j += 1
    return j


def order_test(banks, q, sign):
    low = min(banks)
    lifts = sorted((Fraction(m, 1 << level(m, low)), level(m, low), m) for m in banks)
    max_level = max(row[1] for row in lifts)
    needed = 1 << (max_level + (sign == -1))
    check(needed <= q, "Outside the ordering hypothesis")
    images = [q * x + Fraction(sign, 1 << j) for x, j, _ in lifts]
    check(all(images[i] < images[i + 1] for i in range(len(images) - 1)), "Reversed lift")
    check(images[-1] < 2 * images[0], "Lost the cyclic boundary order")


rng = Random(3789)
for _ in range(1500):
    q = rng.choice((3, 5, 9, 27, 81, 243))
    sign = rng.choice((-1, 1))
    max_l = q.bit_length() - 1 - (sign == -1)
    m = rng.randrange(1, 300) * 2 + 1
    hi = (m << (max_l + 1)) - 1
    banks = sorted(set([m] + [rng.randrange(m // 2, hi // 2 + 1) * 2 + 1 for _ in range(35)]))
    banks = [v for v in banks if v <= hi]
    order_test(banks, q, sign)

# A rational, primitive, natural-unit cycle with gcd(total,period)>1 and
# every bank above one, inside the native dyadic-circle range threshold.
q, t, n = 9, 22, 70
a = [(n * i + t - 1) // t for i in range(t + 1)]
a[1] += 1
w = [a[i + 1] - a[i] for i in range(t)]
s = sum(q ** (t - 1 - i) * (1 << a[i]) for i in range(t))
delta = (1 << n) - q ** t
bank = Fraction(s, delta)
banks = []
for k in w:
    banks.append(bank)
    v = q * bank + 1
    check((v.numerator & -v.numerator).bit_length() - 1 == k, "Rational valuation")
    bank = v / (1 << k)
    check(gcd(bank.numerator * bank.denominator, 2 * q) == 1, "Rational unit")
check(bank == banks[0] and len(set(banks)) == t, "Not a primitive rational cycle")
check(min(banks) > 1 and max(banks) / min(banks) < 4, "Lost rational boundary fixture")
check(gcd(n, t) == 2 and banks[0].denominator > 1, "Not a rational boundary case")
print({"integer_order_cases": 1500, "rational_boundary": {
    "Q": q, "N": n, "t": t, "word": w, "denominator": banks[0].denominator,
    "minimum": str(min(banks)), "ratio": str(max(banks) / min(banks))}}, flush=True)

# Independently exhaust the decoder at short clocks by listing every prefix
# choice. Importing definitions deliberately excludes the script's main run.
import ast
import itertools
from pathlib import Path

path = Path(__file__).with_name("prefix_strips.py")
tree = ast.parse(path.read_text())
definitions = ast.Module(body=[node for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))], type_ignores=[])
namespace = {}
exec(compile(definitions, str(path), "exec"), namespace)
decode_case = namespace["decode_case"]
tested = 0
for q, sign in ((3, 1), (3, -1), (5, 1), (9, 1), (9, -1)):
    for t in range(1, 7):
        n = q ** t
        n = n.bit_length() - (sign == -1)
        k = n // t
        for b in range(min(k - 1, 3) + 1):
            h = k - b
            a = [(n * i + t - 1) // t for i in range(t + 1)]
            d = abs((1 << n) - q ** t)
            expected = set()
            for interior in itertools.product(range(b + 1), repeat=t - 1):
                e = (0,) + interior + (0,)
                z = tuple(a[i + 1] + e[i + 1] - a[i] - e[i] for i in range(t))
                sw = sum(q ** (t - 1 - i) * (1 << (a[i] + e[i])) for i in range(t))
                if sw % d == 0:
                    expected.add((sw // d, z))
            actual = decode_case(q, sign, n, t, h)
            check("skipped" not in actual, "Small decoder test skipped")
            got = {(row["source"], tuple(row["word"])) for row in actual["solutions"]}
            check(got == expected, "Decoder disagrees with direct enumeration")
            tested += 1
print({"independent_short_decoder_cases": tested, "all_exact_checks_passed": True}, flush=True)

check(tested == 64, "Complete short decoder domain")

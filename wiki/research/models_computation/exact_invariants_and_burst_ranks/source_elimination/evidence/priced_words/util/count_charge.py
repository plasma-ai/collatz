"""Finite native certificates for equal-count edits and their unbalanced repair.

Every check is explicit, so running under Python -O does not disable it.
This certifies a counterexample to a rewrite architecture, not to Collatz.
"""
import json
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'


CHECK_COUNT = 0


def need(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def orbit(n):
    values = [n]
    word = []
    seen = set()
    while n != 1:
        need(n not in seen, "finite native certificate reaches 1")
        seen.add(n)
        bit = n & 1
        word.append(bit)
        n = (3 * n + 1) // 2 if bit else n // 2
        values.append(n)
    return values, word


def follow(n, word):
    for bit in word:
        need(n % 2 == bit, "literal parity in the specified cylinder")
        n = (3 * n + 1) // 2 if bit else n // 2
    return n


certificates = []
for n in range(1, 28):
    values, word = orbit(n)
    tau, omega = len(word), sum(word)
    certificates.append(dict(n=n, tau=tau, omega=omega,
                             phi=2 * omega - tau, values=values,
                             word="".join(map(str, word))))
need(certificates[-1]["phi"] == 12, "source 27 has charge 12")
need(max(row["phi"] for row in certificates[:-1]) == 0,
     "every smaller positive integer has charge at most zero")
small_values = {x for row in certificates[:-1] for x in row["values"]}
first_meeting = next((i, x) for i, x in enumerate(certificates[-1]["values"])
                     if x in small_values)
need(first_meeting == (59, 23), "all smaller positive donors first meet at source clock59")

# The phi invariant is unchanged by padding a first-hit word with the
# native terminal cycle 1 -> 2 -> 1 (two letters, one odd letter).
for row in certificates:
    for laps in range(6):
        need(2 * (row["omega"] + laps) - (row["tau"] + 2 * laps)
             == row["phi"], "terminal-cycle padding preserves charge")

# A genuinely unbalanced native repair at the first hard input.
# 27 reaches 23 after 59 steps and 37 odd steps; 15 reaches 23 in one O.
source_word = [int(bit) for bit in certificates[-1]["word"][:59]]
need(len(source_word) == 59 and sum(source_word) == 37,
     "unbalanced source counts")
need(follow(27, source_word) == 23 and follow(15, [1]) == 23,
     "literal R28/Q16 common future")
carry = 0
for j, bit in enumerate(source_word):
    if bit:
        carry = 3 * carry + 2 ** j
need(3 ** 37 * 27 + carry == 23 * 2 ** 59,
     "complete source affine coefficient and carry")
constant = (carry - 2 ** 58) // 3
need(3 * constant == carry - 2 ** 58, "full divisor in the donor carry")
need(Fraction(3 ** 36, 2 ** 58) < 1, "unbalanced donor slope pays")
need(Fraction(3 ** 36 * 27 + constant, 2 ** 58) == 15,
     "unbalanced affine donor")

# This is an infinite conditional cylinder: the source's 59-bit prefix
# is fixed by n=27 mod2^59. It is canonical precisely when k!=1 mod3.
# No convergence assumption for other sources is used.
native_examples = []
for k in [0, 2, 3, 5, 8, 23, 100, 10 ** 9 + 1]:
    if k % 3 == 1:
        continue
    n = 27 + 2 ** 59 * k
    m = 15 + 2 * 3 ** 36 * k
    need((n + 1) % 2 == 0 and (n + 1) % 3 != 0,
         "original canonical rank")
    need((m + 1) % 2 == 0 and (m + 1) % 3 != 0 and 0 < m < n,
         "cheaper canonical donor")
    need(follow(n, source_word) == follow(m, [1]),
         "both literal clocks on the whole native cylinder")
    native_examples.append(dict(k=k, source=str(n), donor=str(m)))

# The numerical invariant underlying the architecture obstruction:
# d = donor length minus source length; e = donor odds minus source odds.
# The repair has (d,e)=(-58,-36), slope<1 and d-2e=14>0.
need(-58 - 2 * (-36) == 14, "required charge difference at R28/Q16")
need(certificates[26]["phi"] - certificates[14]["phi"] == 14,
     "finite charge agrees with the unequal-clock certificate")
need(2 ** 12 * 3 ** 28 > 4 ** 28 and 2 ** 12 * 3 ** 29 < 4 ** 29,
     "an asymptotically paid R28 edit must delete at least29 odd letters")
for e in range(101):
    for d in range(2 * e + 1):
        if 2 ** d <= 3 ** e:
            need(d - 2 * e <= 0, "paid nonnegative odd insertion has wrong charge")

# The new guarded family misses the specified ordinary original and its distinguished
# exit uniformly. Only modular values are needed; the huge integer is not built.
D, C0, N0 = 3 ** 23, 452462283127, 181549864782
modulus = 2 ** 59
original_residue = (-C0 * pow(D, -1, modulus)) % modulus
need(original_residue != 27, "59-bit unbalanced guard misses the huge original")
need(original_residue % 64 != 27 % 64, "first mismatch already lies in six source bits")
need((pow(3, 2, 8) - 10) % 8 != 27 % 8,
     "even-A distinguished exit also misses the guard")

control_cycles = []
for a, b, seed in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
    x, values, bits = seed, [], []
    while not values or x != seed:
        need(x not in values, "specified native control returns to its seed")
        values.append(x)
        bits.append(x & 1)
        x = (a * x + b) // 2 if x & 1 else x // 2
    charge = 2 * sum(bits) - len(bits)
    need(charge != 0, "these control cycles have no zero-charge terminal padding")
    control_cycles.append(dict(a=a, b=b, values=values, charge=charge))

out = dict(certificates=certificates,
           source_word="".join(map(str, source_word)),
           source_counts=[59, 37], donor_counts=[1, 1],
           donor_slope=str(Fraction(3 ** 36, 2 ** 58)),
           donor_constant_numerator=str(constant),
           native_examples=native_examples,
           first_smaller_meeting=list(first_meeting),
           original_mod_2_59=original_residue,
           control_cycles=control_cycles,
           scope="Equal-length/equal-odd edits fail at R28; an unbalanced guarded family pays.")
(OUT / "count_charge.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({k: v for k, v in out.items() if k != "certificates"}, indent=2))
print("27 complete finite trajectories; terminal charge; native unbalanced cylinder: passed")

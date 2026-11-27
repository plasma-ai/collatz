"""Exact first tests for the continuation, comparison and base-72 attacks.

No infinite native orbit, coverage theorem, or independent verification is
claimed. All computations are small; run time is a few seconds.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from .check_support import output_path
import json


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def native(source, cap=100):
    states, digits = [source], []
    while len(digits) < cap and states[-1] % 8 in (0, 7):
        digit = (-states[-1]) % 8
        value = (9 * states[-1] + digit) // 8
        need(8 * value == 9 * states[-1] + digit, "native guard")
        digits.append(digit)
        states.append(value)
    return states, digits


def digit_map(value):
    need(value >= 0, "nonnegative finite base-72 configuration")
    out, position = {}, 0
    while value:
        value, digit = divmod(value, 72)
        if digit:
            out[position] = digit
        position += 1
    return out


def value_of(config):
    return sum((Fraction(72) ** i) * digit for i, digit in config.items())


def times_nine(config):
    if not config:
        return {}
    out = {}
    for i in range(min(config), max(config) + 2):
        digit = 9 * (config.get(i, 0) % 8) + config.get(i - 1, 0) // 8
        need(0 <= digit < 72, "local digit range")
        if digit:
            out[i] = digit
    return out


def times_ratio(config):
    return {i - 1: d for i, d in times_nine(times_nine(config)).items()}


def boundary_update(config, digit):
    out = times_ratio(config)
    position, carry = -1, 9 * digit  # e/8 = 9e/72
    while carry:
        carry, d = divmod(out.get(position, 0) + carry, 72)
        if d:
            out[position] = d
        else:
            out.pop(position, None)
        position += 1
    return out


def cellular_first_test():
    checks = 0
    for source in range(7201):
        initial = digit_map(source)
        need(value_of(times_nine(initial)) == 9 * source, "multiplication by 9")
        pure = times_ratio(initial)
        need(value_of(pure) == Fraction(9 * source, 8), "multiplication by 9/8")
        for e in (0, 1):
            updated = boundary_update(initial, e)
            expected = Fraction(9 * source + e, 8)
            need(value_of(updated) == expected, "boundary injection")
            integral = not any(i < 0 for i in updated)
            need(integral == (source % 8 + e in (0, 8)), "native boundary is exact")
            if integral:
                need(updated == digit_map(int(expected)), "canonical integer row")
            checks += 1
    # Pure multiplication develops a fractional front from a positive finite seed.
    pure = digit_map(1)
    for t in range(1, 41):
        pure = times_ratio(pure)
        need(value_of(pure) == Fraction(9, 8) ** t, "pure CA iterate")
        need(min(pure) == -t, "pure multiplication left front")
    # Every valid binary native row still has zero tails. This supplies no
    # uniform finite width and no temporal-periodicity conclusion.
    for source in (56, 1927, 9664, 4374016, 434769975929407):
        states, digits = native(source)
        row = digit_map(source)
        for e, target in zip(digits, states[1:]):
            row = boundary_update(row, e)
            need(row == digit_map(target), "full native CA path")
    rotations = []
    for t in (2, 6, 10, 14):
        block = 72**t
        need(block % 17 == 16, "rotation parameter")
        a, b = (8 * block - 9) // 17, (9 * block - 8) // 17
        need(0 < a < block and 0 < b < block, "two base blocks")
        source, target = block * a + b, block * b + a
        need(9 * source == 8 * target, "native rotated edge")
        need(source % 8 == 0, "input native guard")
        left = [digit_map(source).get(i, 0) for i in range(2 * t)]
        right = [digit_map(target).get(i, 0) for i in range(2 * t)]
        need(right == left[t:] + left[:t], "exact digit rotation")
        need(Counter(left) == Counter(right), "all additive scores unchanged")
        rotations.append(dict(t=t, source=source, target=target, digits_lsd=left))
    return dict(boundary_checks=checks, pure_steps=40, rotations=rotations)


def fib_number(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def comparison_languages():
    rows = []
    for shape in ("R", "P", "T"):
        order = 1 if shape == "R" else 2
        for j in (1, 2, 3):
            for n in range(1, 10):
                length = n + order * j
                images = Counter()
                for eta in product((0, 1), repeat=length):
                    if shape == "R":
                        e = tuple(eta[t] + eta[t + j] for t in range(n))
                    elif shape == "P":
                        e = tuple(eta[t] - eta[t + j] + eta[t + 2*j]
                                  for t in range(n))
                    else:
                        e = tuple(eta[t] + eta[t + j] + eta[t + 2*j] - 1
                                  for t in range(n))
                    if all(x in (0, 1) for x in e):
                        images[e] += 1
                expected = 1
                for offset in range(j):
                    chain_length = len(range(offset, length, j))
                    expected *= (fib_number(chain_length + 2) if shape == "R"
                                 else 2 * fib_number(chain_length + 1))
                need(sum(images.values()) == expected, "interleaved Fibonacci count")
                need(max(images.values()) <= 2 ** (order*j), "finite-to-one output map")
                need(len(images) * 2 ** (order*j) >= expected, "image entropy lower bound")
                if j == 1:
                    missing = next((w for w in product((0, 1), repeat=n)
                                    if w not in images), None)
                    if missing is not None and not any(r['shape'] == shape for r in rows):
                        rows.append(dict(shape=shape, first_missing_length=n,
                                         missing_word=''.join(map(str, missing)),
                                         image_count=len(images), preimage_count=expected))
    need(len(rows) == 3, "a proper domain for each shape")
    return rows


def repetition_checks():
    checked = 0
    for source in list(range(1, 4097)) + [9664, 4374016, 434769975929407, 891711488]:
        states, e = native(source)
        for s in range(len(e)):
            for j in range(1, len(e) - s):
                for length in range(1, len(e) - s - j + 1):
                    if e[s:s+length] != e[s+j:s+j+length]:
                        continue
                    difference = states[s+j] - states[s]
                    need(difference > 0 and difference % 8**length == 0,
                         "integer factor-return divisor")
                    need(8**(length+j) <= (9**j - 8**j) * (states[s] + 1),
                         "exact source-priced repetition inequality")
                    checked += 1
    for k in range(1, 13):
        length = 2**k
        tm = [i.bit_count() % 2 for i in range(4 * length)]
        need(tm[:length] == tm[3*length:4*length], "all tested TM prefix returns")
    return dict(native_repeated_factors=checked, thue_morse_powers=list(range(1, 13)))


def ring_correction():
    p = 15
    q = 9**p - 8**p
    factor3, factor5 = 9**3 - 8**3, 9**5 - 8**5
    cyclotomic = q // (factor3 * factor5)
    need(q == cyclotomic * factor3 * factor5 and 1 < cyclotomic < q,
         "primitive cyclotomic quotient omits proper divisor factors")
    need((2**25 - 1) % 31 == 0 and 2**25 - 1 > 31,
         "the prescribed family includes composite periods")
    return dict(period=p, full_cyclic_modulus=q, primitive_cyclotomic_modulus=cyclotomic,
                omitted_factor=factor3*factor5, composite_family_period=2**25-1)


def controls_and_attractor():
    sources_checked = 0
    for source in range(-4096, 4097):
        states, digits = native(source, cap=20)
        partner, other = native(-1-source, cap=20)
        need(other == [1-e for e in digits], 'integer complement digit symmetry')
        need(partner == [-1-g for g in states], 'integer complement state symmetry')
        correction, power = 0, 1
        for t, e in enumerate(digits, 1):
            correction = 9*correction + e*power
            power *= 8
            need((9**t*source + correction) % power == 0, '2-adic cylinder equality')
        sources_checked += 1
    need(native(0, 20)[1] == [0]*20 and native(-1, 20)[1] == [1]*20,
         'fixed integer controls remain')
    for source in (1, 137):
        g = source
        for _ in range(100):
            e = (-g) % 8  # full alphabet, not the binary grammar
            h = (9*g+e)//8
            need(8*h == 9*g+e and h > g, 'full-digit growing ordinary control')
            g = h
    cycles = []
    for multiplier, constant, start in ((3, -1, 1), (3, -1, 5), (3, -1, 17),
                                        (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        g, visited = start, []
        while g not in visited and len(visited) < 100:
            visited.append(g)
            g = g//2 if g % 2 == 0 else (multiplier*g+constant)//2
        need(g == start, 'complete whole-map control cycle')
        cycles.append(dict(multiplier=multiplier, constant=constant, values=visited))
    # An informative qualification is essential: the vacuous factor still
    # gives integer filtered forcing even on a nonnative rational branch.
    digits = [0, 1, 0, 0, 1, 1, 0, 1]
    g, increments = Fraction(1), []
    for e in digits:
        h = (9*g+e)/8
        increments.append(h-g)
        g = h
    need(increments[0].denominator > 1, 'the formal path is not native')
    for t in range(len(digits)-1):
        need(8*increments[t+1]-9*increments[t] == digits[t+1]-digits[t],
             'vacuous 8x-9 filter cannot detect the bad guard')
    return dict(complement_sources=sources_checked, full_digit_sources=[1,137], cycles=cycles)


def main():
    result = dict(cellular=cellular_first_test(), languages=comparison_languages(),
                  repetitions=repetition_checks(), cyclic_ring=ring_correction(),
                  controls=controls_and_attractor())
    destination = output_path(__file__)
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

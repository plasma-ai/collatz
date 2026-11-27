"""Paired rational image descent and an exact failed second-filter witness."""
import json
import random
from fractions import Fraction
from pathlib import Path
from .exact import T, literal_x_chain, filt, FILTER as FILTER
from .exact import carry, bits
HERE = Path(__file__).resolve().parents[1] / 'assets'

def iterate(x, k):
    w = []
    for _ in range(k):
        w.append(x & 1)
        x = T(x)
    return (x, tuple(w))

def source_maps(x, e):
    a = (13 * x - 11 - 4 * e) // 16
    b = (17 * x - 55 - 20 * e) // 32
    if not 16 * a == 13 * x - 11 - 4 * e:
        raise RuntimeError('16 * a == 13 * x - 11 - 4 * e')
    if not 32 * b == 17 * x - 55 - 20 * e:
        raise RuntimeError('32 * b == 17 * x - 55 - 20 * e')
    if not a % 26 == (5 if e == 0 else 21):
        raise RuntimeError('a % 26 == (5 if e == 0 else 21)')
    repair = (17 * a - 33 - 12 * e) // 26
    if not 26 * repair == 17 * a - 33 - 12 * e:
        raise RuntimeError('26 * repair == 17 * a - 33 - 12 * e')
    if not repair == b:
        raise RuntimeError('repair == b')
    t1, _ = iterate(x, 1)
    t2, _ = iterate(x, 2)
    t4, _ = iterate(x, 4)
    t5, _ = iterate(x, 5)
    if not a == x + t1 - t4:
        raise RuntimeError('a == x + t1 - t4')
    if not b == x + t1 + t2 - t4 - t5:
        raise RuntimeError('b == x + t1 + t2 - t4 - t5')
    if not 0 < b < a < x:
        raise RuntimeError('0 < b < a < x')
    return (a, b)

def main():
    rng = random.Random(4513)
    code_a, code_b, checked = ({}, {}, 0)
    for _ in range(40):
        tape = [rng.randrange(2) for _ in range(80)]
        xs = literal_x_chain(tape)
        pairs = [source_maps(x, e) for x, e in zip(xs[:-1], tape)]
        for t in range(len(pairs) - 1):
            a1, wa = iterate(pairs[t][0], 7)
            b1, wb = iterate(pairs[t][1], 7)
            if not (a1, b1) == pairs[t + 1]:
                raise RuntimeError('(a1, b1) == pairs[t + 1]')
            if not sum(wa) == sum(wb) == 5:
                raise RuntimeError('sum(wa) == sum(wb) == 5')
            key = str(tape[t]) + str(tape[t + 1])
            code_a[key] = [bits(wa), carry(wa)]
            code_b[key] = [bits(wb), carry(wb)]
            checked += 1
    fixture = json.loads((HERE / 'first_filter_fixture.json').read_text())
    tape = fixture['input_word']
    xs = literal_x_chain(tape)
    if not xs[0] == 36 * fixture['input_seed'] - 5:
        raise RuntimeError("xs[0] == 36 * fixture['input_seed'] - 5")
    first = filt(FILTER, xs)
    digits = filt(FILTER, tape)
    if first[0] != 36 * fixture['first_output_seed'] - 5:
        raise RuntimeError('normalized first image source')
    for t, e in enumerate(digits):
        if e not in (0, 1):
            raise RuntimeError('first image digit is not binary')
        endpoint, word = iterate(first[t], 7)
        if endpoint != first[t + 1] or bits(word) != ('1110110' if e == 0 else '1101110'):
            raise RuntimeError('first image is not the literal paired chain')
    twice = filt(FILTER, first)
    if not twice[0] == fixture['second_source']:
        raise RuntimeError("twice[0] == fixture['second_source']")
    actual, actual_word = iterate(twice[0], 7)
    if not actual == fixture['actual_second_endpoint']:
        raise RuntimeError("actual == fixture['actual_second_endpoint']")
    if not twice[1] == fixture['formal_second_endpoint']:
        raise RuntimeError("twice[1] == fixture['formal_second_endpoint']")
    if not 3 * actual == twice[1] - 1:
        raise RuntimeError('3 * actual == twice[1] - 1')
    if not bits(actual_word) == '1111000':
        raise RuntimeError("bits(actual_word) == '1111000'")
    if list(actual_word) != fixture['actual_seven_bits'] or filt(FILTER, digits)[0] != fixture['second_digit']:
        raise RuntimeError('retained defect word and digit')
    repair_pairs = [source_maps(x, e) for x, e in zip(first, digits)]
    for t in range(len(repair_pairs) - 1):
        if not iterate(repair_pairs[t][0], 7)[0] == repair_pairs[t + 1][0]:
            raise RuntimeError('iterate(repair_pairs[t][0], 7)[0] == repair_pairs[t + 1][0]')
        if not iterate(repair_pairs[t][1], 7)[0] == repair_pairs[t + 1][1]:
            raise RuntimeError('iterate(repair_pairs[t][1], 7)[0] == repair_pairs[t + 1][1]')
    if not 0 < repair_pairs[0][1] < repair_pairs[0][0] < first[0] < xs[0]:
        raise RuntimeError('0 < repair_pairs[0][1] < repair_pairs[0][0] < first[0] < xs[0]')
    quinary_a = 1 + Fraction(5, 2) - Fraction(125, 16)
    quinary_b = 1 + Fraction(5, 2) + Fraction(25, 4) - Fraction(125, 16) - Fraction(625, 32)
    if not (quinary_a < 0 and quinary_b < 0):
        raise RuntimeError('quinary_a < 0 and quinary_b < 0')
    signed = []
    for x in (5, 7, 10):
        values = [x]
        for _ in range(5):
            u = values[-1]
            values.append((3 * u - 1) // 2 if u & 1 else u // 2)
        sa = values[0] + values[1] - values[4]
        sb = sum(values[:3]) - values[4] - values[5]
        if not sa == sb == x:
            raise RuntimeError('sa == sb == x')
        signed.append([x, sa, sb])
    out = dict(checked_blocks=checked, first_code=code_a, repaired_code=code_b, repair_slope=str(Fraction(17, 26)), residue_to_digit={5: 0, 21: 1}, exact_seed_repair=dict(blocks=len(repair_pairs) - 1, original_source=xs[0], first_image=first[0], phase_image=repair_pairs[0][0], second_phase_image=repair_pairs[0][1]), quinary_leads=list(map(str, (quinary_a, quinary_b))), signed_cycle=signed)
    return out

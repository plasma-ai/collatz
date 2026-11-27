"""First test of a changing-degree, changing-clock filter bank.

Initial outputs are integer combinations of one input's macro endpoints plus
bounded integer offsets. Output clocks stop at the odd point following each
five odd steps. Each block must contain an even step and its accumulated
clock excess must obey sigma_t-7t <= 12+floor(t/2).

If these conditions held forever, the output would have depth <=10 and
multiplier growing at least as (243/(128*sqrt(2)))**t, hence be divergent H2.
This script checks finite prefixes only. No infinite realizer is asserted.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import importlib.util
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
BASE = REPO / Path('wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent')
spec = importlib.util.spec_from_file_location('filter_exact', BASE / 'evidence/util/exact.py')
exact = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exact)

def block(y):
    """Five odd steps, followed by all current even steps; return odd y'."""
    ones = length = carry = 0
    while ones < 5 or not y % 2:
        bit = y % 2
        if bit:
            carry = 3 * carry + (1 << length)
            ones += 1
        y = exact.T(y)
        length += 1
    return (y, length, carry)

def check(y, cap, buffer=12):
    origin = y
    elapsed = 0
    lengths = []
    for t in range(1, cap + 1):
        nxt, length, carry = block(y)
        if not (1 << length) * nxt == 243 * y + carry:
            raise RuntimeError('(1 << length) * nxt == 243 * y + carry')
        elapsed += length
        lengths.append(length)
        if length == 5:
            return dict(survival=t - 1, reason='no_even_in_block', lengths=lengths)
        if elapsed - 7 * t > buffer + t // 2:
            return dict(survival=t - 1, reason='clock_charge', lengths=lengths, charge=elapsed - 7 * t, allowed=buffer + t // 2, output_bits=nxt.bit_length(), source_bits=origin.bit_length())
        y = nxt
    return dict(survival=cap, reason='finite_survivor', lengths=lengths)

def debruijn(order):
    a, sequence = ([0] * (2 * order), [])

    def visit(t, p):
        if t > order:
            if order % p == 0:
                sequence.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            visit(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                visit(t + 1, t)
    visit(1, 1)
    if not len(sequence) == 2 ** order:
        raise RuntimeError('len(sequence) == 2 ** order')
    return sequence

def scan(name, tape):
    xs = exact.literal_x_chain(tape)
    n = xs[0]
    candidates = {}
    for k in range(7, 19):
        for extra in (0, 4, 8):
            degree = (k + 6) // 7 + extra
            co = exact.coeffs(degree, 1 << 7 * degree - k)
            z = sum((c * x for c, x in zip(co, xs)))
            for offset in range(-64, 65):
                y = z + offset
                if 0 < y < n and y % 2:
                    candidates.setdefault(y, dict(k=k, degree=degree, offset=offset))
    cap = len(tape)
    histogram = Counter()
    reasons = Counter()
    best = []
    maximum = -1
    for y, construction in candidates.items():
        verdict = check(y, cap)
        histogram[verdict['survival']] += 1
        reasons[verdict['reason']] += 1
        if verdict['survival'] > maximum:
            maximum, best = (verdict['survival'], [])
        if verdict['survival'] == maximum and len(best) < 6:
            best.append(dict(source=y, construction=construction, **verdict))
    num = 17 * n - 55 - 20 * tape[0]
    phase = check(num // 32, cap - 1) if num % 32 == 0 and num > 0 else None
    result = dict(name=name, input_word=tape, original_source=n, source_bits=n.bit_length(), cap=cap, bank_size=len(candidates), maximum=maximum, reasons=dict(reasons), histogram=dict(histogram), best=best, phase_calibration=phase)
    print(name, 'bits', n.bit_length(), 'bank', len(candidates), 'max', maximum, 'reasons', dict(reasons), 'phase', phase and phase['survival'], flush=True)
    return result

def main():
    fixture = json.loads((BASE / 'evidence/assets/first_filter_fixture.json').read_text())
    tapes = [('first_filter_fixture', fixture['input_word']), ('debruijn8', debruijn(8)), ('thue_morse256', [i.bit_count() % 2 for i in range(256)])]
    results = [scan(name, tape) for name, tape in tapes]

    def iterate(x, a, c):
        for _ in range(7):
            x = (a * x + c) // 2 if x % 2 else x // 2
        return x
    controls = dict(signed=[iterate(x, 3, -1) - x for x in (5, 7, 10)], quinary_at_seven=iterate(7, 5, 1) - 7)
    if not controls == dict(signed=[2, 3, -5], quinary_at_seven=176):
        raise RuntimeError('controls == dict(signed=[2, 3, -5], quinary_at_seven=176)')
    cycle_check = check(1, 12)
    if not cycle_check['reason'] == 'clock_charge':
        raise RuntimeError("cycle_check['reason'] == 'clock_charge'")
    output = dict(results=results, controls=controls, cycle_check=cycle_check, criterion=dict(buffer=12, rate='1/2', bits_per_input_block=7, odd_count_per_output_block=5, minimum_output_length=6))
    (OUTPUT / 'variable_clock.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()

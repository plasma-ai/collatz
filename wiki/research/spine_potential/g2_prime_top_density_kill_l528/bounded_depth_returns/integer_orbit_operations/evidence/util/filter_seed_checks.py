"""Literal finite first tests of the orbit-restricted contracting filter."""
from fractions import Fraction
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'output'
ASSETS = BASE/'assets'
COEFFS = (-1, 0, -1, 0, 1, 1, 1, 1, -1)
P, Q = 243, 128


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def filtered(values):
    return [sum(c*x for c, x in zip(COEFFS, values[t:]))
            for t in range(len(values)-len(COEFFS)+1)]


def literal(v0, bits):
    values, x = [v0], 36*v0-5
    for bit in bits:
        num = P*values[-1]-9+bit
        need(num % Q == 0 and num > 0, 'positive integral recurrence')
        for depth in ((3, 2) if bit == 0 else (2, 3)):
            for _ in range(depth):
                need(x % 2, 'literal odd step')
                x = (3*x+1)//2
            need(x % 2 == 0, 'literal even step')
            x //= 2
        values.append(num//Q)
        need(x == 36*values[-1]-5, 'literal macro endpoint')
    return values


def realize(bits):
    deposit = 0
    for i, bit in enumerate(bits):
        deposit = P*deposit+Q**i*(-9+bit)
    modulus = Q**len(bits)
    seed = -deposit*pow(P**len(bits), -1, modulus) % modulus
    if seed == 0:
        seed = modulus
    values = literal(seed, bits)
    output = filtered(bits)
    need(all(b in (0, 1) for b in output), 'admitted first-filter language')
    descendants = filtered(values)
    need(literal(descendants[0], output) == descendants, 'descendant literal orbit')
    need(0 < descendants[0] < seed, 'strict positive seed descent')
    return seed, descendants[0], values, output


def main():
    graph = json.loads((ASSETS/'filter_graph.json').read_text())
    cycles = [row['bits'] for row in graph['cycles']]
    initial = [(42 >> (7-i)) & 1 for i in range(8)]
    rho = sum(c*Fraction(P,Q)**i for i,c in enumerate(COEFFS))
    need(sum(COEFFS) == 1 and 0 < rho < Fraction(106,107),
         'exact positive descent multiplier')
    for row in graph['cycles']:
        state = initial[:]
        seen_states = [42]
        outputs = []
        for bit in row['bits']:
            out = sum(c*b for c,b in zip(COEFFS,state+[bit]))
            need(out in (0,1), 'every return-cycle edge is admitted')
            outputs.append(out)
            state = state[1:]+[bit]
            seen_states.append(sum(b << (7-i) for i,b in enumerate(state)))
        need(seen_states == row['states'] and outputs == row['outputs'],
             'complete first-return path data')
        need(seen_states[-1] == 42 and 42 not in seen_states[1:-1],
             'first return has no internal root')
    records = []
    for length in (4, 8, 16, 32):
        bits = initial[:]
        for j in range(length):
            a, b = cycles if j.bit_count() % 2 == 0 else cycles[::-1]
            bits.extend(a+b)
        seed, smaller, values, output = realize(bits)
        records.append(dict(selector_blocks=length, macros=len(bits),
            input_seed_bits=seed.bit_length(), output_seed_bits=smaller.bit_length(),
            ratio=float(Fraction(smaller, seed))))
    # The explicit second-filter failure is on an actual positive finite lift.
    path = graph['first_failure'][0]['states']
    # Complete the last partial A cycle before appending complete root loops.
    position = graph['cycles'][0]['states'].index(path[-1])
    bridge = cycles[0][position:]
    bits = initial+[state & 1 for state in path[1:]]+bridge+cycles[0]+cycles[1]
    seed, smaller, values, output = realize(bits)
    twice = filtered(filtered(values))
    second_digits = filtered(output)
    need(second_digits[0] == 2, 'specified second-filter failure')
    need(Q*twice[1] == P*twice[0]-9+2, 'second-filter integral defect')
    x = 36*twice[0]-5
    need(x > 0, 'second-filter source remains positive')
    actual = x
    actual_word = []
    for _ in range(7):
        actual_word.append(actual % 2)
        actual = (3*actual+1)//2 if actual % 2 else actual//2
    need(actual != 36*twice[1]-5, 'second-filter sequence is not the literal orbit')
    quinary_multiplier = sum(c*Fraction(3125,128)**i for i,c in enumerate(COEFFS))
    need(quinary_multiplier < 0, 'same polynomial is not a positive quinary contraction')
    cycle = [5,7,10]
    signed = [sum(c*cycle[(t+7*i)%3] for i,c in enumerate(COEFFS)) for t in range(3)]
    signed_next = [(3*x-1)//2 if x % 2 else x//2 for x in signed]
    need(signed_next != signed[1:]+signed[:1], 'not a universal signed commuting map')
    result = dict(coeffs=COEFFS,first_tests=records,finite_second_failure=dict(
        input_word=bits,input_seed=seed,first_output_seed=smaller,
        second_source=x,formal_second_endpoint=36*twice[1]-5,
        actual_second_endpoint=actual,actual_seven_bits=actual_word,
        second_digit=2),quinary_multiplier=str(quinary_multiplier),
        signed_cycle_filtered=signed,signed_actual_next=signed_next)
    (HERE/'filter_seed_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(first_tests=records,second_failure_checked=True,
                         quinary_multiplier_negative=True,signed_cycle_filtered=signed),indent=2))


if __name__ == '__main__':
    main()

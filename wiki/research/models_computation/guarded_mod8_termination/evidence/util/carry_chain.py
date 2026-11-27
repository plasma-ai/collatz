"""Exact carry-loop construction of increasing X6 chains.

Finite checks support, but do not replace, the uniform proof in the accompanying mathematical proofs.
The word 'input' is read least significant bit first by the transducers.
"""
from support_checks_common import require, output_file, CHECKER
import argparse
import json

def lsb_word(n, width):
    require(0 <= n < 1 << width, '0 <= n < 1 << width')
    return format(n, f'0{width}b')[::-1]

def run_word(carry, coefficient, word):
    result = []
    for bit in word:
        carry, digit = divmod(carry + coefficient * int(bit), 2)
        result.append(str(digit))
    return (carry, ''.join(result))

def separator(Q, current, target):
    width = Q.bit_length() + 1
    ones = '1' * (width + 1)
    c, _ = run_word(current, Q, ones)
    require(c == Q - 1, 'c == Q - 1')
    v = ((1 << width) * target - c + Q - 1) // Q
    reset = lsb_word(v, width)
    c2, _ = run_word(c, Q, reset)
    require(c2 == target, 'c2 == target')
    return ones + reset

def zero_parity(n):
    return (n.bit_length() - n.bit_count()) % 2

def log2_floor(n):
    require(n > 0, 'n > 0')
    return n.bit_length() - 1

def x6_value(word):
    if word.count('0') % 2 == 0:
        return 1
    runs = word.split('1')[1:-1]
    return sum((1 << len(run) for run in runs))

def matrix_value(word):
    v = [1, 0, 0, 0, 0, 0]
    for bit in word:
        if bit == '0':
            v = [v[1], v[0], 2 * v[3], 2 * v[2], v[5], v[4]]
        else:
            v = [v[0], v[1], v[0], v[1], v[2] + v[4], v[3] + v[5]]
    return v[0] + v[5]

def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2

def guarded(n):
    for _ in range(5):
        if n % 8 == 7:
            return False
        n = T(n)
    return True

def build_template(L):
    Q = 9 ** L
    carries = [0] + [9 ** (L - i) for i in range(1, L + 1)]
    periods = [1] + [2 * 3 ** (2 * i - 1) for i in range(1, L + 1)]
    loops = ['0']
    for i in range(1, L + 1):
        period = periods[i]
        denom = 9 ** i
        half = period // 2
        require(pow(2, half, denom) == denom - 1, 'pow(2, half, denom) == denom - 1')
        require(pow(2, half, 3 * denom) != 3 * denom - 1, 'pow(2, half, 3 * denom) != 3 * denom - 1')
        value = ((1 << period) - 1) // denom
        require(value * denom == (1 << period) - 1, 'value * denom == (1 << period) - 1')
        require(value % 3 != 0, 'value % 3 != 0')
        word = lsb_word(value, period)
        loops.append(word)
        for j in range(L + 1):
            a = 9 ** j
            initial = carries[i] // (Q // a)
            final, digits = run_word(initial, a, word)
            require(final == initial, 'final == initial')
            if j >= i:
                require(digits == '0' * period, "digits == '0' * period")
            else:
                require(digits.count('0') == half, "digits.count('0') == half")
                require(half % 2 == 1, 'half % 2 == 1')
                max_run = max(map(len, (digits * 2).split('1')))
                require(max_run <= (9 ** (i - j) - 1).bit_length() - 1, 'max_run <= (9 ** (i - j) - 1).bit_length() - 1')
    initial_word = '1'
    current = (Q - 1) // 2
    pads = []
    for target in carries:
        word = separator(Q, current, target)
        for j in range(L + 1):
            _, digits = run_word(current // (Q // 9 ** j), 9 ** j, word)
            require('1' in digits, "'1' in digits")
        pads.append(word)
        current = target
    final_word = '1' * (Q.bit_length() + 2)
    current, _ = run_word(current, Q, final_word)
    require(current == Q - 1, 'current == Q - 1')

    def assemble(counts):
        pieces = [initial_word]
        for pad, loop, count in zip(pads, loops, counts):
            pieces.extend([pad, loop * count])
        pieces.append(final_word)
        return ''.join(pieces)
    baseline = assemble([0] * (L + 1))
    t0 = int(baseline[::-1], 2)
    parity = [zero_parity(9 ** j * t0 - 1) for j in range(L + 1)]
    required = [parity[-1]] + [parity[i - 1] ^ parity[i] for i in range(1, L + 1)]
    for i in range(L + 1):
        counts = [0] * (L + 1)
        counts[i] = 1
        ti = int(assemble(counts)[::-1], 2)
        for j in range(L + 1):
            delta = zero_parity(9 ** j * ti - 1) ^ parity[j]
            require(delta == (1 if i == 0 or j < i else 0), 'delta == (1 if i == 0 or j < i else 0)')
    return (periods, required, assemble)

def construction(L, N, check_matrix=False):
    periods, required, assemble = build_template(L)
    counts = [2 if required[0] == 0 else 1]
    for i in range(1, L + 1):
        k = (i * N + periods[i] - 1) // periods[i]
        if k % 2 != required[i]:
            k += 1
        counts.append(k)
    initial_k1 = counts[1]
    t = None
    for delta in (0, 2, 4):
        counts[1] = initial_k1 + delta
        word = assemble(counts)
        tt = int(word[::-1], 2)
        if tt % 3 == 0:
            t = tt
            break
    require(t is not None and t & 1, 't is not None and t & 1')
    require(len(word) == t.bit_length(), 'len(word) == t.bit_length()')
    cores = [9 ** j * t - 1 for j in range(L + 1)]
    require(all((zero_parity(n) == 0 for n in cores)), 'all((zero_parity(n) == 0 for n in cores))')
    s = 9
    xs = [(9 ** j * t << s + 3 * (L - j)) - 5 for j in range(L + 1)]
    require(all((n > 0 and n % 3 != 0 and guarded(n) for n in xs)), 'all((n > 0 and n % 3 != 0 and guarded(n) for n in xs))')
    values = []
    max_runs = []
    for n in xs:
        binary = bin(n)[2:]
        require(binary.count('0') % 2 == 1, "binary.count('0') % 2 == 1")
        val = x6_value(binary)
        if check_matrix:
            require(matrix_value(binary) == val, 'matrix_value(binary) == val')
        values.append(val)
        max_runs.append(max(map(len, binary.split('1'))))
    require(all((a < b for a, b in zip(values, values[1:]))), 'all((a < b for a, b in zip(values, values[1:])))')
    n = xs[0]
    for j in range(L):
        for p in (1, 1, 0):
            require(n & 1 == p and guarded(n) and (n % 3 != 0), 'n & 1 == p and guarded(n) and (n % 3 != 0)')
            n = T(n)
        require(n == xs[j + 1], 'n == xs[j + 1]')
    lengths = [counts[i] * periods[i] for i in range(L + 1)]
    return {'L': L, 'N': N, 's': s, 'periods': periods, 'loop_counts': counts, 'required_parities': required, 'loop_lengths': lengths, 't_bit_length': t.bit_length(), 'endpoint_bit_lengths': [x.bit_length() for x in xs], 'Y_log2_floor': [log2_floor(v) for v in values], 'max_zero_runs': max_runs, 'unit_residue_t': t % 3, 'full_matrix_replay': check_matrix}
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-L', type=int, default=4)
    args = parser.parse_args()
    results = []
    for L in range(1, args.max_L + 1):
        period = 2 * 3 ** (2 * L - 1)
        N = max(500, 4 * period)
        result = construction(L, N, check_matrix=L <= 3)
        results.append(result)
        print(json.dumps(result), flush=True)
    output_file('carry_chain_results.json').write_text(json.dumps(results, indent=2) + '\n')
    raise SystemExit(CHECKER.finish())

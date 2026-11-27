"""Exact finite calibrations for the joint-window and literal-block construction.

These are counterexample searches and literal checks, not proofs of the
asymptotic estimates. Every macroblock belongs to one retained integer.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets'
INF = 10 ** 30


def require(ok, message):
    if not ok:
        raise ValueError(message)


def joint_test(base, modulus, residue, start, width, ell, low, high):
    require(math.gcd(base, modulus) == 1 and high >= low + ell, 'math.gcd(base, modulus) == 1 and high >= low + ell')
    first = start + (residue - start) % modulus
    bins = base ** ell
    counts = Counter(((n // base ** low % bins, n // base ** high % bins) for n in range(first, start + width, modulus)))
    total = sum(counts.values())
    tv = sum((abs(F(counts[a, b], total) - F(1, bins * bins)) for a, b in product(range(bins), repeat=2))) / 2
    pl, ph = (base ** (low + ell), base ** (high + ell))
    bounds = {'whole_period': F(2 * modulus * ph, width), 'small_cells': F(8 * modulus, base ** low) + F(4 * ph, width), 'separated_windows': F(8 * modulus * pl, base ** high) + F(4 * ph, width) + F(8 * modulus * pl, width)}
    require(tv <= min(bounds.values()), (base, modulus, ell, low, high, tv, bounds))
    return {'base': base, 'modulus': modulus, 'residue': residue, 'start': start, 'width': width, 'ell': ell, 'low': low, 'high': high, 'sample_count': total, 'tv': str(tv), 'bounds': {k: str(v) for k, v in bounds.items()}}

def ternary(n):
    chunks = []
    while n:
        n, r = divmod(n, 3 ** 12)
        ds = []
        for _ in range(12):
            r, d = divmod(r, 3)
            ds.append(d)
        chunks.extend(ds)
    while chunks and chunks[-1] == 0:
        chunks.pop()
    return chunks[::-1]

def score(par, ds):
    seed, matrices, end = par
    v = [INF if x < 0 else x for x in seed[ds[0] - 1]]
    for d in ds[1:]:
        v = [min((v[j] + x for j, x in enumerate(row) if x >= 0), default=INF) for row in matrices[d]]
    return min((v[i] + x for i, x in enumerate(end) if x >= 0), default=INF)

def permutation_tracker(ds):
    q, cost = (0, 0)
    for d in ds:
        cost += q + 2 * d
        q = (3 * q + d) % 8
    return (q, cost)

def poisson_check():
    transitions = [[(3 * q + d) % 8 for d in range(3)] for q in range(8)]
    require(all((sorted((row[d] for row in transitions)) == list(range(8)) for d in range(3))), 'all((sorted((row[d] for row in transitions)) == list(range(8)) for d in range(3)))')
    mu = F(11, 2)
    equations = []
    for q in range(7):
        row = [F(int(q == r)) for r in range(8)]
        for r in transitions[q]:
            row[r] -= F(1, 3)
        equations.append(row + [F(q + 2) - mu])
    equations.append([F(1)] + [F(0)] * 7 + [F(0)])
    for col in range(8):
        pivot = next((r for r in range(col, 8) if equations[r][col]))
        equations[col], equations[pivot] = (equations[pivot], equations[col])
        val = equations[col][col]
        equations[col] = [x / val for x in equations[col]]
        for r in range(8):
            if r != col:
                val = equations[r][col]
                equations[r] = [x - val * y for x, y in zip(equations[r], equations[col])]
    h = [row[-1] for row in equations]
    for q in range(8):
        require(sum((F(q + 2 * d) - mu + h[transitions[q][d]] - h[q] for d in range(3))) == 0, 'sum((F(q + 2 * d) - mu + h[transitions[q][d]] - h[q] for d in range(3))) == 0')
    periodic_h = [F(0), F(1)]
    require(all((F(2 * q) - 1 + periodic_h[1 - q] - periodic_h[q] == 0 for q in range(2))), 'all((F(2 * q) - 1 + periodic_h[1 - q] - periodic_h[q] == 0 for q in range(2)))')
    return {'states': 8, 'all_digit_maps_are_permutations': True, 'reset_word_impossible': True, 'mean': str(mu), 'poisson_potential': list(map(str, h)), 'all_conditional_increment_means_zero': True, 'periodic_two_state_control_checked': True}

def boundary_counter_check():
    par = [[[0, 0], [0, 1]], [[[0, 0], [0, -1]], [[0, 0], [0, -1]], [[0, -1], [-1, 1]]], [-1, 0]]
    for n in range(1, 4097):
        x, depth = (n + 1, 0)
        while x % 3 == 0:
            x //= 3
            depth += 1
        require(score(par, ternary(n)) == depth, 'score(par, ternary(n)) == depth')
    for k in range(1, 65):
        require(score(par, ternary(3 ** k - 1)) == k, 'score(par, ternary(3 ** k - 1)) == k')
    m = par[1][0]
    squared = [[min((m[i][q] + m[q][j] for q in range(2) if m[i][q] >= 0 and m[q][j] >= 0)) for j in range(2)] for i in range(2)]
    require(squared == [[0, 0], [0, 0]], 'squared == [[0, 0], [0, 0]]')
    require(score(par, ternary(5)) == 1 < 2 == score(par, ternary(8)), 'score(par, ternary(5)) == 1 < 2 == score(par, ternary(8))')
    return {'parameters': par, 'output': 'v3(n+1)', 'free_cost_all_words': 0, 'positive_word': [0, 0], 'positive_product': squared, 'unbounded_witnesses': 'n=3^k-1, output=k', 'weak_Collatz_payment_failure': [5, 8, 1, 2], 'scope': 'Counterexample to removing finite-final-cost hypothesis; not an all-edge rank.'}

def nonsequential_minimum_check():
    par = [[[1, 0], [0, 1]], [[[0, -1], [-1, 0]], [[1, -1], [-1, 0]], [[0, -1], [-1, 1]]], [0, 0]]
    for n in range(1, 4097):
        ds = ternary(n)
        require(score(par, ds) == min(ds.count(1), ds.count(2)), 'score(par, ds) == min(ds.count(1), ds.count(2))')
    require(score(par, ternary(10)) == 0 < 1 == score(par, ternary(5)), 'score(par, ternary(10)) == 0 < 1 == score(par, ternary(5))')
    return {'parameters': par, 'output': 'min(number of trits 1, number of trits 2)', 'weak_Collatz_payment_failure': [10, 5, 0, 1], 'embedding': 'two active diagonal counters; all reference reset edges absent; fallback never wins', 'nonsequentiality': 'same-state prefixes 1^a (or 2^b in reverse) have equal zero outputs; append the opposite digit sufficiently many times to force different outputs'}

def literal_chain(models):
    lengths, o, high_length = ([1536, 6144, 24576], 3, 100000)
    h_list, phase_rows, used = ([], [], 0)
    for j in lengths:
        for h in range(13, 10001, 6):
            k = used + o + 1 + j + h
            r = round(k * math.log(2, 3))
            if 90 * 2 ** k <= 100 * 3 ** r <= 110 * 2 ** k:
                break
        else:
            raise AssertionError('No finite phase correction found in test range')
        h_list.append(h)
        phase_rows.append({'cumulative_steps': k, 'ternary_power': r, 'exact_relative_error_at_most': '1/10'})
        used = k
    final_guard = [1] * o + [0] + [1] * 16
    blocks = [[1] * o + [0] + [1] * j + [0] * h for j, h in zip(lengths, h_list)]
    A, B, C = (1, 1, 0)
    for bit in [d for block in blocks for d in block] + final_guard:
        if bit:
            A, C = (3 * A, 3 * C + B)
        B *= 2
    precision = B.bit_length() - 1
    residue = -C * pow(A, -1, B) % B
    residue += B * ((4 - residue) * pow(B, -1, 9) % 9)
    modulus = 9 * B
    lo, hi = (9 * 3 ** high_length // 8, 19 * 3 ** high_length // 16)
    first = lo + (residue - lo) % modulus
    witness = json.loads((Path(__file__).resolve().parents[1] / 'assets/literal_chain.json').read_text())
    n = int(witness['initial_source_hex'], 16)
    require(lo <= n < hi and (n - residue) % modulus == 0, 'Frozen integer satisfies the source interval and entire parity residue')
    require(h_list == witness['following_even_run_lengths'], 'Exact phase corrections')
    initial = n
    endpoints = [n]
    step_count = 0
    for j, h, block in zip(lengths, h_list, blocks):
        for bit in block:
            require(n > 1 and n % 2 == bit and n % 3, 'n > 1 and n % 2 == bit and n % 3')
            n = (3 * n + 1) // 2 if bit else n // 2
            step_count += 1
        require((2 ** h * n + 1) % 3 ** j == 0, '(2 ** h * n + 1) % 3 ** j == 0')
        endpoints.append(n)
    for bit in final_guard:
        require(n > 1 and n % 2 == bit and n % 3, 'n > 1 and n % 2 == bit and n % 3')
        n = (3 * n + 1) // 2 if bit else n // 2
        step_count += 1
    require(step_count == precision, 'step_count == precision')
    require(n == (A * initial + C) // B, 'n == (A * initial + C) // B')
    words = [ternary(n) for n in endpoints]
    require(all((ds[:2] == [1, 0] for ds in words)), 'all((ds[:2] == [1, 0] for ds in words))')
    require(all((ds[-2:] == [1, 1] for ds in words)), 'all((ds[-2:] == [1, 1] for ds in words))')
    budgets = []
    for x in endpoints:
        row = [(x + a & -(x + a)).bit_length() - 1 for a in (0, 1, 10)]
        require(row == [0, o, 0], 'row == [0, o, 0]')
        budgets.append(row)
    values = {}
    for model in models:
        if model['name'] == 'sparse':
            continue
        vals = [[score(par, ds) for par in model['parameters']] for ds in words]
        changes = [[y - x for x, y in zip(a, b)] for a, b in zip(vals, vals[1:])]
        require(all((v > 0 for row in changes for v in row)), (model['name'], changes))
        values[model['name']] = {'scores': vals, 'changes': changes}
    tracker_values = [permutation_tracker(ds) for ds in words]
    require(all((q == 7 for q, cost in tracker_values)), 'all((q == 7 for q, cost in tracker_values))')
    tracker_changes = [b[1] - a[1] for a, b in zip(tracker_values, tracker_values[1:])]
    require(all((x > 0 for x in tracker_changes)), 'all((x > 0 for x in tracker_changes))')
    reverse_tracker = [permutation_tracker(ds[::-1]) for ds in words]
    reverse_changes = [b[1] - a[1] for a, b in zip(reverse_tracker, reverse_tracker[1:])]
    require(all((x > 0 for x in reverse_changes)), 'all((x > 0 for x in reverse_changes))')
    return {'long_odd_run_lengths': lengths, 'initial_odd_run_length': o, 'intervening_even_run_length': 1, 'following_even_run_lengths': h_list, 'common_canonical_ternary_prefix': [1, 0], 'phase_certificates': phase_rows, 'common_LSB_first_ternary_prefix': [1, 1], 'final_guard_word': final_guard, 'total_actual_steps': precision, 'initial_source_hex': hex(initial), 'initial_interval_ternary_exponent': high_length, 'endpoint_ternary_lengths': list(map(len, words)), 'endpoint_binary_lengths': [n.bit_length() for n in endpoints], 'endpoint_budgets_v2_n_nplus1_nplus10': budgets, 'non_synchronizing_tracker': {'endpoint_states_and_scores': tracker_values, 'changes': tracker_changes}, 'non_synchronizing_LSB_tracker': {'endpoint_states_and_scores': reverse_tracker, 'changes': reverse_changes}, 'all_parities_positivity_unit_guards_checked': True, 'model_values': values}

def main():
    cases = []
    for b, m, L in [(2, 3, 16), (2, 5, 17), (3, 2, 11), (3, 4, 11)]:
        for ell, low, high in [(1, 0, L - 4), (1, 1, L // 2), (1, L - 6, L - 3), (2, 0, L - 4), (2, 2, L // 2), (2, L - 7, L - 3)]:
            cases.append(joint_test(b, m, 1, b ** L + 19, b ** L - 31, ell, low, high))
    models = json.loads((ASSETS / 'models.json').read_text())
    chain = literal_chain(models)
    result = {'two_window_cases': cases, 'one_integer_chain': chain, 'poisson_check': poisson_check(), 'infinite_final_counter': boundary_counter_check(), 'nonsequential_minimum': nonsequential_minimum_check()}
    (OUT / 'joint_blocks.json').write_text(json.dumps(result, indent=2) + '\n')
    print('24 exact two-window distributions satisfy all three safe bounds.')
    print('One integer carries', chain['total_actual_steps'], 'literal steps.')
    for name, row in chain['model_values'].items():
        print(name, 'both-coordinate increases on every macroblock:', row['changes'])
    print('Non-synchronizing modulo-eight tracker:', chain['non_synchronizing_tracker'])
    print('LSB-first tracker:', chain['non_synchronizing_LSB_tracker'])
if __name__ == '__main__':
    main()

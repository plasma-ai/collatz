"""Exact source-lock and literal signed-edit perturbation first tests.

Finite tests only. A failed price or guard excludes exactly that prefix or
candidate; none of these sources is claimed to be divergent or globally least.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import importlib.util
import json
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('edit_guards', HERE / 'edit_guards.py')
edit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(edit)
exact = edit.zero.exact

def word(seed, length, a=3, c=1):
    bits = []
    x = seed
    for _ in range(length):
        bits.append(x & 1)
        x = edit.step(x, a, c)
    return bits

def prefix_prices(bits, n):
    carry = odd = 0
    result = []
    for h, bit in enumerate(bits, 1):
        if bit:
            carry = 3 * carry + (1 << h - 1)
            odd += 1
        modulus = 1 << h
        residue = -carry * pow(3 ** odd, -1, modulus) % modulus
        least = residue or modulus
        count = (n - 1 - least) // modulus + 1 if least < n else 0
        result.append(dict(length=h, least_positive=least, paid_count=count))
    return result

def odd_trace(seed, count, a=3, c=1):
    """States and clocks immediately before successive odd shortcut steps."""
    out = []
    x, t = (seed, 0)
    power = Fraction(1)
    height = Fraction(seed)
    for k in range(count):
        while not x & 1:
            x //= 2
            t += 1
            power /= 2
        if not Fraction(x) / power == height:
            raise RuntimeError('Fraction(x) / power == height')
        out.append((t, x, height))
        height += Fraction(c, a) / power
        x = (a * x + c) // 2
        power *= Fraction(a, 2)
        t += 1
    return out

def guard_failure(input_trace, output_trace, C=1, V=3):
    p = [r[0] for r in input_trace]
    q = [r[0] for r in output_trace]
    runs = [None] * len(p)
    start = 0
    for k in range(1, len(p)):
        if p[k] - p[k - 1] > 1:
            for j in range(start, k):
                runs[j] = k - start
            start = k
    lag = q[0] - p[0]
    peak = lag
    for k in range(1, len(p)):
        g, h = (p[k] - p[k - 1] - 1, q[k] - q[k - 1] - 1)
        new = q[k] - p[k]
        if peak - new > C:
            return dict(odd_index=k, input_clock=p[k], reason='drawdown', drawdown=peak - new, lag=new)
        if g and (not h) and (runs[k] is not None):
            if runs[k - 1] > V or runs[k] > V:
                return dict(odd_index=k, input_clock=p[k], reason='deep_merger', left=runs[k - 1], right=runs[k])
        peak = max(peak, new)
        lag = new
    return dict(odd_index=len(p), input_clock=p[-1], reason='cap')

def main():
    fixture = json.loads((edit.zero.BASE / 'evidence/assets/first_filter_fixture.json').read_text())
    tape = fixture['input_word']
    n = exact.literal_x_chain(tape)[0]
    b = (17 * n - 55 - 20 * tape[0]) // 32
    if not 0 < b < n:
        raise RuntimeError('0 < b < n')
    base = word(b, 7 * (len(tape) - 1))
    extended = []
    k = 0
    for bit in base:
        extended.append(bit)
        if bit:
            k += 1
            if int(k ** 0.5) ** 2 == k:
                extended.append(0)
    prices = prefix_prices(extended, n)
    empty = next((r for r in prices if not r['paid_count']), None)
    last_price = prices[-1]
    H = (n - 1).bit_length()
    locked = word(b, H + 1)
    locked[H] ^= 1
    forbidden = exact.residue(locked) or 1 << len(locked)
    if not (forbidden == b + (1 << H) and forbidden >= n):
        raise RuntimeError('forbidden == b + (1 << H) and forbidden >= n')
    literal = word(b, H + 30)
    move_at = next((i for i in range(H, len(literal) - 1) if literal[i] != literal[i + 1]))
    swapped = literal.copy()
    swapped[move_at], swapped[move_at + 1] = (swapped[move_at + 1], swapped[move_at])
    swapped_price = exact.residue(swapped) or 1 << len(swapped)
    if not swapped_price >= n:
        raise RuntimeError('swapped_price >= n')
    L = H + 8
    phase_word = word(b, L)
    candidates = {b: dict(kind='phase_calibration')}
    proposals = 0
    for remove, bit in enumerate(phase_word):
        if bit:
            continue
        without = phase_word[:remove] + phase_word[remove + 1:]
        for insert in range(L):
            if insert == remove:
                continue
            proposed = without[:insert] + [0] + without[insert:]
            r = exact.residue(proposed) or 1 << L
            proposals += 1
            if r < n:
                if not word(r, L) == proposed:
                    raise RuntimeError('word(r, L) == proposed')
                candidates.setdefault(r, dict(kind='zero_relocation', remove=remove, insert=insert))
    input_trace = odd_trace(n, 1600)
    records = []
    for m, construction in candidates.items():
        if not 0 < m < n:
            raise RuntimeError('0 < m < n')
        trace = odd_trace(m, 1600)
        failure = guard_failure(input_trace, trace)
        charge = Fraction(0)
        for k in range(128):
            if not trace[k][2] - input_trace[k][2] == m - n + charge:
                raise RuntimeError('trace[k][2] - input_trace[k][2] == m - n + charge')
            charge += Fraction((1 << trace[k][0]) - (1 << input_trace[k][0]), 3 ** (k + 1))
        records.append(dict(source=m, construction=construction, **failure))
    records.sort(key=lambda r: (-r['odd_index'], r['source']))
    if not all((r['reason'] != 'cap' for r in records)):
        raise RuntimeError("all((r['reason'] != 'cap' for r in records))")
    if not max((r['input_clock'] for r in records)) == 315:
        raise RuntimeError("max((r['input_clock'] for r in records)) == 315")
    small_n = 27
    small_input = odd_trace(small_n, 70)
    small_outputs = [odd_trace(m, 70) for m in range(1, small_n)]
    bank_empty = []
    for k in range(70):
        if all((trace[k][2] > small_input[k][2] for trace in small_outputs)):
            bank_empty.append(dict(odd_index=k, input_clock=small_input[k][0], input_state=small_input[k][1], input_height=str(small_input[k][2]), smallest_output_height=str(min((t[k][2] for t in small_outputs)))))
    spec2 = importlib.util.spec_from_file_location('zero_bank', HERE / 'zero_bank.py')
    certificates = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(certificates)
    xs, ds, Ds, certificate, stop = certificates.complete_envelopes(27, 58)
    if not (xs[21] == 593 and ds[21] == 1 and (Ds[21] == 3)):
        raise RuntimeError('xs[21] == 593 and ds[21] == 1 and (Ds[21] == 3)')
    if not min(xs) == 27:
        raise RuntimeError('min(xs) == 27')
    full_bank_at_pd = []
    for m, trace in enumerate(small_outputs, 1):
        t, z, h = trace[16]
        if not h > 2 * small_input[16][2]:
            raise RuntimeError('h > 2 * small_input[16][2]')
        full_bank_at_pd.append(dict(source=m, matched_clock=t, odd_state=z, normalized_height=str(h)))
    shallow_pd_case = dict(original_source=27, input_clock=21, input_odd_index=16, input_state=593, complete_depth=1, complete_D=3, input_normalized_height=str(small_input[16][2]), past_floor_through_clock=58, past_floor=27, tail_certificate=certificate, certificate_stop=stop, every_smaller_height_exceeds_twice_input=True, whole_paid_bank=full_bank_at_pd)
    controls = []
    for a, c, x, y in ((3, 1, 27, 13), (5, 1, 7, 3), (3, -1, 5, 1)):
        tx, ty = (odd_trace(x, 48, a, c), odd_trace(y, 48, a, c))
        charge = Fraction(0)
        for k in range(48):
            if not ty[k][2] - tx[k][2] == y - x + charge:
                raise RuntimeError('ty[k][2] - tx[k][2] == y - x + charge')
            charge += Fraction(c * ((1 << ty[k][0]) - (1 << tx[k][0])), a ** (k + 1))
        controls.append(dict(multiplier=a, offset=c, input=x, output=y, input_height=str(tx[-1][2]), output_height=str(ty[-1][2])))
    result = dict(original_source=n, phase_source=b, source_lock_length=H, square_edit_first_empty=empty, square_edit_last_price=last_price, single_late_bit=dict(position=H, least_positive=forbidden), late_balanced_swap=dict(position=move_at, least_positive=swapped_price), relocation_prefix_length=L, relocation_proposals=proposals, paid_relocation_candidates=len(candidates), candidates=records, all_relocations_fail_C1_V3=True, all_smaller_height_bank_27_first_empty=bank_empty[0] if bank_empty else None, all_smaller_height_bank_27_empty_rows=bank_empty, complete_pd_whole_paid_bank_failure=shallow_pd_case, controls=controls)
    (OUTPUT / 'source_lock.json').write_text(json.dumps(result, indent=2) + '\n')
    for key in ('source_lock_length', 'square_edit_first_empty', 'square_edit_last_price', 'relocation_prefix_length', 'relocation_proposals', 'paid_relocation_candidates', 'all_smaller_height_bank_27_first_empty'):
        print(key, result[key], flush=True)
    print('relocation best', records[:3], flush=True)
if __name__ == '__main__':
    main()

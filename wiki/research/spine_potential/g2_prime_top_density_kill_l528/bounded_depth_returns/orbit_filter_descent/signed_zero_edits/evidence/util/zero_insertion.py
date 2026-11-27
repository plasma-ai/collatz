"""Original-source finite tests of a nonlocal zero-insertion construction.

Each output is one ordinary smaller positive integer. It matches an expanded
prefix of one fixed input. Its later literal continuation is checked separately;
varying prefix lifts never count as one infinite output.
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
BASE = REPO / Path('wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent')
spec = importlib.util.spec_from_file_location('filter_exact', BASE / 'evidence/util/exact.py')
exact = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exact)

def match(x, y, cap, marked):
    original_x, original_y = (x, y)
    extra = odd = 0
    mark = None
    extras = []
    for t in range(cap):
        if t == marked:
            mark = dict(input_clock=t, output_clock=t + extra, extra=extra, odd=odd, output_value=y, multiplier=str(Fraction(3 ** odd, 1 << t + extra)))
        if x % 2:
            inserted = 0
            while not y % 2:
                y //= 2
                extra += 1
                inserted += 1
            if inserted:
                extras.append([t, inserted])
            x, y = (exact.T(x), exact.T(y))
            odd += 1
        else:
            if y % 2:
                return dict(matched=t, extra=extra, failure='input_even_output_odd', input_state=x, output_state=y, marked=mark, insertions=extras)
            x //= 2
            y //= 2
        if not 0 < y < x:
            raise RuntimeError('0 < y < x')
    return dict(matched=cap, extra=extra, failure='cap', marked=mark, insertions=extras, input_source=original_x, output_source=original_y)

def scan(label, tape):
    word = tuple((b for e in tape for b in ((1, 1, 1, 0, 1, 1, 0) if e == 0 else (1, 1, 0, 1, 1, 1, 0))))
    n = exact.residue(word) or 1 << len(word)
    length, modulus = (len(word), 1 << len(word) + 1)
    carry = odd = 0
    candidates = {}
    for place in range(length + 1):
        y = (2 * n + carry * pow(3 ** odd, -1, modulus)) % modulus
        expanded = word[:place] + (0,) + word[place:]
        if not y == exact.residue(expanded):
            raise RuntimeError('y == exact.residue(expanded)')
        if 0 < y < n:
            z = y
            for bit in expanded:
                if not z % 2 == bit:
                    raise RuntimeError('z % 2 == bit')
                z = exact.T(z)
            candidates.setdefault(y, dict(place=place, prefix_odd=odd, prefix_carry=carry))
        if place < length:
            bit = word[place]
            if bit:
                carry = 3 * carry + (1 << place)
                odd += 1
    if not candidates:
        raise RuntimeError('candidates')
    checked = []
    for y, construction in candidates.items():
        result = match(n, y, length + 3000, length)
        if not result['matched'] >= length:
            raise RuntimeError("result['matched'] >= length")
        if not result['marked'] is not None:
            raise RuntimeError("result['marked'] is not None")
        if not result['marked']['extra'] <= 1:
            raise RuntimeError("result['marked']['extra'] <= 1")
        checked.append(dict(source=y, construction=construction, **result))
    checked.sort(key=lambda r: (-r['matched'], r['source']))
    first_bad = min((r['matched'] for r in checked))
    out = dict(label=label, input_word=list(word), input_macros=tape, original_source=n, source_bits=n.bit_length(), prescribed_input_length=length, paid_candidates=len(candidates), all_failed=all((r['failure'] != 'cap' for r in checked)), earliest_failure=first_bad, longest=checked[0]['matched'], best=checked[:4], exact_candidates=checked)
    print(label, 'bits', n.bit_length(), 'paid', len(candidates), 'prescribed', length, 'first_failure', first_bad, 'best', out['longest'], 'all_failed', out['all_failed'], flush=True)
    return out

def main():
    tape = json.loads((BASE / 'evidence/assets/first_filter_fixture.json').read_text())['input_word']
    results = [scan('fixture8', tape[:8]), scan('fixture32', tape[:32]), scan('thue_morse64', [i.bit_count() % 2 for i in range(64)])]
    cycles = [(1, 3, 8, 4, 2), (13, 33, 83, 208, 104, 52, 26)]

    def q(x):
        return (5 * x + 1) // 2 if x % 2 else x // 2
    for cycle in cycles:
        if not all((q(x) == cycle[(j + 1) % len(cycle)] for j, x in enumerate(cycle))):
            raise RuntimeError('all((q(x) == cycle[(j + 1) % len(cycle)] for j, x in enumerate(cycle)))')
    controls = []
    cycle_states = set(sum((list(c) for c in cycles), []))
    for seed in range(1, 7):
        x, trace = (seed, [seed])
        while x not in cycle_states:
            x = q(x)
            trace.append(x)
            if not len(trace) < 30:
                raise RuntimeError('len(trace) < 30')
        controls.append(trace)
    output = dict(results=results, quinary_cycles=cycles, quinary_smaller_than_seven=controls)
    (OUTPUT / 'zero_insertion.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()

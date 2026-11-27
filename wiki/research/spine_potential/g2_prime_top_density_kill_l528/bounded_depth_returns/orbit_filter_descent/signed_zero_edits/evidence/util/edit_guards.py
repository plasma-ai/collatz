"""Tests of zero-insertion deadlines and a guarded signed-zero-edit consumer.

Checks use actual integer pairs and the already proved phase map. Finite
envelope tests are explicitly truncated; the all-future lemma is a prose proof.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import importlib.util
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zero_insertion', HERE / 'zero_insertion.py')
zero = importlib.util.module_from_spec(spec)
spec.loader.exec_module(zero)

def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2

def deadlines():
    counts = {}
    for a in (3, 5):
        intervals = matched = 0
        for n in range(2, 181):
            for m in range(1, n):
                x, y, t, j = (n, m, 0, 0)
                last_t, last_x = (0, n)
                segment_difference = n - m
                segment_start = 0
                for _ in range(100):
                    if x % 2 != y % 2:
                        val = (segment_difference & -segment_difference).bit_length() - 1
                        if not t - segment_start == val:
                            raise RuntimeError('t - segment_start == val')
                        intervals += 1
                        if not x % 2:
                            break
                        while not y % 2:
                            y //= 2
                            j += 1
                        last_t, last_x = (t, x)
                        segment_difference = x - y
                        segment_start = t
                    if not (x % 2 == y % 2 and 0 < y < x):
                        raise RuntimeError('x % 2 == y % 2 and 0 < y < x')
                    x, y = (step(x, a), step(y, a))
                    t += 1
                    matched += 1
                    if not 1 << t - last_t < last_x:
                        raise RuntimeError('1 << t - last_t < last_x')
        counts[str(a)] = dict(pairs=179 * 180 // 2, matched_steps=matched, reset_intervals=intervals)
    return counts

def depths(word):
    d = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        d[i] = d[i + 1] + 1 if word[i] else 0
    return d

def envelopes(word):
    d = depths(word)
    D = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        D[i] = max(3 * d[i], D[i + 1] - 2)
    return D

def compare(e, f, V):
    p = [i for i, b in enumerate(e) if b]
    q = [i for i, b in enumerate(f) if b]
    if not len(p) == len(q):
        raise RuntimeError('len(p) == len(q)')
    sigma = [None] * (len(e) + 1)
    previous_p = previous_q = -1
    positive = negative = 0
    deleted = []
    for pk, qk in zip(p + [len(e)], q + [len(f)]):
        g = pk - previous_p - 1
        h = qk - previous_q - 1
        positive += max(0, h - g)
        negative += max(0, g - h)
        if g and h == 0 and (previous_p >= 0) and (pk < len(e)):
            start = previous_p
            while start and e[start - 1]:
                start -= 1
            left = previous_p - start + 1
            right = depths(e)[pk]
            deleted.append([previous_p, pk, left, right])
        for t in range(previous_p + 1, pk):
            sigma[t] = previous_q + min(t - previous_p, h + 1)
        sigma[pk] = qk
        previous_p, previous_q = (pk, qk)
    lag = [s - t for t, s in enumerate(sigma)]
    maximum = lag[0]
    C = 0
    for k in lag:
        C = max(C, maximum - k)
        maximum = max(maximum, k)
    safe = all((left <= V and right <= V for _, _, left, right in deleted))
    if safe:
        de, df = (depths(e), depths(f))
        for pk, qk in zip(p, q):
            if not df[qk] <= max(de[pk], (C + 1) * V):
                raise RuntimeError('df[qk] <= max(de[pk], (C + 1) * V)')
        E, F = (envelopes(e), envelopes(f))
        for t, s in enumerate(sigma):
            if not F[s] <= max(E[t] + 2 * C, 3 * (C + 1) * V):
                raise RuntimeError('F[s] <= max(E[t] + 2 * C, 3 * (C + 1) * V)')
    return dict(input_length=len(e), output_length=len(f), inserted=positive, deleted=negative, lag_min=min(lag), lag_max=max(lag), drawdown=C, guard_passes=safe, whole_gap_deletions=deleted)

def main():
    source = json.loads((zero.BASE / 'evidence/assets/first_filter_fixture.json').read_text())
    tape = source['input_word']
    xs = zero.exact.literal_x_chain(tape)
    n = xs[0]
    b = (17 * n - 55 - 20 * tape[0]) // 32
    if not (0 < b < n and 32 * b == 17 * n - 55 - 20 * tape[0]):
        raise RuntimeError('0 < b < n and 32 * b == 17 * n - 55 - 20 * tape[0]')
    length = 7 * (len(tape) - 1)
    e = []
    f = []
    x = n
    y = b
    for _ in range(length):
        e.append(x % 2)
        f.append(y % 2)
        x = step(x)
        y = step(y)
    phase = compare(e, f, 3)
    if not (phase['guard_passes'] and phase['inserted'] and phase['deleted']):
        raise RuntimeError("phase['guard_passes'] and phase['inserted'] and phase['deleted']")
    extended = []
    odd = 0
    for bit in f:
        extended.append(bit)
        if bit:
            odd += 1
            if int(odd ** 0.5) ** 2 == odd:
                extended.append(0)
    growing = compare(e, extended, 3)
    if not growing['guard_passes']:
        raise RuntimeError("growing['guard_passes']")
    deep_input = [1] * 8 + [0] + [1] * 8 + [0]
    deep_output = [0] + [1] * 16 + [0]
    poison = compare(deep_input, deep_output, 3)
    if not (not poison['guard_passes'] and poison['drawdown'] == 1):
        raise RuntimeError("not poison['guard_passes'] and poison['drawdown'] == 1")
    if not envelopes(deep_output)[0] > max(envelopes(deep_input)[0] + 2, 18):
        raise RuntimeError('envelopes(deep_output)[0] > max(envelopes(deep_input)[0] + 2, 18)')

    def phase_value(seed, a, c):
        orbit = [seed]
        for _ in range(5):
            orbit.append(step(orbit[-1], a, c))
        return orbit[0] + orbit[1] + orbit[2] - orbit[4] - orbit[5]
    controls = dict(signed=[phase_value(s, 3, -1) for s in (5, 7, 10)], quinary=phase_value(7, 5, 1))
    if not controls == dict(signed=[5, 7, 10], quinary=-53):
        raise RuntimeError('controls == dict(signed=[5, 7, 10], quinary=-53)')
    result = dict(deadlines=deadlines(), literal_phase=phase, formal_growing_lag=growing, deep_guard_counterexample=poison, controls=controls)
    (OUTPUT / 'edit_guards.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k in ('deadlines', 'controls')}, indent=2))
    for key in ('literal_phase', 'formal_growing_lag', 'deep_guard_counterexample'):
        print(key, {k: v for k, v in result[key].items() if k != 'whole_gap_deletions'})
if __name__ == '__main__':
    main()

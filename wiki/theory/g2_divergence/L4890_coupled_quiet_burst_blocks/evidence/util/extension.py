"""Replay the retained length-30 extension and its exact source payment."""

import json
from pathlib import Path
from .blocks import T, step, residue, orbit, envelope

ASSET = Path(__file__).resolve().parent.parent / 'assets'
expected = json.loads((ASSET / 'extension_30.json').read_text())


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def replay(state, word):
    a, c = state
    states, fs = [(a, c)], []
    for e in map(int, word):
        a, c, f = step(a, c, e)
        states.append((a, c))
        fs.append(str(f))
    return (a, c), ''.join(fs), states


def ordinary_source(word):
    return residue(list(map(int, word)))


trajectory, envelopes = orbit, envelope

stages = json.loads((ASSET / 'accepted_blocks.json').read_text())['stages']
old = json.loads((ASSET / 'ordinary_control.json').read_text())
row = expected['stage']
p, ell, ew, fw = row['p'], row['ell'], row['e'], row['f']
a0, c0 = stages[-1]['a_end'], stages[-1]['c_end']
(a, c), forced, states = replay((a0, c0), ew)
require(forced == fw and len(ew) == p + ell, 'word replay')
require(p <= 5 * ell // 4 and ew[p:] == '1' * ell, 'preparation price and burst')
require(states[p][0] == 3 and fw[0] == '0', 'burst entry and leading zero')
require(all(abs(a) <= 3 and c < 0 for a, c in states), 'whole band and sign')
run = score = start = 0
for i, f in enumerate(fw):
    if f == '1':
        if run == 0:
            start = i
        run += 1
        score = max(score, 3 * run - 2 * start)
    else:
        run = 0
require(score <= 12 and abs(c) >= abs(c0) * 8, 'quiet score and growth')
require(not (a == -3 and c & 1), 'next leading-zero availability')
newrow = {
    'ell': ell,
    'p': p,
    'a_start': a0,
    'c_start': c0,
    'a_end': a,
    'c_end': c,
    'quiet_score': score,
    'e': ew,
    'f': fw,
    'min_abs_c_after_start': min(abs(cc) for _, cc in states),
}
oldword = ''.join(r['e'] for r in stages)
newword = oldword + ew
oldres, newres = ordinary_source(oldword), ordinary_source(newword)
lift, rem = divmod(newres - oldres, 2 ** len(oldword))
require(rem == 0 and lift >= 0, 'nested original lift')


def state_after(h, t):
    x, y, a = T(2 * h + 1), h, 1
    for _ in range(t):
        a += (x & 1) - (y & 1)
        x, y = T(x), T(y)
    return x, y, a


def fixed_continuation(h, t):
    x, y, a = state_after(h, t)
    c = 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)
    require((a, c) == (a0, c0), 'fixed source terminal carry')
    ee, ff, labels = '', '', [a]
    carries = [c]
    for _ in range(67):
        e, f = y & 1, x & 1
        a += f - e
        x, y = T(x), T(y)
        c = 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)
        ee += str(e)
        ff += str(f)
        labels.append(a)
        carries.append(c)
    hits = []
    for pp in range(38):
        end = pp + 30
        if labels[pp] != 3 or ee[pp:end] != '1' * 30 or ff[0] != '0':
            continue
        if any(abs(aa) > 3 for aa in labels[: end + 1]) or any(
            cc >= 0 for cc in carries[: end + 1]
        ):
            continue
        rr = sc = rs = 0
        for i, f in enumerate(ff[:end]):
            if f == '1':
                if not rr:
                    rs = i
                rr += 1
                sc = max(sc, 3 * rr - 2 * rs)
            else:
                rr = 0
        if (
            sc <= 12
            and abs(carries[end]) >= 8 * abs(c0)
            and not (labels[end] == -3 and carries[end] & 1)
        ):
            hits.append(pp)
    mismatch = next(
        (
            i
            for i, (actual, prescribed) in enumerate(zip(ee, ew))
            if actual != prescribed
        ),
        None,
    )
    return {
        'admissible_preparation_lengths': hits,
        'first_extension_disagreement': mismatch,
        'first_band_exit': next(
            (i for i, aa in enumerate(labels) if abs(aa) > 3), None
        ),
        'actual_next_output': ee,
    }


fixed = {
    'bare_least_representative': fixed_continuation(oldres, len(oldword)),
    'retained_895_bit_original': fixed_continuation(
        old['half_source'], 14 + len(oldword)
    ),
}

# Keep the same 14-letter original padding. Pick one of six lifts to
# pay n=1 mod3 and a terminating next X zero, and then check both FULL futures.
word = '1' * 14 + newword
fs = '1' * 14 + ''.join(r['f'] for r in stages) + fw
hbase, modulus = ordinary_source(word), 2 ** len(word)
selected = None
for k in range(6):
    h = hbase + k * modulus
    n = 2 * h + 1
    if n % 3 != 1:
        continue
    x, y, a_end = state_after(h, len(word))
    if x % 2 == 0:
        selected = h, n, k
        break
require(selected is not None, 'native next zero and ternary lift')
h, n, k = selected
x, y, a = T(n), h, 1
floor = n
_, prescribed_f, all_states = replay((1, 0), word)
require(prescribed_f == fs, 'complete forced input')
for clock, (e, f) in enumerate(zip(word, fs)):
    require((x & 1, y & 1) == (int(f), int(e)), 'one ordinary full prefix')
    actual_c = 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)
    require((a, actual_c) == all_states[clock], 'ordinary carry and prefix')
    floor = min(floor, x)
    a += int(f) - int(e)
    x, y = T(x), T(y)
floor = min(floor, x)
require(
    (a, 3 ** max(-a, 0) * (x + 1) - 3 ** max(a, 0) * (y + 1)) == all_states[-1],
    'terminal ordinary carry',
)
require(floor >= n, 'whole original forward floor')
nx, hy = trajectory(n), trajectory(h)
dx, dy = envelopes(nx), envelopes(hy)
cuts, t = [], 14
for r in stages + [newrow]:
    cuts.append(
        {'ell': r['ell'], 'pair_clock': t, 'full_D_X': dx[t + 1], 'full_D_Y': dy[t]}
    )
    t += r['p'] + r['ell']
out = {
    'stage': newrow,
    'bare_prefix_lengths': [len(oldword), len(newword)],
    'least_original_half_source_lift': lift,
    'least_half_source_bit_lengths': [oldres.bit_length(), newres.bit_length()],
    'stabilized_at_this_extension': lift == 0,
    'old_fixed_continuations': fixed,
    'new_ordinary': {
        'n': n,
        'h': h,
        'n_bits': n.bit_length(),
        'lift': k,
        'pair_prefix_length': len(word),
        'whole_forward_floor': floor >= n,
        'n_first_one_clock': nx.index(1),
        'h_first_one_clock': hy.index(1),
        'all_full_input_cut_depths_at_most_12': all(r['full_D_X'] <= 12 for r in cuts),
        'cuts': cuts,
    },
}
require(out == expected, 'retained extension, exact source and complete cut depths')

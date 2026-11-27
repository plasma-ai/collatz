"""Fully charged grouping with slowly growing prefix multipliers.

Exact gaps g_i=floor(log2(3^d_i))-d_i-1 make each full-block
multiplier lie strictly between 2 and 4. The other family subtracts
ceil(sqrt(d_i)) instead. No floating point determines a word.
"""
from local_checks import require
from selector_test import *
import prefix_blocks as PB
from math import isqrt

def make(kind, count=180, prefix=None):
    prefix = prefix or []
    word = list(prefix)
    O = sum(word)
    ats = []
    for i in range(count):
        d = 16 + i
        tax = 1 if kind == 'onebit' else isqrt(d - 1) + 1
        g = (3 ** d).bit_length() - 1 - d - tax
        require(1 <= g < d, '1 <= g < d')
        require(1 << d + g + tax < 3 ** d < 1 << d + g + tax + 1, '1 << d + g + tax < 3 ** d < 1 << d + g + tax + 1')
        ats.append(dict(i=i, t=len(word), J=O, d=d, g=g, tax=tax))
        word.extend([1] * d + [0] * g)
        O += d
    return (word, ats)

def run(kind, prefix_label, ends=(9, 12, 16, 20, 28)):
    prefix = [] if prefix_label == 'none' else PB.orbit_prefix(63728127, 128)
    word, ats = make(kind, prefix=prefix)
    raw = raw_anchors(word, ats, max(ends))
    require(all((r['good'] for r in raw)), "all((r['good'] for r in raw))")
    O = E = 0
    carry = F(0)
    for a in ats[:max(ends) + 1]:
        O += a['d']
        E += a['g']
        Ap = F(3 ** O, 1 << O + E)
        require(Ap > 2 ** (a['i'] + 1), "Ap > 2 ** (a['i'] + 1)")
        carry += (1 - F(1, 1 << a['g'])) / Ap
    require(carry < 1, 'carry < 1')
    limit = ats[max(ends) + 2]['J'] + 100
    f = cs.word_coefficients(word, limit + 1)
    schedule = J.B8.normal_schedule(f, limit)
    start = 8
    left = max((N for N in schedule if DB.horizon(f, N) <= ats[start]['t']))
    print('start', kind, prefix_label, start, left, flush=True)
    old = DB.setup(word, left)
    out = []
    for end in ends:
        right = min((N for N in schedule if DB.horizon(f, N) >= ats[end]['t'] + ats[end]['d']))
        print('setup', kind, prefix_label, end, right, flush=True)
        new = DB.setup(word, right)
        selected = raw[start:end]
        block_log_multiplier = log2(3) * (ats[end]['J'] - ats[start]['J']) - (ats[end]['t'] - ats[start]['t'])
        row = V.record(kind + '_' + prefix_label, old, new, dict(start=start, end=end, phase_mass=sum((r['phase_drop'] for r in selected)), depth_mass=sum((r['d'] for r in selected)), last_short_ratio=str(selected[-1]['local_fraction']), block_log_multiplier=block_log_multiplier, log_old_pair_gain=J.lg(old['pair_gain']), log_new_pair_gain=J.lg(new['pair_gain']), original_prefix=''.join(map(str, prefix)), exact_gaps=[a['g'] for a in ats[:end + 1]]))
        out.append(row)
        (HERE / (kind + '_' + prefix_label + '_critical.json')).write_text(json.dumps(out, indent=2) + '\n')
    print('all critical grouped checks passed', kind, prefix_label, flush=True)
if __name__ == '__main__':
    kind, label = sys.argv[1:3]
    run(kind, label)

"""First tests of the short good-reset selector at the original bank.

All large integers and norms are exact. Logs are display only. These formal
words are not asserted to be the word of any one positive integer.
"""
from local_checks import require
from pathlib import Path
import sys
import json
import os
from fractions import Fraction as F
from math import gcd, log2
SCRIPT = Path(__file__).resolve().parent
ROOT = next((p for p in SCRIPT.parents if (p / 'pyproject.toml').is_file()))
HERE = SCRIPT.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
UTIL = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/util'
sys.path.insert(0, str(UTIL))
import deep_blocks as DB
import guarded_transport as G
import block_variation as V
cs, J = (G.cs, G.J)

def val(n, p):
    n = abs(n)
    require(n, 'n')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def word_data(kind, count=160):
    if kind in ('tm', 'burst'):
        return DB.make_word(kind, count)
    if kind == 'plateau':
        ds = [8] * 96 + [9 + i for i in range(count)]
    else:
        raise ValueError(kind)
    word, anchors = ([], [])
    O = 0
    for i, d in enumerate(ds):
        anchors.append(dict(i=i, t=len(word), J=O, d=d))
        word += [1] * d + [0]
        O += d
    return (word, anchors)

def raw_anchors(word, anchors, upto):
    """F_c(s)=2^c (x_c(s)+1)=3^J*s+B, and complete resets."""
    by_t = {a['t']: a for a in anchors}
    B, O, raw = (1, 0, [])
    for t, bit in enumerate(word):
        if t in by_t:
            a = by_t[t]
            require(O == a['J'], "O == a['J']")
            raw.append(dict(a, slope=3 ** O, constant=B))
        if bit:
            B *= 3
            O += 1
        else:
            B += 1 << t
    out = []
    for old, new in zip(raw, raw[1:]):
        if old['i'] > upto:
            break
        d, dn = (old['d'], new['d'])
        e = old['t'] + d
        D = new['J'] - old['J']
        gap = new['t'] - e
        K = gap + dn
        A, rem = divmod(new['constant'] - 3 ** D * old['constant'], 1 << e)
        require(rem == 0 and A > 0 and A & 1, 'rem == 0 and A > 0 and A & 1')
        nu = val(A, 3)
        good = 32 * (D - nu) > d
        common = gcd(new['slope'], new['constant'])
        if good:
            require(common == 3 ** nu, 'common == 3 ** nu')
        z = (new['slope'] // common, new['constant'] // common)
        if good:
            require(z[0] % 3 == 0 and z[1] % 3 != 0 and z[0] & 1, 'z[0] % 3 == 0 and z[1] % 3 != 0 and z[0] & 1')
        h = new['t'] + dn
        src = cs.word_source(word, h + 16)
        exact_nu = val((z[0] * src + z[1]) % (1 << h + 16), 2)
        require(exact_nu == h, 'exact_nu == h')
        out.append(dict(i=old['i'], d=d, dn=dn, gap=gap, D=D, K=K, L=d + K, A_hex=hex(A), phase_drop=D - nu, ternary_content=nu, good=good, source_time=new['t'], full_precision=h, local_fraction=F(d + K, h - anchors[0]['t'] - anchors[0]['d']), raw_z=z, original_slope_log=log2(z[0]), universal_anchor_gain_upper_log=h - log2(z[0]), primitive_root_negative=z[0] * z[1] > 0, full_gcd_hex=hex(common)))
    return out

def serial(r):
    return {k: [hex(x) for x in v] if k == 'raw_z' else str(v) if isinstance(v, F) else v for k, v in r.items()}

def run(kind, indices, full_indices):
    word, anchors = word_data(kind)
    raw = raw_anchors(word, anchors, max(indices))
    Nmax = anchors[max(indices) + 2]['J'] + 100
    if kind == 'plateau':
        Nmax *= 2
    f = cs.word_coefficients(word, Nmax + 1)
    print('schedule', kind, Nmax, flush=True)
    schedule = J.B8.normal_schedule(f, Nmax)
    hs = {N: DB.horizon(f, N) for N in schedule}
    cuts = {}
    records, blocks = ([], [])
    for i in indices:
        r = dict(raw[i])
        H = r['full_precision']
        left = max((N for N in schedule if hs[N] <= H))
        right = min((N for N in schedule if hs[N] > H))
        r.update(normal_below=left, below_H=hs[left], normal_above=right, above_H=hs[right], normal_time_gap=hs[right] - hs[left], lost_precision=H - hs[left])
        if i in full_indices:
            for N in (left, right):
                if N not in cuts:
                    print('setup', kind, i, N, flush=True)
                    cuts[N] = DB.setup(word, N)
            S, T = (cuts[left], cuts[right])
            require(S and T and (S['H'] == hs[left]) and (T['H'] == hs[right]), "S and T and (S['H'] == hs[left]) and (T['H'] == hs[right])")
            lift = G.lift_record(S, r['raw_z'], G.image_data(S))
            require(lift['guard'] and lift['odd_slope'] and (not lift['actual_root']), "lift['guard'] and lift['odd_slope'] and (not lift['actual_root'])")
            require(lift['nu'] == H, "lift['nu'] == H")
            require(J.norms.cost(S, r['raw_z']) >= abs(r['raw_z'][0]), "J.norms.cost(S, r['raw_z']) >= abs(r['raw_z'][0])")
            require(S['H'] <= H, "S['H'] <= H")
            r.update(full_lift=lift, log_optimal_pair_gain=J.lg(S['pair_gain']))
            blocks.append(V.record(kind, S, T, dict(selector_index=i, phase_drop=r['phase_drop'], local_fraction=str(r['local_fraction']))))
        records.append(serial(r))
        print('row', kind, i, 'short', float(r['local_fraction']), 'phase', r['phase_drop'], 'raw_margin_bound', round(r['universal_anchor_gain_upper_log'], 3), 'normal_gap', r['normal_time_gap'], flush=True)
        (HERE / (kind + '_selector.json')).write_text(json.dumps(dict(rows=records, blocks=blocks), indent=2) + '\n')
    return (records, blocks)
if __name__ == '__main__':
    kind = sys.argv[1]
    if kind == 'tm':
        run(kind, (12, 20, 40), (12, 20))
    elif kind == 'burst':
        run(kind, (4, 8, 16), (4, 8))
    elif kind == 'plateau':
        run(kind, (12, 40, 80, 95, 100), ())
    else:
        raise ValueError(kind)
    print('exact assertions passed', kind, flush=True)

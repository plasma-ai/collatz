"""Check finite-word quantifiers and actual pd windows after a fixed integer prefix."""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from slack import DB, G, V, J, cs, S

def orbit(M):
    w, x = ([], M)
    while x != 1:
        require(len(w) < 10000, 'len(w) < 10000')
        bit = x & 1
        w.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return w

def extension(M):
    prefix = orbit(M)
    w = prefix[:]
    tail_anchor = len(w)
    for d in range(16, 140):
        w += [1] * d + [0]
    return (w, len(prefix), tail_anchor)

def pd_anchors(w, P):
    depths = [0] * len(w)
    for i in range(len(w) - 2, -1, -1):
        if w[i]:
            depths[i] = depths[i + 1] + 1
    score = [3 * d - 2 * t for t, d in enumerate(depths)]
    maximum = -10 ** 9
    pd = set()
    for i in range(len(w) - 1, -1, -1):
        maximum = max(maximum, score[i])
        if score[i] == maximum:
            pd.add(i)
    anchors = []
    Jodd = 0
    for t, b in enumerate(w):
        if b and (not t or not w[t - 1]) and (t in pd):
            anchors.append(dict(i=len(anchors), t=t, J=Jodd, d=depths[t]))
        Jodd += b
    return (anchors, pd)

def run(M, n, ms):
    w, P, tail = extension(M)
    anchors, pd = pd_anchors(w, P)
    rows = S.raw_anchors(w, anchors, len(anchors) - 5)
    old = DB.setup(w, n)
    require(old and old['H'] <= P, "old and old['H'] <= P")
    actual_prefix = cs.word_source(w, P)
    require(actual_prefix == M % (1 << P), 'actual_prefix == M % (1 << P)')
    rec = dict(M=M, prefix_length=P, tail_anchor=tail, oldN=n, oldH=old['H'], prefix_pd_anchors=[a for a in anchors if a['t'] < P], records=[])
    for m in ms:
        new = DB.setup(w, m)
        if new is None:
            print('nonnormal', M, m, flush=True)
            continue
        complete = [r for r in rows if r['source_time'] - r['d'] - r['gap'] >= old['H'] and r['source_time'] + r['dn'] <= new['H'] and r['good']]
        parities = [[r for r in complete if r['i'] % 2 == b] for b in (0, 1)]
        group = max(parities, key=lambda rr: sum((r['phase_drop'] for r in rr)))
        data = V.record('prefixaudit_' + str(M), old, new, {})
        data.update(phase_mass=sum((r['phase_drop'] for r in group)), selected_depths=[r['d'] for r in group], disjoint_windows=len(group), inside_integer_prefix=new['H'] <= P, least_realizer=str(new['rho'] or 1 << new['H']))
        p, _ = G.guarded_chart(old)
        q, _ = G.guarded_chart(new)
        C = F(*[int(h, 16) for h in data['exact_C']])
        rho = new['rho'] or 1 << new['H']
        gamma = rho + 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in new['f'].items() if j <= new['n']))
        require(new['pair_gain'] <= gamma, "new['pair_gain'] <= gamma")
        require(C >= old['pair_gain'] / gamma, "C >= old['pair_gain'] / gamma")
        if new['H'] <= P:
            require(new['rho'] == M % (1 << new['H']), "new['rho'] == M % (1 << new['H'])")
        rec['records'].append(data)
        print('mass', data['phase_mass'], 'depths', data['selected_depths'], 'actual', data['inside_integer_prefix'], flush=True)
        (HERE / ('prefix_' + str(M) + '.json')).write_text(json.dumps(rec, indent=2) + '\n')
    return rec
if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), list(map(int, sys.argv[3:])))

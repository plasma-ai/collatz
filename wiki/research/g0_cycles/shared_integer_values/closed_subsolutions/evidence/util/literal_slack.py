"""Search an actual literal descent by repairing the critical floor-cycle slack.

Every phase and closing label is retained. The finite window is not a supplier.
"""
from .common import ASSETS, OUTPUT, require
import json
from array import array
from pathlib import Path
HERE = Path(__file__).resolve().parent

def repair(e, z, W, forcing=None, pointwise=True):
    k = len(e)
    if forcing is None:
        forcing = [1] * k
    raw = [3 * z[i] + forcing[i] - (z[(i + 1) % k] << v) for i, v in enumerate(e)]
    levels = (max(raw) + (W << max(e))).bit_length()
    size = (W + 1) * levels
    maps = {}
    for i in range(k):
        key = (e[i - 1], e[i], raw[i], forcing[i] if pointwise else 1)
        if key in maps:
            continue
        prev, v, base, minimum = key
        edges = []
        for di in range(W + 1):
            for dj in range(W + 1):
                r = base - 3 * di + (dj << v)
                if r < minimum or r & r - 1:
                    continue
                t = r.bit_length() - 1
                for tprev in range(levels):
                    if prev + t - tprev >= 1:
                        edges.append((di * levels + tprev, dj * levels + t))
        maps[key] = edges
    reach = [1 << j for j in range(size)]
    for i in range(k):
        nxt = [0] * size
        for a, b in maps[e[i - 1], e[i], raw[i], forcing[i] if pointwise else 1]:
            nxt[b] |= reach[a]
        reach = nxt
        if not any(reach):
            return (dict(W=W, exists=False, first_empty_phase=i), None)
    roots = [j for j in range(size) if reach[j] >> j & 1]
    if not roots:
        return (dict(W=W, exists=False, first_empty_phase=None), None)
    root = roots[0]
    reach = {root}
    parents = []
    for i in range(k):
        par = array('h', [-1]) * size
        for a, b in maps[e[i - 1], e[i], raw[i], forcing[i] if pointwise else 1]:
            if a in reach and par[b] < 0:
                par[b] = a
        parents.append(par)
        reach = {j for j in range(size) if par[j] >= 0}
    require(root in reach, 'failed exact check: root in reach')
    states = [root]
    for par in reversed(parents):
        states.append(par[states[-1]])
    states.reverse()
    require(states[0] == states[-1], 'failed exact check: states[0] == states[-1]')
    loss = []
    zz = []
    for i in range(k):
        di, prior = divmod(states[i], levels)
        dj, t = divmod(states[i + 1], levels)
        zz.append(z[i] - di)
        loss.append(1 << t)
        require(raw[i] - 3 * di + (dj << e[i]) == 1 << t, 'failed exact check: raw[i] - 3 * di + (dj << e[i]) == 1 << t')
        require(e[i - 1] + t - prior >= 1, 'failed exact check: e[i - 1] + t - prior >= 1')
    changed = [e[i] + loss[(i + 1) % k].bit_length() - loss[i].bit_length() for i in range(k)]
    require(min(zz) > 0 and min(changed) >= 1 and (sum(changed) == sum(e)), 'failed exact check: min(zz) > 0 and min(changed) >= 1 and (sum(changed) == sum(e))')
    require(all((3 * zz[i] + forcing[i] - (zz[(i + 1) % k] << e[i]) == loss[i] for i in range(k))), 'failed exact check: all((3 * zz[i] + forcing[i] - (zz[(i + 1) % k] << e[i]) == loss[i] for i in range(k)))')
    return (dict(W=W, exists=True, states=size, min_z=min(zz), max_z=max(zz), changed_labels=sum((v != w for v, w in zip(e, changed)))), dict(z=zz, r=loss, eprime=changed))

def main():
    from .floor_cycles import source
    from fractions import Fraction
    old = [2, 5, 1, 1, 1, 1, 1, 1]
    oldk = 8
    oldE = sum(old)
    T = [(i * oldE + oldk - 1) // oldk for i in range(oldk + 1)]
    eps0 = [T[i + 1] - T[i] for i in range(oldk)]
    s = 0
    f0 = []
    for i, v in enumerate(old):
        f0.append(1 << s - T[i])
        s += v
    u0 = [13, 9, 6, 12, 10, 8, 12, 9]
    check, w = repair(eps0, u0, 0, f0, pointwise=False)
    require(check['exists'] and w['z'] == u0 and (w['r'] == [4, 4, 2, 4, 2, 2, 2, 2]), "failed exact check: check['exists'] and w['z'] == u0 and (w['r'] == [4, 4, 2, 4, 2, 2, 2, 2])")
    d, n = source(old)
    dd, nn = source(w['eprime'])
    require(d == dd, 'failed exact check: d == dd')
    oldy = [Fraction(t, d) for t in n]
    newy = [Fraction(f0[i] * oldy[i] - u0[i], w['r'][i]) for i in range(oldk)]
    require(max(newy) < max(oldy), 'failed exact check: max(newy) < max(oldy)')
    require(newy == [Fraction(t,dd) for t in nn], 'same closed literal return at every phase')
    require([str(max(oldy)),str(max(newy))] == ['12889/233','4201/233'],
            'the calibrated original maximum decrease')
    calibration = dict(result=check, f=f0, u=u0, eprime=w['eprime'], maxima=list(map(str, [max(oldy), max(newy)])))
    (OUTPUT / 'literal_slack_calibration.json').write_text(json.dumps(calibration, indent=2) + '\n')
    print('KNOWN RETURN', calibration, flush=True)
    k, E = (47468, 75235)
    marks = [int(i in {1, 5, 6, 11}) for i in range(k)]
    e = [(E * (i + 1) + k - 1) // k - (E * i + k - 1) // k + marks[(i + 1) % k] - marks[i] for i in range(k)]
    z = json.loads((ASSETS / 'critical_floor.json').read_text())
    reports = []
    for width in (0, 1, 2, 4, 8, 16):
        result, witness = repair(e, z, width)
        reports.append(result)
        print(result, flush=True)
        if witness:
            (OUTPUT / 'literal_slack_witness.json').write_text(json.dumps(witness) + '\n')
            break
    (OUTPUT / 'literal_slack.json').write_text(json.dumps(reports, indent=2) + '\n')
    eps = [(E * (i + 1) + k - 1) // k - (E * i + k - 1) // k for i in range(k)]
    f = [1 + v for v in marks]
    u = [a * b for a, b in zip(f, z)]
    balanced = []
    for width in (2, 4, 8, 16):
        result, witness = repair(eps, u, width, f)
        balanced.append(result)
        print('BALANCED', result, flush=True)
        if witness:
            (OUTPUT / 'balanced_slack_witness.json').write_text(json.dumps(witness) + '\n')
            break
    (OUTPUT / 'balanced_slack.json').write_text(json.dumps(balanced, indent=2) + '\n')
    relaxed = []
    for width in (2, 4, 8, 16):
        result, witness = repair(eps, u, width, f, pointwise=False)
        relaxed.append(result)
        print('GLOBAL RANK', result, flush=True)
        if witness:
            (OUTPUT / 'global_rank_slack_witness.json').write_text(json.dumps(witness) + '\n')
            break
    (OUTPUT / 'global_rank_slack.json').write_text(json.dumps(relaxed, indent=2) + '\n')
    for rows, expected in [(reports,[0,0,2,2,5,8]),(balanced,[2,2,6,8]),(relaxed,[2,2,16,19])]:
        require(not any(row['exists'] for row in rows) and
                [row['first_empty_phase'] for row in rows] == expected,
                'complete stated finite correction window failures')
if __name__ == '__main__':
    main()

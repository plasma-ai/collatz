"""A direct finite-path test of the proposed unit non-reversal lemma.

An odd input bound is a discovery bound only. There is no bound on normalized
row size or on H beyond the necessary H <= a-t. Every retained hit is replayed.
"""

from collections import defaultdict
from .arithmetic import require as need


def odd_path(n, t):
    values, word, E = [n], [], 0
    for _ in range(t):
        z = 3 * n + 1
        e = (z & -z).bit_length() - 1
        n = z >> e
        word.append(e)
        values.append(n)
        E += e
        if n == 1:
            return None
    return n, E, values, word


def cell(t, a, bound):
    xs, ys = defaultdict(list), defaultdict(list)
    matches = 0
    for n in range(3, bound + 1, 2):
        path = odd_path(n, t)
        if path is None:
            continue
        end, E = path[:2]
        H = abs(E - a)
        if H == 0 or H > a - t:
            continue
        if E > a:
            key = (H, n - (end << H))
            xs[key].append((n, end))
        else:
            key = (H, end - (n << H))
            ys[key].append((n, end))
    for key in xs.keys() & ys.keys():
        H = key[0]
        for x, xt in xs[key]:
            for y, yt in ys[key]:
                matches += 1
                P, Q, PP, QQ = x, y << H, xt << H, yt
                if P + Q != PP + QQ:
                    raise AssertionError('hashing encodes exact sum closure')
                if (P - Q) * (PP - QQ) < 0:
                    xp, yp = odd_path(x, t), odd_path(y, t)
                    return dict(t=t, a=a, bound=bound, matches=matches,
                                H=H, endpoints=[P, Q, PP, QQ],
                                x=xp[2], y=yp[2], u=xp[3], v=yp[3],
                                exchange=PP == Q and QQ == P)
    return dict(t=t, a=a, bound=bound, matches=matches, hit=None)


def check_bounded_paths(data):
    for t, a, matches in data['bounded_seam_cells']:
        rec = cell(t, a, 1_000_001)
        need(rec.get('hit', 'reversal') is None and rec['matches'] == matches,
             'bounded odd-input census, with no conclusion outside that range')


def step(x):
    n = 3 * x + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


def check_pair_traces():
    transitions = {1: (1, 2)}
    for start in range(1, 1000, 2):
        x = start
        while x not in transitions:
            y, e = step(x)
            transitions[x] = (y, e)
            x = y
    # Verify actual termination separately; insertion into the transition
    # table alone would not distinguish a new cycle from a terminating path.
    for start in range(1, 1000, 2):
        seen, x = set(), start
        while x != 1:
            if x in seen:
                raise AssertionError('new cycle in finite discovery inputs')
            seen.add(x)
            x = transitions[x][0]

    tested = 0
    for x0 in range(1, 1000, 2):
        for y0 in range(1, 1000, 2):
            for H in range(1, 7):
                x, y, h, A, i = x0, y0, H, 0, 0
                seen, path = {}, []
                while True:
                    P, Q = x << max(-h, 0), y << max(h, 0)
                    row = dict(i=i, P=P, Q=Q, h=h, A=A)
                    path.append(row)
                    key = (P + Q, abs(h), i % 2)
                    for old in seen.get((P + Q, abs(h), 1 - i % 2), []):
                        if h == -old['h'] and h and (P - Q) * (old['P'] - old['Q']) < 0:
                            raise ValueError('reversed exchanged seam in the finite trace domain')
                    seen.setdefault(key, []).append(row)
                    if x == y:
                        break
                    xn, e = transitions[x]
                    yn, f = transitions[y]
                    alpha = min(max(-h, 0) + e, max(h, 0) + f)
                    x, y, h, A, i = xn, yn, h + f - e, A + alpha, i + 1
                tested += 1
    need(tested == 1_500_000, 'all paired traces in the declared finite input domain')

"""Author targeted full-U segment replacement, with unfrozen cyclic seam.

All source and cut checks are exact. Float logarithms choose proposals only.
The finite height/U bounds are search restrictions, not a coverage assertion.
"""
import argparse
import json
import math
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from discovery import nums, sixfree, primitive, heights


class Graph:
    def __init__(self, H, U):
        self.H, self.U = H, U
        self.forward, self.backward = {}, {}

    def out(self, st):
        if st not in self.forward:
            h, u = st
            ell, r = max(-h, 0), max(h, 0)
            z = 3*u + 2**ell - 2**r
            out = []
            if z:
                for al in range(1, (z & -z).bit_length()):
                    v = z >> al
                    if abs(v) > self.U:
                        continue
                    for hh in range(-self.H, self.H+1):
                        if (v % 2 == 1) != (hh != 0):
                            continue
                        if al + max(-hh, 0)-ell >= 1 and al + max(hh, 0)-r >= 1:
                            out.append(((hh, v), al))
            self.forward[st] = out
        return self.forward[st]

    def prev(self, st):
        if st not in self.backward:
            hh, v = st
            out = []
            for h in range(-self.H, self.H+1):
                ell, r = max(-h, 0), max(h, 0)
                al = max(1, 1+ell-max(-hh, 0), 1+r-max(hh, 0))
                while abs(v)*(2**al) <= 3*self.U + 2**self.H:
                    z = (v << al) - 2**ell + 2**r
                    if z % 3 == 0:
                        u = z//3
                        if u and abs(u) <= self.U and ((u % 2 == 1) == (h != 0)):
                            out.append(((h, u), al))
                    al += 1
            self.backward[st] = out
        return self.backward[st]


def layers(G, start, steps, A, backward=False):
    layer = {(start, 0): 1}
    out = [layer]
    direction = G.prev if backward else G.out
    for k in range(steps):
        nxt = {}
        for (st, tot), count in layer.items():
            for v, al in direction(st):
                ss = tot+al
                if ss+steps-k-1 > A:
                    continue
                key = (v, ss)
                nxt[key] = nxt.get(key, 0)+count
        out.append(nxt)
        layer = nxt
    return out


def segment(G, start, end, L, A, rng):
    k = L//2
    left = layers(G, start, k, A-(L-k))
    right = layers(G, end, L-k, A-k, backward=True)
    mids, weights = [], []
    for (st, a), count in left[-1].items():
        other = right[-1].get((st, A-a))
        if other:
            mids.append((st, a))
            weights.append(count*other)
    if not mids:
        raise ValueError('original segment lost from finite graph')
    middle, a = rng.choices(mids, weights=weights)[0]
    st, total = middle, a
    ls, la = [st], []
    for j in range(k, 0, -1):
        opts, weights = [], []
        for v, al in G.prev(st):
            count = left[j-1].get((v, total-al))
            if count:
                opts.append((v, al))
                weights.append(count)
        v, al = rng.choices(opts, weights=weights)[0]
        ls.append(v)
        la.append(al)
        st, total = v, total-al
    ls.reverse()
    la.reverse()
    rs, ra = [middle], []
    st, total = middle, A-a
    for j in range(L-k, 0, -1):
        opts, weights = [], []
        for v, al in G.out(st):
            count = right[j-1].get((v, total-al))
            if count:
                opts.append((v, al))
                weights.append(count)
        v, al = rng.choices(opts, weights=weights)[0]
        rs.append(v)
        ra.append(al)
        st, total = v, total-al
    return ls + rs[1:], la + ra


def tracks(w):
    N, delta = nums(w)
    hs = heights(w)
    t = len(w)//2
    states = []
    for i in range(t):
        z = (N[i] << max(-hs[i], 0)) - (N[i+t] << max(hs[i], 0))
        if z % delta:
            raise ValueError('source does not have full U')
        states.append((hs[i], z//delta))
    states.append(tuple(-z for z in states[0]))
    al = [w[i] + max(-hs[i], 0)-max(-hs[i+1], 0) for i in range(t)]
    return states, al


def word(states, al):
    w1, w2 = [], []
    for i, a in enumerate(al):
        h, hh = states[i][0], states[i+1][0]
        w1.append(a + max(-hh, 0)-max(-h, 0))
        w2.append(a + max(hh, 0)-max(h, 0))
    return tuple(w1+w2)


def evaluate(w, threshold, priority, expanded=False):
    N, delta = nums(w)
    n, t = len(w), len(w)//2
    vals = {'x':N}
    if expanded:
        hs = heights(w)
        vals['P'] = [N[i] << max(-hs[i], 0) for i in range(n)]
        vals['S'] = [(N[i] << max(-hs[i], 0)) + (N[i+t] << max(hs[i], 0)) for i in range(t)]
    best = None
    for kind, i, j, plus in priority:
        if kind not in vals:
            continue
        z = vals[kind][i]+vals[kind][j] if plus else vals[kind][i]-vals[kind][j]
        if not z:
            continue
        v = sixfree(z)
        if v < threshold:
            return None, (kind, i, j, plus)
        if best is None or v < best[0]:
            best = (v, kind, i, j, plus)
    for kind, values in vals.items():
        for plus in ([False, True] if expanded and kind == 'x' else [False]):
            for i in range(len(values)):
                for j in range(i+1, len(values)):
                    z = values[i]+values[j] if plus else values[i]-values[j]
                    if not z:
                        continue
                    v = sixfree(z)
                    if v < threshold:
                        return None, (kind, i, j, plus)
                    if best is None or v < best[0]:
                        best = (v, kind, i, j, plus)
    return best, best[1:]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('input')
    p.add_argument('output')
    p.add_argument('--steps', type=int, default=4000)
    p.add_argument('--seed', type=int, default=11)
    p.add_argument('--H', type=int, default=12)
    p.add_argument('--U', type=int, default=4000)
    p.add_argument('--L', type=int, default=10)
    p.add_argument('--temperature', type=float, default=.2)
    p.add_argument('--seconds', type=float, default=360)
    p.add_argument('--expanded', action='store_true')
    args = p.parse_args()
    rng = random.Random(args.seed)
    data = json.loads(Path(args.input).read_text())
    w = tuple(data['word'] if isinstance(data, dict) else data)
    if args.steps < 1 or args.L < 3 or args.seconds <= 0:
        p.error('steps and seconds must be positive; L must be at least 3')
    t = len(w)//2
    states, al = tracks(w)
    if any(abs(h) > args.H or abs(u) > args.U for h, u in states):
        raise ValueError('initial path exceeds graph box')
    G = Graph(args.H, args.U)
    N, delta = nums(w)
    ev, pair = evaluate(w, 0, [], args.expanded)
    cur = ev[0]
    best = (cur, w, pair)
    priority = [pair]
    begin = time.monotonic()
    accepted = proposed = 0
    for k in range(args.steps):
        if time.monotonic()-begin > args.seconds:
            break
        # Rotating a physical word changes the seam, but preserves full U.
        if rng.random() < .1:
            off = rng.randrange(len(w))
            w = w[off:] + w[:off]
            states, al = tracks(w)
            priority = [(kind, (i-off) % (t if kind == 'S' else len(w)),
                         (j-off) % (t if kind == 'S' else len(w)), plus)
                        for kind, i, j, plus in priority]
        if rng.random() < .45:
            loops = [i for i in range(t) if states[i] == states[i+1]]
            if not loops:
                continue
            if rng.random() < .7:
                ix = rng.choice(priority[0][1:3]) % t
                nearby = [i for i in loops if min((i-ix) % t, (ix-i) % t) < 24]
                donor = rng.choice(nearby or loops)
            else:
                donor = rng.choice(loops)
            loop_alpha = al[donor]
            ss = states[:donor] + states[donor+1:]
            aa = al[:donor] + al[donor+1:]
            places = [i for i, (h, u) in enumerate(ss[:-1])
                      if (u << loop_alpha) == 3*u + 2**max(-h, 0)-2**max(h, 0)]
            if not places:
                continue
            recipient = rng.choice(places)
            ss = ss[:recipient] + [ss[recipient]] + ss[recipient:]
            aa = aa[:recipient] + [loop_alpha] + aa[recipient:]
        else:
            L = rng.randrange(3, args.L+1)
            pos = rng.randrange(t-L+1)
            ns, na = segment(G, states[pos], states[pos+L], L, sum(al[pos:pos+L]), rng)
            if ns == states[pos:pos+L+1] and na == al[pos:pos+L]:
                continue
            ss = states[:pos] + ns + states[pos+L+1:]
            aa = al[:pos] + na + al[pos+L:]
        nw = word(ss, aa)
        if nw == w:
            continue
        proposed += 1
        temp = args.temperature * (1-k/args.steps)
        threshold = int(cur * rng.random()**temp)
        ev, pair = evaluate(nw, threshold, priority, args.expanded)
        priority = [pair] + priority[:63]
        if ev is not None:
            w, states, al, cur = nw, ss, aa, ev[0]
            accepted += 1
            if cur > best[0]:
                best = (cur, w, pair)
                bs, ba = tracks(w)
                if not primitive(w) or len(set(abs(h) for h, u in bs)) < 2:
                    raise ValueError('best left primitive changing-height domain')
                record = dict(word=w, numerator=str(cur), denominator=str(delta),
                              q=str(Fraction(cur, delta)), pair=pair, step=k,
                              Hmax=max(abs(h) for h, u in bs), Umax=max(abs(u) for h, u in bs),
                              minimum=str(Fraction(min(nums(w)[0]), delta)),
                              search=vars(args))
                Path(args.output).write_text(json.dumps(record, indent=2)+'\n')
                print('best', k, float(Fraction(cur, delta)), 'H/U', record['Hmax'], record['Umax'], flush=True)
        if k % 100 == 0:
            print('progress', k, 'accepted', accepted, '/', proposed, 'current', float(Fraction(cur, delta)),
                  'best', float(Fraction(best[0], delta)), 'seconds', round(time.monotonic()-begin, 2), flush=True)
    print('finished', k, 'accepted', accepted, '/', proposed, 'best', float(Fraction(best[0], delta)),
          'seconds', time.monotonic()-begin, flush=True)


if __name__ == '__main__':
    main()

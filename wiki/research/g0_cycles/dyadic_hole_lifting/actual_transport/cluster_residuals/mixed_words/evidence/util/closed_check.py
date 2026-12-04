"""Rebuild finite K1 exclusions retaining all words for each equal target."""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
import sys
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / 'output'
from vw_tree import admissible, forced_word, mod2, x_class
from k1_search import adm0, phi, search, v2

def bound(u, w, m, limit=32):
    pw = Q(3 ** len(w), 2 ** sum(w))
    p = 2 ** m
    lam = (p * pw - 1 if pw > 1 else p - pw) / (p - 1)
    ph = phi(w)
    v = v2(lam)
    stack, leaves, opens = ([tuple(u)], [], [])
    while stack:
        t = stack.pop()
        if not admissible(t):
            continue
        x, k = x_class(t)
        bits = k + v
        if bits > 0:
            y = mod2(lam * (x - ph) + ph, bits)
            letters, status, need = forced_word(y, bits)
            if status == 'bad':
                require(need <= bits, 'need <= bits')
                leaves.append((t, need - 1, letters))
                continue
        if len(t) >= limit:
            opens.append(t)
        else:
            stack += [t + (1,), t + (3,)]
    return (max((s for _, s, _ in leaves), default=-1), leaves, opens)

def candidates(w, gmax):
    ph = phi(w)
    targets = defaultdict(list)
    stack = [(tuple(w), ph, 0)]
    while stack:
        u, val, g = stack.pop()
        targets[val].append(u)
        for e in (1, 3):
            if g + e <= gmax and admissible(u + (e,)):
                stack.append((u + (e,), (3 * val + 1) / 2 ** e, g + e))
    return targets

def main():
    cases = [((3,), 1, (4,)), ((3,), 2, (4,)), ((1, 3), 1, (3, 6)), ((3, 1), 1, (3, 6)), ((1, 1, 3), 1, (4,)), ((1, 3, 1), 1, (4,)), ((3, 1, 1), 1, (4,))]
    output = []
    for w, m, ds in cases:
        s, leaves, opens = bound(w, w, m)
        require(not opens, 'not opens')
        pw, p = (Q(3 ** len(w), 2 ** sum(w)), 2 ** m)
        biglam = (p * pw - 1 if pw > 1 else p - pw) / abs(pw - 1)
        for d in ds:
            threshold = biglam * Q(2 ** d - 1, 2 ** d)
            gmax = -1
            while Q(2) ** (s - (gmax + 1)) >= threshold:
                gmax += 1
            targets = candidates(w, gmax)
            maxnu = max((-v2(t) for t in targets))
            hits = search(targets, [d], maxnu + d)
            checked, survivors, margins = ([], [], [])
            for hit in hits:
                val = Q(hit['B0'])
                for u in targets[val]:
                    sb, ls, os = bound(u, w, m)
                    g = sum(u) - sum(w)
                    ratio = Q(2) ** (sb - g) / threshold
                    record = dict(initial=hit['word'], A=hit['A'], B=hit['B'], target=str(val), upper=list(u), s=sb, G=g, ratio=str(ratio), open=len(os))
                    checked.append(record)
                    margins.append(ratio)
                    if os or ratio >= 1:
                        survivors.append(record)
            row = dict(w=list(w), m=m, d=d, content_bound=s, leaves=[dict(u=list(u), s=s0, y=list(y)) for u, s0, y in leaves], Gmax=gmax, threshold=str(threshold), targets=len(targets), target_words=sum(map(len, targets.values())), hits=len(hits), comparisons=len(checked), comparisons_data=checked, max_ratio=str(max(margins, default=Q(0))), survivors=survivors)
            output.append(row)
            print(json.dumps({k: len(v) if k in ('leaves', 'survivors') else v for k, v in row.items() if k != 'comparisons_data'}), flush=True)
    (BASE / 'closed_check.json').write_text(json.dumps(output, indent=2))
    require(all((not r['survivors'] for r in output)), "all((not r['survivors'] for r in output))")
if __name__ == '__main__':
    main()

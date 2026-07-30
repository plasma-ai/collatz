"""Hunt for a counterexample to N2: an undercut with h(p') >= D(k*)."""
import sys
sys.path.insert(0, '.')
from independent_converge_check import Orbit, orbit

def steps(ob):
    K, anchors = ob.analysis_window()
    if K < 0: return
    for i, p in enumerate(anchors[:-1]):
        h = ob.a[p]
        if h < 2 or ob.xs[p] < 13 or K < p+h-1 or p not in ob.run_of: continue
        s = ob.run_of[p]
        _,_,e_s,_ = ob.anchor(s)
        if e_s >= len(ob.xs) or s+1 >= len(ob.runs): continue
        try: Q_s = ob.clearance(s)
        except IndexError: continue
        if Q_s <= 0: continue
        _, ks = ob.c_p(p, h)
        if ks >= len(ob.xs)-1: continue
        nx = anchors[i+1]
        if nx == ks: continue                      # cascade
        yield p, h, ks, ob.a[ks], nx, ob.a[nx]

seeds = list(range(1, 400000, 2))
for N in (20, 30, 40, 50, 60, 80, 100, 120, 160, 200, 250, 300):
    for off in (1, 3, 5, 7, 9, 11, 13):
        seeds.append(2**N - off)
        seeds.append(3*2**N - off)
seeds += [27, 703, 9663, 77031, 106239, 837799, 8400511, 63728127, 670617279]
und = 0; worst = None; ce = []
mind = {}
for seed in seeds:
    try: ob = Orbit(orbit(seed))
    except RuntimeError: continue
    for p, h, ks, D, nx, hn in steps(ob):
        und += 1
        gap = D - hn
        mind[gap] = mind.get(gap, 0) + 1
        if gap <= 0:
            ce.append((seed, p, h, ks, D, nx, hn))
        if worst is None or gap < worst[0]:
            worst = (gap, seed, p, h, ks, D, nx, hn)
print(f"undercuts scanned = {und}")
print(f"counterexamples (h(p') >= D(k*)) = {len(ce)}", ce[:5])
print(f"smallest D-h(p') gap = {worst}")
top = sorted(mind.items())[:12]
print(f"gap histogram (D - h(p'), lowest 12) = {top}")

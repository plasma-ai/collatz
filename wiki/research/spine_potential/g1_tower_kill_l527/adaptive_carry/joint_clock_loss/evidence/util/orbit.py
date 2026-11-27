
from checks import require
from chain import *

def orbit_chain(n, maxsteps=10 ** 6, stop_at_one=True):
    """Parity word of an actual orbit until it first reaches 1 (inclusive of the closing even letter)."""
    w = []
    x = n
    for _ in range(maxsteps):
        if x == 1 and stop_at_one:
            break
        if x & 1:
            w.append(1); x = (3 * x + 1) // 2
        else:
            w.append(0); x //= 2
    if stop_at_one and x != 1:
        raise RuntimeError("orbit step cap exhausted before reaching one")
    return w

def anchors_stretches(w):
    idx = []
    i = 0
    while i < len(w):
        if w[i] == 1 and (i == 0 or w[i - 1] == 0):
            j = i
            while j < len(w) and w[j] == 1:
                j += 1
            idx.append((i, j - i)); i = j
        else:
            i += 1
    return idx

def select_chain(w, sel):
    """sel: list of anchor indices (into anchors list). Returns depths, stretches for the selected chain."""
    an = anchors_stretches(w)
    depths = [an[s][1] for s in sel]
    stretches = []
    for a, b in zip(sel, sel[1:]):
        start = an[a][0] + an[a][1]
        stretches.append(w[start:an[b][0]])
    return depths, stretches, an

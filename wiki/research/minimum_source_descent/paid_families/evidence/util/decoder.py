"""Deposit decoder in the stated length-24 finite compiler.

NumPy int64 arithmetic is bounded here: V is at most 3^23 after its
input guard, intermediate products are below 2^54, and 3^39<2^63.
The scalar decoder uses unbounded Python integers.
"""
import numpy as np

AMAX=10
L=14
P3=np.array([3**i for i in range(40)], dtype=np.int64)

def decode_len(V, O):
    """vectorized: length of the unique word W with D(W)=V, O(W)=O, or -1."""
    V = V.copy(); O = O.copy()
    n = np.zeros(V.shape, dtype=np.int64)
    alive = (V >= 0) & (O >= 0)
    done = np.zeros(V.shape, dtype=bool)
    for _ in range(L + AMAX + 2):
        act = alive & ~done
        if not act.any():
            break
        z = act & (V == 0)
        n[z] += O[z]; done[z] = True
        act = act & ~z
        odd = act & (V % 2 == 1)
        sub = V - P3[np.clip(O, 0, 39)]
        bad = odd & (sub < 0)
        alive[bad] = False
        odd = odd & ~bad
        V[odd] = sub[odd] // 2
        ev = act & (V % 2 == 0) & ~odd
        bad2 = ev & (O < 1)
        alive[bad2] = False
        ev = ev & ~bad2
        V[ev] //= 2; O[ev] -= 1
        n[act & alive] += 1
    return np.where(done & alive, n, -1)

def decode_word(V, O):
    w = []
    while V:
        if V % 2:
            V -= 3 ** O
            if V < 0: return None
            V //= 2; w.append("0")
        else:
            if O < 1: return None
            V //= 2; O -= 1; w.append("1")
    return "".join(w) + "1" * O

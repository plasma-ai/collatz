"""Reverse-bank algebra, as in the adjacent carry evidence."""
from collections import deque

def block_next(state, d, cap, multiplier=3, offset=1):
    states = {state: ()}
    for a in (2,) + (1,) * (d - 1):
        new = {}
        for (s, K), path in states.items():
            for e in range(1, cap - s + a + 1):
                sp = s + e - a
                if sp < 0:
                    continue
                v = 2 ** e * K + offset * (2 ** sp - 1)
                if v % multiplier == 0:
                    new[sp, v // multiplier] = path + (e,)
        states = new
    return states

def word_bank(word, cap, multiplier=3, offset=1):
    states = {(0, 0): ()}
    for d in reversed(word):
        new = {}
        for st, path in states.items():
            for sp, pp in block_next(st, d, cap, multiplier, offset).items():
                new[sp] = path + pp
        states = new
    return states

def carry_closure(cap):
    todo = deque([(0, 0)])
    seen = {(0, 0)}
    while todo:
        st = todo.popleft()
        for d in (2, 3):
            for sp in block_next(st, d, cap):
                if sp not in seen:
                    seen.add(sp)
                    todo.append(sp)
    return seen

def word_endpoint(word, a=3, b=1):
    p, B, L, k = (1, 0, 0, 0)
    for d in word:
        B = a ** d * B + b * (a ** d - 2 ** d) // (a - 2) * 2 ** L
        p *= a ** d
        L += d + 1
        k += d
    residue = -B * pow(p, -1, 2 ** L) % 2 ** L
    return dict(p=p, B=B, L=L, k=k, residue=residue)

"""Bounded suffix witnesses with the entire requested horizon priced."""
from functools import lru_cache
from .bank import initial, need, priced, rel, source

def avoiding(states, depth, run_cap, prescribed=''):

    @lru_cache(None)
    def go(states, left, run):
        if left == 0:
            return ''
        index = depth - left
        options = (int(prescribed[index]),) if index < len(prescribed) else (0, 1)
        for b in options:
            if b and run_cap and (run >= run_cap):
                continue
            ns = {rel(e, g, b) for e, g in states}
            if (0, 0) in ns:
                continue
            ns = tuple(sorted((s for s in ns if abs(s[0]) <= left - 1)))
            tail = go(ns, left - 1, run + 1 if b else 0)
            if tail is not None:
                return str(b) + tail
        return None
    near = tuple(sorted((s for s in states if abs(s[0]) <= depth)))
    word = go(near, depth, 0)
    return (word, go.cache_info().currsize)

def test(j, end, depth=12, run_cap=6):
    A, bits, _ = source(j, end)
    total = end + depth
    st = set()
    for c in (1, 5, 7, 10):
        st.update((initial(d, c) for d in range(-total, total + 1) if priced(A, d, c)))
    max_nodes = 0
    examples = {}
    for t in range(end + 1):
        if (0, 0) in st:
            return dict(j=j, depth=depth, suffix_odd_run_cap=run_cap, tested_clocks=t, paid=t, first_forcing=None, max_nodes=max_nodes, examples=examples)
        word, nodes = avoiding(st, depth, run_cap, '1' * max(0, 4 - t))
        max_nodes = max(max_nodes, nodes)
        if word is None:
            return dict(j=j, first_forcing=t, depth=depth, suffix_odd_run_cap=run_cap)
        if t in (0, 63, 64, 65, end - 1):
            chk = st
            for b in word:
                chk = {rel(e, g, int(b)) for e, g in chk}
                need('(0, 0) not in chk', (0, 0) not in chk)
            examples[t] = word
        if t == end:
            return dict(j=j, tested_clocks=end + 1, first_forcing=None, paid=None, depth=depth, suffix_odd_run_cap=run_cap)
        st = {rel(e, g, bits[t]) for e, g in st if abs(e) <= total - t}

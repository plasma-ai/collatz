"""Adversarial combinatorial and ordinary-integer checks of prefix dominance."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from core import H, J, candidates, terminal_source, replay, native_replay

def abstract_candidates(word):
    word = word.lstrip('h')
    phases = []
    i = 0
    while i < len(word):
        r = 0
        while i < len(word) and word[i] == 'g':
            r += 1
            i += 1
        s = 0
        while i < len(word) and word[i] == 'h':
            s += 1
            i += 1
        phases.append((r, s))
    rows = []
    i = 0
    while i < len(phases) and len(rows) < 6:
        r, s = phases[i]
        q = 1
        if s and 81 ** r > 2 ** (6 * r + s):
            while i + q < len(phases) and phases[i + q] == (r, s):
                q += 1
        rows.append((r, s, q))
        i += q
    out = {1, 2 + sum((q for _, _, q in rows))}
    for i, (r, s, q) in enumerate(rows):
        if (r, s) == (4, 1):
            out.add(q)
            if i == 1 and rows[0][0] < 4 and (rows[0][1] == 1):
                out.add(q + 1)
    return sorted(out)

@lru_cache(maxsize=500000)
def match(word, m):
    period = H + J * m
    carrier = period * (2 + (len(word) + len(period) - 1) // len(period))
    lo, hi = (0, len(word) + 1)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if word[:mid] in carrier:
            lo = mid
        else:
            hi = mid
    return lo

def check():
    words = set()
    alphabet = ('gh', 'ggh', H, J, 'gggggh', 'ggghh')
    for code in product(alphabet, repeat=5):
        full = ''.join(code)
        for cut in range(3):
            word = full if not cut else full[:-cut]
            for start in range(len(word)):
                words.add(word[start:].lstrip('h'))
    for code in product((H, J), repeat=12):
        word = ''.join(code)
        for start in range(len(word)):
            words.add(word[start:].lstrip('h'))
    comparisons = 0
    for word in words:
        selected = abstract_candidates(word)
        best = max((match(word, m) for m in selected))
        for m in range(1, 17):
            if not match(word, m) <= best:
                raise ValueError((word, m, selected, best))
            comparisons += 1
    integer_rows = []
    for m in (1, 2, 7, 31):
        for j in (1, 3, 8):
            for tail in ('', H * 3 + J * 2 + H):
                word = (H + J * m) * j + tail
                A, b = terminal_source(word)
                tops = replay(A, word)
                endpoint, native = native_replay(A, word)
                if not endpoint == b:
                    raise ValueError('endpoint == b')
                for i, x in enumerate(tops[:-1]):
                    if not candidates(x) == abstract_candidates(word[i:]):
                        raise ValueError((i, x))
                integer_rows.append(dict(m=m, repeats=j, tail=tail, A=A, b=b, native_clock=native, source_candidates=candidates(A)))
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(distinct_abstract_prefixes=len(words), comparisons=comparisons, integer_families=integer_rows, standing='finite tests; the complete boundary proof is in press_proofs.md'), indent=2) + '\n')
    print('distinct words', len(words), 'parameter comparisons', comparisons, 'integer families', len(integer_rows))
if __name__ == '__main__':
    check()

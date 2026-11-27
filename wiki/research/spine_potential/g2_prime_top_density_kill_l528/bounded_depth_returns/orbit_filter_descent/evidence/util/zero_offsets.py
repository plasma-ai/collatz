"""Complete finite offset graphs for long zero input windows."""
import json
from pathlib import Path
from .exact import moving_coeffs, bits
from .exact import TABLE, step, T
HERE = Path(__file__).resolve().parents[1] / 'assets'

def kill(M):
    successors = {}
    for E in range(-M, M + 1):
        E2, word, A, c = step(E, 0)
        successors[E] = E2 if E2 is not None and abs(E2) <= M else None
        if E2 is not None:
            z = -E
            for _ in range(7):
                z = T(z)
            if not E2 == -z:
                raise RuntimeError('E2 == -z')
    lengths = {}
    for E in successors:
        path, current = ([], E)
        seen = set()
        while current is not None and current not in lengths:
            if not current not in seen:
                raise RuntimeError(('unexpected cycle', M, current))
            seen.add(current)
            path.append(current)
            current = successors[current]
        L = 0 if current is None else lengths[current]
        for s in reversed(path):
            L += 1
            lengths[s] = L
    return max(lengths.values())

def main():
    tiny = []
    for E in range(2, 8):
        E2, word, A, c = step(E, 0)
        tiny.append(dict(E=E, word=bits(word), A=A, E_next=E2))
    rows = []
    for D in (8, 12, 16, 24, 32, 48, 64):
        co = moving_coeffs(D)
        h = sum((c for c in co if c > 0))
        M = (36 * h + 844 + 114) // 115 + 1
        L = kill(M)
        rows.append(dict(degree=D, positive_height=h, offset_bound=M, zero_blocks_to_kill=L, zero_word_length=D + L))
    out = dict(possible_cycle_states=tiny, moving_family=rows, larger_bounds=[dict(M=M, kill=kill(M)) for M in (1000, 10000, 100000)])
    return out

"""Effective exact search for the last valid arithmetic-progression ladder prefix."""
import json
from pathlib import Path
from core import H, J, affine, v2, terminal_source, replay, native_replay, enabled, step
aH, dH, cH = affine(H)
aJ, dJ, cJ = affine(J)
DJ = aJ - dJ

def bound(A, m, d):
    if not (A > 0 and m >= 1 and (d >= 1)):
        raise ValueError('A > 0 and m >= 1 and (d >= 1)')
    U, V = (-18984578 * A - 166340785, 34543665)
    beta, gamma = (25 * d, 19 + 25 * m)
    v, s = (3 ** (16 * d), 3 ** (12 + 16 * m))
    N = 1
    while True:
        e = beta * N * (3 * N + 1) // 2 + gamma * (2 * N + 1)
        height = v ** (N * N) * s ** N * 2 ** N * (abs(U) + (N + 1) * V)
        if 2 ** e > height:
            return dict(N=N, impossible_rungs=2 * N + 1, e=e, height_bits=height.bit_length())
        N += 1

def repeat(A, count):
    Z = DJ * A + cJ
    if not count <= v2(Z) // 25:
        raise ValueError('count <= v2(Z) // 25')
    B, rem = divmod(aJ ** count * (Z // dJ ** count) - cJ, DJ)
    if not (not rem and B > 0):
        raise ValueError('not rem and B > 0')
    return B

def prefix(A, m, d):
    """A literal prefix of J^m H J^(m+d) H ...; no eventual-exit assertion."""
    certificate = bound(A, m, d)
    clock = 0
    completed = 0
    for _ in range(certificate['impossible_rungs']):
        budget = v2(DJ * A + cJ) // 25
        copies = min(m, budget)
        A = repeat(A, copies)
        clock += copies * len(J)
        rest = J if copies < m else H
        for letter in rest:
            valid = enabled(A) if letter == 'g' else A % 2 == 0
            if not valid:
                return (A, clock, completed, certificate)
            A = step(A, letter)
            clock += 1
        if not copies == m:
            raise ValueError('maximal J repetition must fail inside the next J')
        completed += 1
        m += d
    raise AssertionError('the finite-prefix theorem was contradicted')

def check():
    rows = []
    for m, d, count, tail in ((1, 1, 1, ''), (1, 1, 8, ''), (1, 1, 24, ''), (3, 2, 16, ''), (8, 3, 12, ''), (31, 1, 8, ''), (80, 1, 6, ''), (1, 1, 8, H * 3), (1, 1, 8, J * 2 + H + J * 9 + H)):
        word = ''.join((J * (m + k * d) + H for k in range(count))) + tail
        A, b = terminal_source(word)
        tops = replay(A, word)
        endpoint, native = native_replay(A, word)
        if not endpoint == b:
            raise ValueError('endpoint == b')
        Y, t, completed, certificate = prefix(A, m, d)
        if not (completed >= count and certificate['impossible_rungs'] > count):
            raise ValueError("completed >= count and certificate['impossible_rungs'] > count")
        if not (t <= len(word) and tops[t] == Y):
            raise ValueError('t <= len(word) and tops[t] == Y')
        if not tail:
            if not (completed == count and t == len(word) and (Y == b)):
                raise ValueError('completed == count and t == len(word) and (Y == b)')
        C = A
        q = 0
        run = m
        stopped = False
        while not stopped:
            for letter in J * run + H:
                valid = enabled(C) if letter == 'g' else C % 2 == 0
                if not valid:
                    stopped = True
                    break
                C = step(C, letter)
                q += 1
            run += d
        if not (C, q) == (Y, t):
            raise ValueError('(C, q) == (Y, t)')
        rows.append(dict(m=m, d=d, rungs=count, tail=tail, A=A, b=b, matched_clock=t, completed_rungs=completed, last_matching_top=Y, native_clock=native, bound=certificate))
    small = 0
    for A in range(1, 20001):
        for m, d in ((1, 1), (2, 3), (4, 1)):
            Y, t, done, certificate = prefix(A, m, d)
            if not done < certificate['impossible_rungs']:
                raise ValueError("done < certificate['impossible_rungs']")
            small += 1
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(ladders=rows, small_sources_checked=small, standing='effective bound is proved in press_proofs.md; this script checks its implementation'), indent=2) + '\n')
    print('exact ladders', len(rows), 'small source/parameter checks', small)
if __name__ == '__main__':
    check()

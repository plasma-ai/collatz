"""A suffix-closed AP-run language and its terminating source parser.

After an unrestricted initial J segment and the first H marker, complete
J gaps between H markers form an arithmetic progression of positive
integers. Initial/final phases may be partial. All actual guards remain
those of one positive top. No general subsystem coverage is asserted.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from core import H, J, v2, enabled, step, closed_clock, old_rank, terminal_source, replay, native_replay

def token(state, letter):
    seen, gap, last, difference = state
    if letter == 'J':
        if seen and difference is not None and (gap + 1 > last + difference):
            return None
        return (seen, gap + 1, last, difference)
    if not seen:
        return (True, 0, None, None)
    if gap == 0:
        return None
    if last is None:
        return (True, 0, gap, None)
    if difference is None:
        return (True, 0, gap, gap - last)
    if gap != last + difference:
        return None
    return (True, 0, gap, difference)

class Parser:

    def __init__(self):
        self.initial = True
        self.run = 0
        self.states = []

    def append(self, letter):
        if letter == 'g':
            r = self.run + 1
            if r > 4:
                return False
            if not self.initial:
                choices = ('H', 'J') if r <= 3 else ('J',)
                states = [s for s in self.states if any((token(s, t) is not None for t in choices))]
                if not states:
                    return False
                self.states = states
            self.run = r
            return True
        if not letter == 'h':
            raise ValueError("letter == 'h'")
        if self.initial:
            choices = ('H', 'J') if self.run <= 3 else ('J',)
            self.states = [token((False, 0, None, None), t) for t in choices]
            self.initial = False
        else:
            if self.run not in (3, 4):
                return False
            states = [token(s, 'H' if self.run == 3 else 'J') for s in self.states]
            self.states = [s for s in states if s is not None]
            if not self.states:
                return False
        self.run = 0
        return True

def accepts(word):
    p = Parser()
    return all((p.append(letter) for letter in word))

def prefix(A):
    p = Parser()
    t = 0
    while True:
        letter = 'h' if A % 2 == 0 else 'g' if enabled(A) else None
        if letter is None or not p.append(letter):
            return (A, t)
        A = step(A, letter)
        t += 1

@lru_cache(maxsize=200000)
def clock(A):
    base = closed_clock(A, 4)
    if base is not None:
        return base
    lead = 0
    if A % 2 == 0:
        lead = v2(A)
        A >>= lead
    B, t = prefix(A)
    rest = closed_clock(B, 4)
    return None if rest is None else lead + t + rest

def rank(A):
    t = clock(A)
    return old_rank(A) if t is None else (0, t)

def check():
    factors = set()
    for m in range(1, 5):
        for d in range(-2, 3):
            exponents = []
            for k in range(5):
                if m + k * d < 1:
                    break
                exponents.append(m + k * d)
            word = J * 3 + H + ''.join((J * x + H for x in exponents))
            for i in range(len(word) + 1):
                for j in range(i, len(word) + 1):
                    factors.add(word[i:j])
    if not all((accepts(w) for w in factors)):
        raise ValueError('all((accepts(w) for w in factors))')
    families = []
    samples = [([1, 2, 3, 4, 5, 6, 7, 8], ''), ([1 + 2 * k for k in range(16)], H * 7 + J * 5), ([31 + k for k in range(8)], ''), ([10 - k for k in range(10)], ''), ([4] * 12, ''), ([1, 2, 4] * 5, ''), ([1, 2, 3, 5, 8, 13, 21, 34], '')]
    for exponents, tail in samples:
        word = ''.join((J * m + H for m in exponents)) + tail
        A, b = terminal_source(word)
        tops = replay(A, word)
        endpoint, native = native_replay(A, word)
        if not endpoint == b:
            raise ValueError('endpoint == b')
        B, t = prefix(A)
        if not tops[t] == B:
            raise ValueError('tops[t] == B')
        chosen = set(range(min(20, len(word))))
        at = 0
        for m in exponents:
            chosen.update((at, min(at + 1, len(word) - 1)))
            at += len(J) * m + len(H)
        for i in sorted(chosen):
            x, y = (tops[i], tops[i + 1])
            if clock(x) is not None:
                if not clock(y) == clock(x) - 1:
                    raise ValueError('clock(y) == clock(x) - 1')
                if not rank(x) > rank(y):
                    raise ValueError('rank(x) > rank(y)')
            if x % 2 == 0 or old_rank(x) > old_rank(y):
                if not rank(x) > rank(y):
                    raise ValueError('rank(x) > rank(y)')
        if all((exponents[i + 1] - exponents[i] == exponents[1] - exponents[0] for i in range(len(exponents) - 1))):
            if not clock(A) == len(word):
                raise ValueError('clock(A) == len(word)')
        if not rank(2 * A) > rank(A):
            raise ValueError('rank(2 * A) > rank(A)')
        families.append(dict(exponents=exponents, tail=tail, A=A, b=b, prefix_clock=t, prefix_endpoint=B, exit_clock=clock(A), first_rank=rank(A), next_rank=rank(tops[1]), native_clock=native))
    codes = []
    edge_checks = 0
    for letters in product((H, J), repeat=8):
        word = ''.join(letters)
        A, b = terminal_source(word)
        tops = replay(A, word)
        for x, y in zip(tops, tops[1:]):
            t = clock(x)
            if t is not None:
                if not (clock(y) == t - 1 and rank(x) > rank(y)):
                    raise ValueError('clock(y) == t - 1 and rank(x) > rank(y)')
            if x % 2 == 0 or old_rank(x) > old_rank(y):
                if not rank(x) > rank(y):
                    raise ValueError('rank(x) > rank(y)')
            edge_checks += 1
        if clock(A) is None:
            codes.append(dict(code=''.join(('H' if x == H else 'J' for x in letters)), A=A, b=b))
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(factors_checked=len(factors), families=families, cube_edge_checks=edge_checks, uncovered_cube=codes), indent=2) + '\n')
    print('language factors', len(factors), 'families', len(families), 'cube edges', edge_checks, 'uncovered cube codes', len(codes))
    print('varying-gap clocks', [(r['exponents'], r['exit_clock']) for r in families])
if __name__ == '__main__':
    check()

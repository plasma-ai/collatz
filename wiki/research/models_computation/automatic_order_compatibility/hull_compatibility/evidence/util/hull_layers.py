"""Adversarial author checks of the source-finite hull basin interface.

Every layer uses the same source and existing finite hull parser. The union
over all layers is not asserted decidable or to contain all positive inputs.
"""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
from random import Random
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import thue_morse_hull as tm
from core import H, J, enabled, native_replay, old_rank, replay, step, terminal_source, v2
import ap_grammar as ap

@lru_cache(maxsize=30000)
def jump(A):
    lead = v2(A) if A % 2 == 0 else 0
    B, clock, word, rows = tm.prefix(A >> lead)
    return (B, lead + clock)

@lru_cache(maxsize=30000)
def layers(A, depth):
    base = ap.clock(A)
    if base is not None or depth == 0:
        return base
    B, dt = jump(A)
    if not (B != A and dt > 0):
        raise AssertionError('B != A and dt > 0')
    tail = layers(B, depth - 1)
    return None if tail is None else dt + tail

def rank(A, depth):
    clock = layers(A, depth)
    return old_rank(A) if clock is None else (0, clock)

def count_layers(A, limit):
    B, elapsed, cuts = (A, 0, [])
    for depth in range(limit + 1):
        base = ap.clock(B)
        if base is not None:
            return (depth, elapsed + base, cuts)
        if depth == limit:
            return (None, None, cuts)
        C, dt = jump(B)
        if not (dt > 0 and C != B):
            raise AssertionError('dt > 0 and C != B')
        cuts.append(dict(source=str(B), endpoint=str(C), clock=dt))
        B, elapsed = (C, elapsed + dt)

def short_interfaces():
    edges = 0
    incoming = 0
    newly_paid = []
    for code in product('HJ', repeat=8):
        word = ''.join((H if c == 'H' else J for c in code))
        A, b = terminal_source(word)
        tops = replay(A, word)
        if not native_replay(A, word)[0] == b:
            raise AssertionError('native_replay(A, word)[0] == b')
        if layers(A, 2) is not None and layers(A, 1) is None:
            newly_paid.append(''.join(code))
        for x, y in zip(tops, tops[1:]):
            if not layers(x, 1) == tm.clock(x):
                raise AssertionError('layers(x, 1) == tm.clock(x)')
            for depth in (0, 1, 2):
                tx, ty = (layers(x, depth), layers(y, depth))
                if tx is not None:
                    if not ty == tx - 1:
                        raise AssertionError('ty == tx - 1')
                if depth and rank(x, depth - 1) > rank(y, depth - 1):
                    if not rank(x, depth) > rank(y, depth):
                        raise AssertionError('rank(x, depth) > rank(y, depth)')
            edges += 1
        for i in sorted(set((0, 1, 3, 4, 8, len(word) // 2, len(word) - 1))):
            x = tops[i]
            for power in (1, 3, 11):
                for depth in (1, 2):
                    c = layers(x, depth)
                    if not layers(x << power, depth) == (None if c is None else c + power):
                        raise AssertionError('layers(x << power, depth) == (None if c is None else c + power)')
                    if not rank(x << power, depth) > rank(x, depth):
                        raise AssertionError('rank(x << power, depth) > rank(x, depth)')
                    incoming += 1
    return dict(codes=256, actual_edges=edges, incoming_checks=incoming, second_layer_new_codes=newly_paid)

def periodic_witnesses():
    period = J + H + J * 2 + H + J * 4 + H
    out = []
    for repeats in (1, 2, 5, 10, 20):
        word = period * repeats
        A, b = terminal_source(word)
        tops = replay(A, word)
        end, native = native_replay(A, word)
        if not end == b:
            raise AssertionError('end == b')
        depth, clock, cuts = count_layers(A, 4 * repeats + 10)
        if not (depth is not None and clock == len(word)):
            raise AssertionError('depth is not None and clock == len(word)')
        if depth:
            if not layers(A, depth - 1) is None:
                raise AssertionError('layers(A, depth - 1) is None')
        if not layers(A, depth) == clock:
            raise AssertionError('layers(A, depth) == clock')
        positions = sorted(set((0, 1, 3, 4, 8, 9, len(word) // 2, len(word) - 1)))
        checked = []
        for i in positions:
            x, y = tops[i:i + 2]
            if not layers(x, depth) == clock - i:
                raise AssertionError('layers(x, depth) == clock - i')
            if not layers(y, depth) == clock - i - 1:
                raise AssertionError('layers(y, depth) == clock - i - 1')
            if not rank(x, depth) > rank(y, depth):
                raise AssertionError('rank(x, depth) > rank(y, depth)')
            for power in (1, 3, 11):
                if not layers(x << power, depth) == power + clock - i:
                    raise AssertionError('layers(x << power, depth) == power + clock - i')
                if not rank(x << power, depth) > rank(x, depth):
                    raise AssertionError('rank(x << power, depth) > rank(x, depth)')
            checked.append(i)
        out.append(dict(repeats=repeats, A=str(A), endpoint=str(b), word=word, macro_clock=clock, native_clock=native, minimum_layers=depth, at_one_less=layers(A, depth - 1) if depth else 'base', cuts=cuts, checked_positions=checked))
    return out

def stitched_factors():
    out = []
    for first, second in product((0, 1, 7, 11), repeat=2):
        code = [tm.bit(first + i) for i in range(32)] + [tm.bit(second + i) for i in range(32)]
        word = ''.join((tm.Q if b else tm.P for b in code))
        A, b = terminal_source(word)
        depth, clock, cuts = count_layers(A, 4)
        if not (depth is not None and depth <= 2 and (clock == len(word))):
            raise AssertionError('depth is not None and depth <= 2 and (clock == len(word))')
        if not native_replay(A, word)[0] == b:
            raise AssertionError('native_replay(A, word)[0] == b')
        if depth == 2:
            tops = replay(A, word)
            if not (layers(A, 1) is None and layers(A, 2) == len(word)):
                raise AssertionError('layers(A, 1) is None and layers(A, 2) == len(word)')
            for i in (0, 1, 287, 288, 289, 575):
                x, y = tops[i:i + 2]
                if not layers(x, 2) == len(word) - i:
                    raise AssertionError('layers(x, 2) == len(word) - i')
                if not layers(y, 2) == len(word) - i - 1:
                    raise AssertionError('layers(y, 2) == len(word) - i - 1')
                for power in (1, 3, 11):
                    if not layers(x << power, 2) == power + len(word) - i:
                        raise AssertionError('layers(x << power, 2) == power + len(word) - i')
            out.append(dict(first_cursor=first, second_cursor=second, A=str(A), endpoint=str(b), word=word, minimum_layers=depth, macro_clock=clock, cuts=cuts))
    return dict(tested=16, new_second_layer=len(out), witnesses=out)

def arbitrary_phases():
    random = Random(2155)
    checked = 0
    paid = [0, 0, 0]
    for _ in range(64):
        word = ''.join(('g' * random.randint(1, 8) + 'h' * random.randint(1, 7) for _ in range(6)))
        A, b = terminal_source(word)
        tops = replay(A, word)
        if not native_replay(A, word)[0] == b:
            raise AssertionError('native_replay(A, word)[0] == b')
        for x, y in zip(tops, tops[1:]):
            if not layers(x, 1) == tm.clock(x):
                raise AssertionError('layers(x, 1) == tm.clock(x)')
            for depth in range(3):
                c = layers(x, depth)
                if c is not None:
                    if not layers(y, depth) == c - 1:
                        raise AssertionError('layers(y, depth) == c - 1')
                if rank(x, depth) > rank(y, depth):
                    paid[depth] += 1
                if depth and rank(x, depth - 1) > rank(y, depth - 1):
                    if not rank(x, depth) > rank(y, depth):
                        raise AssertionError('rank(x, depth) > rank(y, depth)')
                if x % 2 == 0:
                    if not rank(x, depth) > rank(y, depth):
                        raise AssertionError('rank(x, depth) > rank(y, depth)')
            checked += 1
    return dict(sources=64, actual_edges=checked, paid_by_layer=paid)

def finite_layer_obstruction():
    period = J + H + J * 2 + H + J * 4 + H
    rows = []
    for offset in range(len(period)):
        word = (period * 4)[offset:]
        hull = next((i for i in range(1, len(word) + 1) if not tm.accepts(word[:i]))) - 1
        parser = ap.Parser()
        grammar = next((i for i, x in enumerate(word, 1) if not parser.append(x))) - 1
        rows.append(dict(offset=offset, hull_prefix=hull, ap_prefix=grammar))
    if not max((r['hull_prefix'] for r in rows)) == 39:
        raise AssertionError("max((r['hull_prefix'] for r in rows)) == 39")
    if not max((r['ap_prefix'] for r in rows)) == 69:
        raise AssertionError("max((r['ap_prefix'] for r in rows)) == 69")
    witnesses = []
    for depth in (0, 1, 2, 6, 20):
        repeats = (160 + 40 * depth + 2) // len(period) + 1
        word = period * repeats
        A, b = terminal_source(word)
        B = step(A, 'g')
        if not (layers(A, depth) is None and layers(B, depth) is None):
            raise AssertionError('layers(A, depth) is None and layers(B, depth) is None')
        if not rank(A, depth) == rank(B, depth) == (0, 0):
            raise AssertionError('rank(A, depth) == rank(B, depth) == (0, 0)')
        if not native_replay(A, word)[0] == b:
            raise AssertionError('native_replay(A, word)[0] == b')
        witnesses.append(dict(depth=depth, repeats=repeats, A=str(A), endpoint=str(b), word=word, first_rank=rank(A, depth), next_rank=rank(B, depth)))
    return dict(period=period, phase_table=rows, witnesses=witnesses)

def bound_edges():
    out = []
    for A in list(range(1, 400)) + [2 ** k - 1 for k in (64, 128, 512, 1024)]:
        cap = tm.universal_macro_bound(A)
        endpoint, length, word, rows = tm.prefix(A)
        if not length < cap:
            raise AssertionError('length < cap')
        if not replay(A, word) == rows:
            raise AssertionError('replay(A, word) == rows')
        n = (cap - 17) // 54
        intercept, slope = (tm.target(0), tm.target(1) - tm.target(0))
        den = intercept.denominator * slope.denominator
        high = 256 * (A + 2)
        for x in (1, A, high - 1, high):
            z = tm.target(x)
            if not den % z.denominator == 0:
                raise AssertionError('den % z.denominator == 0')
            if not tm.bound(x)['n'] <= n:
                raise AssertionError("tm.bound(x)['n'] <= n")
        if A > 400:
            out.append(dict(source_bits=A.bit_length(), cap=cap, actual_prefix=length))
    return dict(sources=403, large=out)

def main():
    result = {}
    for name, function in (('bounds', bound_edges), ('interfaces', short_interfaces), ('arbitrary_phases', arbitrary_phases), ('stitched', stitched_factors), ('periodic', periodic_witnesses), ('finite_layer_obstruction', finite_layer_obstruction)):
        result[name] = function()
        (HERE.parent / 'output/hull_layers.json').write_text(json.dumps(result, indent=2) + '\n')
        if name == 'interfaces':
            print(name, {k: len(v) if isinstance(v, list) else v for k, v in result[name].items()}, flush=True)
        elif name == 'periodic':
            print(name, [(r['repeats'], r['minimum_layers'], r['macro_clock']) for r in result[name]], flush=True)
        elif name == 'stitched':
            print(name, {k: v for k, v in result[name].items() if k != 'witnesses'}, flush=True)
        elif name == 'finite_layer_obstruction':
            print(name, dict(phases=len(result[name]['phase_table']), depths=[r['depth'] for r in result[name]['witnesses']]), flush=True)
        else:
            print(name, result[name], flush=True)
if __name__ == '__main__':
    main()

"""Construct merger words for every compact pair state; build finite corridors."""
from pathlib import Path
from fractions import Fraction as F
import json
import sys
from util.steering_core import step, ZERO, ti, word_map, residue, retained_profile, RETURN_WORD
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')

def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

def steer(state):
    e0, a0 = state
    M = max(abs(a0), 3 ** abs(e0), 1)
    B = M.bit_length()
    bound = abs(e0) * (B + 1) + 8 * B + 3
    s = state
    sw, cw = ([], [])

    def put(p):
        nonlocal s
        sw.append(p)
        cw.append(p + s[1] & 1)
        s = step(s, p)
        require(len(sw) <= bound, 'constructive steering length bound')
    while s[0]:
        e, a = s
        if a == 0:
            put(1)
        elif a % 2 == 0:
            put(0)
        else:
            put(1 if e > 0 else 0)
        require(abs(s[0]) <= abs(e) and abs(s[1]) <= M, 'exponent-elimination bound')
    while s != ZERO:
        e, a = s
        require(e == 0, 'equal slope')
        if a == 1:
            for p in (0, 0, 1):
                put(p)
        elif a == -1:
            for p in (1, 0, 0):
                put(p)
        elif a % 2 == 0:
            put(0)
        elif a % 4 == 1:
            put(1)
            put(0)
        else:
            put(0)
            put(1)
        require(s[0] == 0 and abs(s[1]) < abs(a), 'strict integer difference reduction')
        if abs(a) > 1:
            require(5 * abs(s[1]) <= 4 * abs(a), 'four-fifths contraction')
    sa, sc, sh = word_map(sw)
    ca, cc, ch = word_map(cw)
    delta = F(a0, 3 ** max(-e0, 0))
    require(sh == ch and F(sa) == ca * F(3) ** e0 and (sc == ca * delta + cc), 'independent affine merger identity')
    return dict(state=state, source=''.join(map(str, sw)), companion=''.join(map(str, cw)), length=len(sw), bound=bound)

def lift_odd_power(target, bits):
    """Unique odd h mod2^(bits-2) with 3^h=target mod2^bits."""
    require(bits >= 3 and target % 8 == 3, 'odd power coset')
    mod = 2 ** bits
    h, cur, g = (1, 3, pow(3, 2, mod))
    for i in range(bits - 3):
        if cur - target >> i + 3 & 1:
            h += 2 ** (i + 1)
            cur = cur * g % mod
        g = g * g % mod
    require(cur == target % mod, 'power lift')
    return h

def positive_native_replay(record):
    e, a = record['state']
    sw = list(map(int, record['source']))
    cw = list(map(int, record['companion']))
    r, mod = residue(sw)
    if e < 0:
        ternary = 3 ** (-e)
        r += mod * ((-a - r) * pow(mod, -1, ternary) % ternary)
        period = mod * ternary
    else:
        period = mod
    r += period * (max(0, -r, -r - a) // period + 1)
    x = r
    y = F(3) ** e * x + F(a, 3 ** max(-e, 0))
    require(y.denominator == 1 and x > 0 and (y > 0), 'positive integral CRT pair')
    y = int(y)
    for p, q in zip(sw, cw):
        require(x & 1 == p and y & 1 == q, 'positive native steering replay')
        x, y = (ti(x), ti(y))
    require(x == y, 'positive native merger')

def corridor(edges):
    k, B = (1, 1)
    rows = []
    for edge in range(edges):
        prefix_len = B + 2
        x = pow(3, k - 2 * edge, 2 ** prefix_len) - 1
        s = (-2, -8)
        ps, pc = ([], [])
        for _ in range(prefix_len):
            p = x & 1
            ps.append(p)
            pc.append(p + s[1] & 1)
            s = step(s, p)
            x = ti(x)
        suffix = steer(s)
        sw = ps + list(map(int, suffix['source']))
        cw = pc + list(map(int, suffix['companion']))
        a, c, h = word_map(sw)
        b, d, g = word_map(cw)
        require(h == g and b == 9 * a and (c - a == d - b), 'quarter edge identity')
        r, m = residue(sw)
        if not (a * r + c) // m & 1:
            r += m
        new_bits = len(sw) + 1
        new_k = (lift_odd_power((r + 1) % 2 ** new_bits, new_bits) + 2 * edge) % 2 ** (new_bits - 2)
        require(new_k % 2 ** B == k, 'all preceding guards preserved')
        require(new_bits - 2 > B, 'genuine binary refinement')
        k, B = (new_k, new_bits - 2)
        xx = pow(3, k - 2 * edge, 2 ** new_bits) - 1
        yy = pow(3, k - 2 * edge - 2, 2 ** new_bits) - 1
        for p, q in zip(sw, cw):
            require(xx & 1 == p and yy & 1 == q, 'native corridor heads')
            xx, yy = (ti(xx), ti(yy))
        require(xx % 2 == yy % 2 == 1, 'odd corridor endpoint')
        rows.append(dict(edge=edge, prefix_length=prefix_len, start_state=s, steering=suffix, source=''.join(map(str, sw)), companion=''.join(map(str, cw)), length=len(sw), k_residue=k, k_bits=B, source_map=[a, c, h], companion_map=[b, d, g]))
    T = max((row['length'] for row in rows))
    mod = 2 ** (T + 1)
    words = []
    for j in range(edges + 1):
        x = pow(3, k - 2 * j, mod) - 1
        word = []
        for _ in range(T):
            word.append(x & 1)
            x = ti(x)
        words.append(word)
    aa, cc, hh = word_map(words[0])
    bb, dd, gg = word_map(words[-1])
    require(hh == gg and bb == 3 ** (2 * edges) * aa and (cc - aa == dd - bb), 'synchronized full corridor identity')
    return dict(edges=edges, gap=2 * edges, final_length=T, k_residue=k, k_bits=B, source=''.join(map(str, words[0])), companion=''.join(map(str, words[-1])), source_map=[aa, cc, hh], companion_map=[bb, dd, gg], rows=rows)
if __name__ == '__main__':
    count = 0
    for e in range(-12, 13):
        for a in range(-80, 81):
            steer((e, a))
            count += 1
    raw = retained_profile()
    unique = sorted(set(raw.values()))
    profile_words = [steer(s) for s in unique]
    st = raw[31]
    x = -50425
    for _ in range(128):
        st = step(st, x & 1)
        x = ti(x)
    require(x == -10 and st == (3, 263), 'pre-reset b31 state')
    st = step(st, 1)
    require(st == (2, 127), 'r=75 reset state')
    reset_word = steer(st)
    require(reset_word['source'] == '1010101000001', 'r=75 steering word')
    for e in (-12, -6, 0, 6, 12):
        for a in (-80, -1, 0, 1, 80):
            positive_native_replay(steer((e, a)))
    positive_native_replay(reset_word)
    corridors = [corridor(n) for n in (1, 2, 3, 4, 5)]
    out = dict(grid_states=count, retained_profile_states=len(unique), max_profile_steering_length=max((w['length'] for w in profile_words)), positive_native_replays=26, reset_steering=reset_word, corridors=corridors)
    (HERE / 'guard_steering.json').write_text(json.dumps(out, indent=2) + '\n')
    print('Universal steering grid', count, 'and complete retained profile', len(unique), 'pass exact affine checks.')
    print('r=75 reset steering:', reset_word['source'], '/', reset_word['companion'])
    print('Constructive corridor lengths:', [(r['gap'], r['final_length']) for r in corridors])

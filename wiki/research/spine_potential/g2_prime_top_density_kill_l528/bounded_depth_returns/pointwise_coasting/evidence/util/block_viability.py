"""Exact finite coverage of the two-return language and repeated-word integer controls."""
from util.arithmetic import require
from fractions import Fraction as F
A = '01'
B = '1111111111101000000011'

def data(w, q=3, c=1):
    mul, add, den = (1, 0, 1)
    for e in map(int, w):
        mul *= q ** e
        add = q ** e * add + c * e * den
        den *= 2
    residue = -add * pow(mul, -1, den) % den
    return (mul, add, den, residue)

def orbit_word(x, w, q=3, c=1):
    vals = []
    for e in map(int, w):
        if x % 2 != e:
            return None
        vals.append(x)
        x = (q ** e * x + c * e) // 2
    return (x, vals)

def actual_continuation(n, words, q=3, c=1, cap=10000):
    blocks = [data(w, q, c) for w in words]
    x = n
    seen = {}
    path = []
    time = 0
    for _ in range(cap):
        if x in seen:
            return {'kind': 'cycle', 'entry': seen[x], 'blocks': path, 'end': x, 'time': time}
        seen[x] = len(path)
        legal = [j for j, (_, _, den, r) in enumerate(blocks) if x % den == r]
        require(len(legal) <= 1, 'len(legal) <= 1')
        if not legal:
            return {'kind': 'exit', 'blocks': path, 'end': x, 'time': time}
        j = legal[0]
        mul, add, den, _ = blocks[j]
        result = orbit_word(x, words[j], q, c)
        require(result is not None, 'result is not None')
        x = (mul * x + add) // den
        require(x == result[0], 'x == result[0]')
        path.append(j)
        time += len(words[j])
    return {'kind': 'unresolved', 'blocks': path, 'end': x, 'time': time}

def finite_cover(bits, words=(A, B), q=3, c=1):
    """Cover every integer 2 <= n < 2**bits by early exit or a leaf."""
    bound = (1 << bits) - 1
    block_data = [data(w, q, c) for w in words]
    stack = [(1, 0, 1, '')]
    leaves = []
    nodes = 0
    while stack:
        mul, add, den, prefix = stack.pop()
        nodes += 1
        r = -add * pow(mul, -1, den) % den
        first = r if r >= 2 else r + (2 - r + den - 1) // den * den
        if first > bound:
            continue
        if den > bound:
            require(first == r, 'first == r')
            answer = actual_continuation(r, words, q, c)
            require(answer['kind'] != 'unresolved', "answer['kind'] != 'unresolved'")
            leaves.append((r, answer))
            continue
        for j, (bm, bc, bd, _) in enumerate(block_data):
            stack.append((bm * mul, bm * add + bc * den, bd * den, prefix + str(j)))
    require(len({n for n, _ in leaves}) == len(leaves), 'len({n for n, _ in leaves}) == len(leaves)')
    cycles = [{'n': n, **v} for n, v in leaves if v['kind'] == 'cycle']
    longest = max(({'n': n, **v} for n, v in leaves), key=lambda v: v['time'])
    return {'bits': bits, 'cylinder_nodes': nodes, 'leaves': len(leaves), 'cycles': cycles, 'longest': longest}

def repeated_shadow(x, w, copies, q=3, c=1):
    mul, add, den, r = data(w, q, c)
    current = x
    for _ in range(copies):
        result = orbit_word(current, w, q, c)
        require(result is not None, 'result is not None')
        current = result[0]
    value = (mul - den) * x + add
    require(value % den ** copies == 0, 'value % den ** copies == 0')
    require((mul - den) * current + add == F(mul, den) ** copies * value, '(mul - den) * current + add == F(mul, den) ** copies * value')
    if c == 1 and mul > den and (x > 0):
        require(value > 0 and den ** copies <= value, 'value > 0 and den ** copies <= value')
    return {'x': x, 'copies': copies, 'shadow': value, 'v2_shadow': (abs(value) & -abs(value)).bit_length() - 1 if value else None, 'positive_height_bound': c == 1 and mul > den and (x > 0)}

def run():
    out = {'blocks': {'A': list(data(A)), 'B': list(data(B))}, 'ternary_covers': [finite_cover(k) for k in (32, 64, 96)], 'repeat_checks': []}
    for copies in (1, 2, 4, 8):
        _, _, _, r = data(B * copies)
        out['repeat_checks'].append(repeated_shadow(r, B, copies))
    n = 24243964936191
    x = 239406129505223
    out['fixed_original_history'] = {'n': n, 'm': (n - 1) // 2, 'input_clock': 49, 'output_clock': 48, 'x': x, 'y': x - 1, 'continuation': actual_continuation(x, (A, B))}
    iw, ow = ('1001100', '0111000')
    xi, yi = (orbit_word(27, iw, 5), orbit_word(26, ow, 5))
    require(xi is not None and yi is not None and (xi[0] == 27) and (yi[0] == 26), 'xi is not None and yi is not None and (xi[0] == 27) and (yi[0] == 26)')
    require(not set(xi[1]) & set(yi[1]), 'not set(xi[1]) & set(yi[1])')
    im, ic, iden, _ = data(iw, 5)
    om, oc, oden, _ = data(ow, 5)
    require((im, iden) == (om, oden) and oc - ic == im - iden, '(im, iden) == (om, oden) and oc - ic == im - iden')
    out['quinary_disjoint_cycles'] = {'input': xi[1], 'output': yi[1], 'input_word': iw, 'output_word': ow, 'multiplier': str(F(im, iden)), 'input_shadow': (im - iden) * 27 + ic, 'output_shadow': (om - oden) * 26 + oc}
    bm, bc, bd, _ = data(B)
    signed_fixed = F(bc, bm - bd)
    require((bm - bd) * signed_fixed - bc == 0, '(bm - bd) * signed_fixed - bc == 0')
    out['signed_shadow_zero'] = str(signed_fixed)
    return out

"""Exact author evidence: parent checks."""
from util.common import require, output_folder

OUT = output_folder('parent_checks')
'Exact author checks for the fiber-complete parent and its first-return map.'
from pathlib import Path
import json

def val(n, p):
    require(n > 0, 'n > 0')
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s

def canonical(a):
    s = val(a, 3)
    return a // 3 ** s * 2 ** s

def rank(n):
    return canonical(n + 1)

def coordinates(r):
    require(r > 0 and r % 2 == 0 and r % 3, 'r > 0 and r % 2 == 0 and r % 3')
    i = val(r, 2)
    return (i, r // 2 ** i)

def endpoint(r):
    i, w = coordinates(r)
    return 3 ** i * w - 1

def parent(r):
    i, w = coordinates(r)
    z = 3 ** i * w
    if z % 4 == 3:
        return ((z + 1) // 2, 1)
    if i >= 2:
        return ((3 ** (i - 1) * w + 1) // 2, 2)
    require(r % 8 == 6, 'r % 8 == 6')
    return (canonical((r + 2) // 4), 2)

def step(n, m=3, eps=1):
    return n // 2 if n % 2 == 0 else (m * n + eps) // 2

def first_return(y, modulus=6, residue=2, m=3, eps=1):
    require(y % modulus == residue, 'y % modulus == residue')
    z = y
    word = []
    while True:
        word.append('O' if z % 2 else 'E')
        z = step(z, m, eps)
        if z % modulus == residue:
            return (z, ''.join(word))
        require(len(word) <= 4 * y.bit_length() + 20, 'len(word) <= 4 * y.bit_length() + 20')

def main():
    out = {'return_checks': 0, 'odd_map_checks': 0, 'fixed_horizon_families': [], 'valuation_recharge': []}
    for r in range(2, 12001, 2):
        if r % 3 == 0:
            continue
        p, cost = parent(r)
        y, word = first_return(endpoint(r))
        require(y == endpoint(p), (r, p, y, word))
        require(word.count('E') == cost, "word.count('E') == cost")
        require(word.startswith('E' * cost), "word.startswith('E' * cost)")
        require(set(word[cost:]) <= {'O'}, "set(word[cost:]) <= {'O'}")
        require(canonical(y + 1) == p, 'canonical(y + 1) == p')
        out['return_checks'] += 1
    for n in range(1, 12002, 2):
        a = val(3 * n + 1, 2)
        m = (3 * n + 1) // 2 ** a
        r = rank(n)
        for _ in range(a // 2):
            r, _ = parent(r)
        require(r == rank(m), (n, a, m, r, rank(m)))
        out['odd_map_checks'] += 1
    for k in range(1, 9):
        i = 3 if k == 1 else 1 + 4 ** (k - 1)
        original = 2 ** i
        r = original
        for j in range(1, k + 1):
            r, cost = parent(r)
            expected = 2 + 3 ** j * (3 ** (i - 1) - 1) // 2 ** (2 * j - 1)
            require(cost == 1, 'cost == 1')
            require(r == expected and r > original, (k, i, j))
        out['fixed_horizon_families'].append({'steps': k, 'exponent': i, 'original_bits': original.bit_length(), 'last_rank_bits': r.bit_length()})
    for t in range(1, 41):
        k = 6 * t + 1
        w = (2 ** (k + 1) - 1) // 3
        r = 2 * w
        p, cost = parent(r)
        require(w % 2 and w % 3 and (p == 2 ** k) and (cost == 1), 'w % 2 and w % 3 and (p == 2 ** k) and (cost == 1)')
        out['valuation_recharge'].append({'k': k, 'parent_valuation': val(p, 2)})
    controls = {}
    for name, y, modulus, residue, m, eps in [('three_minus', 10, 6, 4, 3, -1), ('five_plus', 208, 10, 8, 5, 1)]:
        target, word = first_return(y, modulus, residue, m, eps)
        require(target == y, 'target == y')
        controls[name] = {'endpoint': y, 'word': word, 'even_steps': word.count('E')}
        z = 21
        for _ in range(3):
            z = step(z, m, eps)
        require(z != step(5, m, eps), 'z != step(5, m, eps)')
        controls[name]['unmodified_sibling_fails_at_5'] = True
    out['controls'] = controls
    out['all_checks_passed'] = True
    path = OUT / 'checks.json'
    path.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v if not isinstance(v, list) else len(v) for k, v in out.items()}, indent=2))

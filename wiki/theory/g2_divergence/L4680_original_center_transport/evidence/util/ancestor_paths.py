"""Bounded search for genuine paid joining ancestors of the fixed fixtures.

Search bounds are discovery limits, not a complete inverse-tree certificate.
Every returned witness is checked by its literal whole forward word.
"""
from checks import require
import json
from math import log2
from transport import HERE, EV, val
from one_block import J, cheaper
from core import T, d

def blocks(x, emax):
    for e in range(emax + 1):
        z = (x << e) + 1
        kmax = val(z, 3)
        for k in range(1, kmax + 1):
            u = (z // 3 ** k << k) - 1
            require(u > 0 and u % 2 == 1, 'ancestor_paths: obligation 20')
            yield (u, e, k)

def replay(u, path, target):
    x = u
    bits = []
    for e, k in reversed(path):
        for _ in range(k):
            require(x % 2 == 1, 'ancestor_paths: obligation 29')
            bits.append('1')
            x = T(x)
        for _ in range(e):
            require(x % 2 == 0, 'ancestor_paths: obligation 33')
            bits.append('0')
            x = T(x)
    require(x == target, 'ancestor_paths: obligation 36')
    return ''.join(bits)

def search(n, clock, depth=12, width=500, emax=24):
    target = n
    for _ in range(clock):
        target = T(target)
    price = J(n)
    frontier = [(target, ())]
    seen = {target}
    rows = []
    for level in range(1, depth + 1):
        new = []
        for x, path in frontier:
            for u, e, k in blocks(x, emax):
                if u in seen:
                    continue
                seen.add(u)
                pp = path + ((e, k),)
                if cheaper(u, price):
                    word = replay(u, pp, target)
                    require(J(u) < price, 'ancestor_paths: obligation 58')
                    return dict(found=True, clock=clock, blocks=level, ancestor=str(u), source_price_bits=log2(J(u)), original_price_bits=log2(price), log2_price_ratio=log2(J(u)) - log2(price), word=word, backward_blocks=list(pp), states_seen=len(seen), search_levels=rows, bound=dict(depth=depth, width=width, emax=emax))
                if u % 3:
                    new.append((u, pp))
        if not new:
            rows.append(dict(level=level, retained=0))
            break
        new.sort(key=lambda z: J(z[0]))
        frontier = new[:width]
        rows.append(dict(level=level, generated=len(new), retained=len(frontier), best_price_ratio=log2(J(frontier[0][0])) - log2(price)))
    return dict(found=False, clock=clock, states_seen=len(seen), search_levels=rows, bound=dict(depth=depth, width=width, emax=emax))

def main():
    obj = json.loads((EV / 'assets/circuits.json').read_text())
    n = int(obj['final']['n'])
    out = {}
    for clock in (1, 36, 632, 785):
        result = search(n, clock)
        expected = {1: 83403, 36: 85187, 632: 84525, 785: 83939}
        require(not result['found'] and result['states_seen'] == expected[clock],
                (clock, 'retained bounded beam result'))
        out['stress_' + str(clock)] = result
        print('stress', clock, {k: v for k, v in result.items() if k not in ('ancestor', 'word', 'search_levels')}, flush=True)
    (HERE / 'ancestor_paths.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()

"""A finite affine graph conditioned on one whole positive cyclic source.

Only the actual next block is required.  There is no all-continuations filter.
All arithmetic is exact.  A finite empty panel is not a global obstruction.
"""

from storage import output_path
from fractions import Fraction as F
from collections import deque
from itertools import product
import json
from pathlib import Path
from affine_checks import affine, compose, fixed, cycle


def cyclic_vertices(adj):
    rev = [[] for _ in adj]
    for i, row in enumerate(adj):
        for j in row:
            rev[j].append(i)
    seen = set()
    order = []
    for start in range(len(adj)):
        if start in seen:
            continue
        stack = [(start, False)]
        while stack:
            i, done = stack.pop()
            if done:
                order.append(i)
            elif i not in seen:
                seen.add(i)
                stack.append((i, True))
                stack.extend(((j, False) for j in adj[i] if j not in seen))
    seen.clear()
    cyc = set()
    for start in reversed(order):
        if start in seen:
            continue
        seen.add(start)
        todo = [start]
        component = []
        while todo:
            i = todo.pop()
            component.append(i)
            for j in rev[i]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        if len(component) > 1 or start in adj[start]:
            cyc.update(component)
    return cyc


def cycle_through(start, adj):
    previous = {}
    todo = deque()
    for j in adj[start]:
        if j == start:
            return [start, start]
        previous[j] = start
        todo.append(j)
    while todo:
        i = todo.popleft()
        for j in adj[i]:
            if j == start:
                path = [i]
                while path[-1] != start:
                    path.append(previous[path[-1]])
                return list(reversed(path)) + [start]
            if j not in previous:
                previous[j] = i
                todo.append(j)
    raise AssertionError('SCC claimed a cycle but no return found')


def panel(name, blocks, base=1, ib=2, jlo=-12, jhi=4, mb=128, charge=2):
    w = sum(blocks, ())
    xs = cycle(w)
    q = xs[0]
    if not q == min(xs) > 0:
        raise RuntimeError('Failed obligation: q == min(xs) > 0')
    d = q.denominator
    phase_values = []
    ix = 0
    for b in blocks:
        x = xs[ix]
        if not (x * d).denominator == 1:
            raise RuntimeError('Failed obligation: (x * d).denominator == 1')
        phase_values.append(int(x * d))
        ix += len(b)
    L = 2 ** (-jlo) * 3**ib
    slopes = {
        (i, j): int(F(base) * F(3) ** i * F(2) ** j * L)
        for i, j in product(range(-ib, ib + 1), range(jlo, jhi + 1))
    }
    states = []
    target_values = []
    for phase, x in enumerate(phase_values):
        for (i, j), ll in slopes.items():
            residue = (L - ll * x) * pow(d, -1, 2 * L) % (2 * L)
            first = -mb * L + (residue + mb * L) % (2 * L)
            for M in range(first, mb * L + 1, 2 * L):
                numerator = ll * x + M * d
                if not numerator % L == 0:
                    raise RuntimeError('Failed obligation: numerator % L == 0')
                y = numerator // L
                if not y % 2:
                    raise RuntimeError('Failed obligation: y % 2')
                if y > 0:
                    states.append((phase, i, j, M))
                    target_values.append(y)
    index = {st: i for i, st in enumerate(states)}
    adj = [[] for _ in states]
    words = {}
    for si, (phase, i, j, M) in enumerate(states):
        u = blocks[phase]
        pn = (phase + 1) % len(blocks)
        xn = phase_values[pn]
        y = target_values[si]
        A = 0
        v = []
        for N in range(1, len(u) + charge + 1):
            y = 3 * y + d
            e = (y & -y).bit_length() - 1
            if not e >= 1:
                raise RuntimeError('Failed obligation: e >= 1')
            y >>= e
            A += e
            v.append(e)
            di, dj = (N - len(u), sum(u) - A)
            if abs(di) > charge or abs(dj) > charge:
                continue
            ij = (i + di, j + dj)
            if ij not in slopes:
                continue
            num = L * y - slopes[ij] * xn
            if num % d:
                continue
            Mn = num // d
            sn = (pn, *ij, Mn)
            if sn in index:
                ti = index[sn]
                adj[si].append(ti)
                words[si, ti] = tuple(v)
                Hs = (F(slopes[i, j], L), F(M, L))
                Ht = (F(slopes[ij], L), F(Mn, L))
                if not compose(affine(v), Hs) == compose(Ht, affine(u)):
                    raise RuntimeError(
                        'Failed obligation: compose(affine(v), Hs) == compose(Ht, affine(u))'
                    )
    cyc = cyclic_vertices(adj)
    if name == 'graph':
        return dict(
            states=states,
            adj=adj,
            words=words,
            tv=target_values,
            pv=phase_values,
            cyc=cyc,
            slopes=slopes,
            L=L,
            d=d,
            q=q,
        )
    dips = {
        i
        for i, st in enumerate(states)
        if st[0] == 0 and target_values[i] < phase_values[0]
    }
    hit = sorted(cyc & dips, key=lambda i: target_values[i])
    result = dict(
        name=name,
        base=base,
        blocks=blocks,
        source_min=str(q),
        offset=d,
        box=dict(ib=ib, jlo=jlo, jhi=jhi, mb=mb, charge=charge),
        states=len(states),
        edges=sum(map(len, adj)),
        cyclic=len(cyc),
        minimum_phase_dips=len(dips),
        recurrent_dips=len(hit),
    )
    if hit:
        path = cycle_through(hit[0], adj)
        U = sum((blocks[states[i][0]] for i in path[:-1]), ())
        V = sum((words[i, j] for i, j in zip(path, path[1:])), ())
        phase, i, j, M = states[path[0]]
        H = (F(slopes[i, j], L), F(M, L))
        if not (len(U) == len(V) and sum(U) == sum(V)):
            raise RuntimeError(
                'Failed obligation: len(U) == len(V) and sum(U) == sum(V)'
            )
        if not compose(affine(V), H) == compose(H, affine(U)):
            raise RuntimeError(
                'Failed obligation: compose(affine(V), H) == compose(H, affine(U))'
            )
        if not H[0] * fixed(U) + H[1] == fixed(V) < q:
            raise RuntimeError(
                'Failed obligation: H[0] * fixed(U) + H[1] == fixed(V) < q'
            )
        if name == 'binary' and base == 1:
            if not len(set(cycle(w))) == 17:
                raise RuntimeError('Failed obligation: len(set(cycle(w))) == 17')
            if not (len(V) == 34 and len(set(cycle(V))) == 34):
                raise RuntimeError(
                    'Failed obligation: len(V) == 34 and len(set(cycle(V))) == 34'
                )
        result['witness'] = dict(
            source=U,
            target=V,
            H=list(map(str, H)),
            target_start=str(fixed(V)),
            target_min=str(min(cycle(V))),
            source_periods=len(U) // len(w),
            state_path=[
                [s[0], str(F(slopes[s[1], s[2]], L)), str(F(s[3], L))]
                for s in (states[i] for i in path)
            ],
        )
    if name == 'native13':
        seed = (0, 0, -4, 145 * L // 16)
        if not (seed in index and index[seed] in cyc & dips):
            raise RuntimeError(
                'Failed obligation: seed in index and index[seed] in cyc & dips'
            )
        result['period_tripling_seed_recurrent'] = True
    if name == 'native5':
        if not not hit:
            raise RuntimeError('Failed obligation: not hit')
    return result


def main():
    native13 = [(1, 1, 1, 1, 4)]
    native5 = [(1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)]
    binary = [(1,) * 4 + (2,) * 4, (1,) * 3 + (2,) * 6]
    results = []
    for name, blocks, base in [('native13', native13, 1), ('native5', native5, 1)] + [
        ('binary', binary, b) for b in (1, 11, 121, 175, 529)
    ]:
        result = panel(name, blocks, base)
        results.append(result)
        print(json.dumps(result), flush=True)
    output_path('cyclic_source.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()

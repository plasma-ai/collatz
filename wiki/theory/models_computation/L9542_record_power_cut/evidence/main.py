"""Exact record renewal through 2048, square-root cut bands through 32768,
rate-dependent pressures, native counterfamilies and preserved control cycles.
"""

from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))
from hf_native import require
from hf_coverage import intervals_from
from hf_rotation import cmp, sub


def step(x, a=3, c=1):
    return (a*x+c)//2 if x % 2 else x//2


def inverse_tree(y):
    todo, out = [(y, 0)], {}
    while todo:
        x, m = todo.pop()
        require(x not in out, ('repeated inverse-tree source', y, x))
        out[x] = m
        if 0 < 2*x < y:
            todo.append((2*x, m+1))
        if (2*x-1) % 3 == 0:
            u = (2*x-1)//3
            if u % 2 and 0 < u < y:
                todo.append((u, m+1))
    return out


def parents(y):
    todo, seen, out = [(y, 0, 0)], set(), []
    while todo:
        x, m, high = todo.pop()
        require(x not in seen, ('repeated record-tree source', y, x))
        seen.add(x)
        children = []
        if 0 < 2*x < y:
            children.append(2*x)
        if (2*x-1) % 3 == 0:
            u = (2*x-1)//3
            if u % 2 and 0 < u < y:
                children.append(u)
        for u in children:
            if u > high:
                out.append((u, m+1))
            todo.append((u, m+1, max(high, u)))
    return out


def cut(y, pp):
    todo, boundary, internal = [(y, 0)], [], []
    threshold = isqrt(y)
    while todo:
        z, ell = todo.pop()
        if z <= threshold:
            boundary.append((z, ell))
        else:
            internal.append((z, ell))
            todo.extend((r, ell+m) for r, m in pp[z])
    return boundary, internal


def renewal(quick):
    limit = 256 if quick else 2048
    beta = Fraction(63, 64)
    kk, dd, pp = [Fraction(0)], [0], [[]]
    vertices = 0
    violations = 0
    max_parents = (0, 0)
    for y in range(1, limit+1):
        tree = inverse_tree(y)
        # Independently recognize first-record parents by forward replay.
        direct = []
        for r, length in tree.items():
            if r == y:
                continue
            x = r
            for j in range(1, length+1):
                x = step(x)
                if x > r:
                    if j == length and x == y:
                        direct.append((r, length))
                    break
        pp.append(parents(y))
        require(sorted(direct) == sorted(pp[y]), ('parent mismatch', y))
        kk.append(sum((beta**m / x**2 for x, m in tree.items()), Fraction(0)))
        dd.append(max(tree.values()))
        require(kk[y] == Fraction(1, y**2)+sum(
            (beta**m*kk[r] for r, m in pp[y]), Fraction(0)), y)
        require(dd[y] == max([0]+[m+dd[r] for r, m in pp[y]]), y)
        require(all(2*y-1 <= 3*r < 3*y for r, m in pp[y]), y)
        vertices += len(tree)
        max_parents = max(max_parents, (len(pp[y]), y))
        violations += sum(beta**(4*m)*Fraction(y, r) > 1 for r, m in pp[y])
        if y > 1:
            boundary, internal = cut(y, pp)
            rhs = sum((beta**m*kk[r] for r, m in boundary), Fraction(0))
            rhs += sum((beta**m/Fraction(r**2) for r, m in internal), Fraction(0))
            require(rhs == kk[y], ('cut identity', y))
    if not quick:
        require((vertices, max_parents, violations) == (4815, (68, 1619), 685))
    print(f'renewal endpoints={limit}, native vertices={vertices}')


def pressure(quick):
    limit = 4096 if quick else 32768
    pp = [[]]+[parents(y) for y in range(1, limit+1)]
    nonempty = []
    for y in range(2, limit+1):
        boundary, _ = cut(y, pp)
        threshold = isqrt(y)
        require(len({r for r, m in boundary}) == len(boundary), y)
        require(all(2*threshold+1 <= 3*r <= 3*threshold for r, m in boundary), y)
        if not boundary:
            continue
        nonempty.append(y)
        for t in [2, 8, 32, 128, 1024]:
            terms = [Fraction(y, r)**t / 2**m for r, m in boundary]
            # These are finite obstructions, not eventual counterexamples.
            if y > 2:
                require((sum(terms, Fraction(0)) > 1) == (t >= 8), (y, t))
                if t >= 8:
                    require(any(z > 1 for z in terms), (y, t))
        if y == 3644:
            require(sorted(boundary) == [(41, 38), (47, 35), (54, 40), (55, 40)])
    expected = [2, 890, 1079, 1619, 2429, 3644, 4616]
    require(nonempty == [y for y in expected if y <= limit], nonempty)
    print(f'cut-band endpoints={limit}, nonempty roots={nonempty}')


def native_families():
    for h in [2, 3, 5, 9, 17, 53]:
        source, y = 2**h-1, 3**h-1
        chain = [2**j*3**(h-j)-1 for j in range(h+1)]
        require(chain[-1] == source and chain[0] == y)
        require(all(step(a) == b and b > a for b, a in zip(chain, chain[1:])))
        require(source > isqrt(y))
        require(Fraction(63, 64)**(4*h)*Fraction(y, source) > 1)
    for e in [3, 9, 41, 129, 1025]:
        y, r = 2**e, (2**(e+1)-1)//3
        require(e % 2 == 1 and r % 2 == 1 and step(r) == y > r)
        require(2*(y+1) == 3*(r+1))
    for h in [13, 41, 53, 307, 665, 2049]:
        e = (3**h).bit_length()-1-h
        r = 2**e*(2**h-1)
        x, length, seen = r, 0, {r}
        while True:
            x = step(x)
            length += 1
            require(x not in seen)
            seen.add(x)
            if x > r:
                break
            require(length <= e+h)
        require(e < length <= e+h)
        require(2*(x+1) <= 3*(r+1) and x % 4 != 0)
        require((r & -r) == 2**e)


def relative_growth_and_controls():
    for h in [12, 41, 53, 306, 665]:
        m = (3**h).bit_length()-1
        e = m-h
        source, endpoint = 2**e*(2**h-1), 3**h-1
        x, trace = source, [source]
        for b in [0]*e+[1]*h:
            require(x % 2 == b)
            x = step(x)
            trace.append(x)
        require(x == endpoint and endpoint < 4*source)
        require(max(trace[:-1]) < endpoint and len(set(trace)) == len(trace))
        bits = ([0]*e+[1]*h)[::-1]
        for i in range(len(bits)-5):
            pattern = bits[i:i+6]
            require(6 not in intervals_from(pattern, 0))
            height = low = high = (0, 0)
            for b in pattern:
                height = (height[0]-1, height[1]+b)
                low = height if cmp(height, low) < 0 else low
                high = height if cmp(height, high) > 0 else high
            require(cmp(sub(high, low), (0, 1)) >= 0)
    cycles = [(3, -1, [1]), (3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [1, 3, 8, 4, 2])]
    for a, c, cycle in cycles:
        require(all(step(x, a, c) == y for x, y in zip(cycle, cycle[1:]+cycle[:1])))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    tests = [('exact rational renewal and depth/cut identities', lambda: renewal(args.quick)),
             ('distinct boundary sources, source band and exact rate tests', lambda: pressure(args.quick)),
             ('native odd spine and both local-potential counterfamilies', native_families),
             ('relative-growth paths and preserved control cycles', relative_growth_and_controls)]
    for name, function in tests:
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

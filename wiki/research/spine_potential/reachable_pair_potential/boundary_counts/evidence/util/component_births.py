from .checks import require

"""Exact original-pair activation charges in the growing first-exit forest.

No orbit after the physical boundary is followed or guessed. Positive
variation is charged only when the resulting component still has an exit.
Output integers determine the dyadic weighted partial sums; decimals are
diagnostic only. One invocation is single-threaded.
"""
from array import array
from fractions import Fraction
import argparse
import json
import math

def run(k, multiplier=3, sign=1, ray=False, audit=False):
    end = (1 << k) - 1
    parent = array('I', range(end + 1))
    size = array('I', [1]) * (end + 1)
    closed = bytearray(end + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    mass = energy = total_charge = total_absorption = 0
    rows = []
    charge = absorption = unary = binary = 0
    largest = [0, 0, []]
    bank = Fraction(0)
    events = []
    for n in range(1, end + 1):
        target = 2 * n + 1 if ray else (multiplier * n + sign) // 2 if n & 1 else n // 2
        neighbors = []
        self_edge = target == n
        if target < n:
            neighbors.append(target)
        if ray:
            odd_parent = (n - 1) // 2 if n & 1 and n > 1 else 0
        else:
            odd_parent = (2 * n - sign) // multiplier if (2 * n - sign) % multiplier == 0 else 0
        if 0 < odd_parent < n:
            neighbors.append(odd_parent)
        reps = [find(x) for x in neighbors]
        distinct = list(dict.fromkeys(reps))
        was = [(r, size[r], bool(closed[r])) for r in distinct]
        now_closed = self_edge or len(distinct) != len(reps) or any((c for _, _, c in was))
        old_open = [s for _, s, c in was if not c]
        mass -= sum(old_open)
        energy -= sum((s * s for s in old_open))
        new_size = 1 + sum((s for _, s, _ in was))
        if not now_closed:
            require(len(old_open) == len(distinct), 'exact obligation failed')
            mass += new_size
            energy += new_size * new_size
            q = new_size * new_size - sum((s * s for s in old_open))
            cross = 2 * old_open[0] * old_open[1] if len(old_open) == 2 else 0
            unary += 1 + 2 * sum(old_open)
            binary += cross
            require(q == 1 + 2 * sum(old_open) + cross, 'exact obligation failed')
            a = 0
        else:
            q = 0
            a = sum((s * s for s in old_open))
        root = max([(n, 1)] + [(r, s) for r, s, _ in was], key=lambda v: v[1])[0]
        parent[n] = root
        for r in distinct:
            parent[r] = root
        size[root] = new_size
        closed[root] = now_closed
        charge += q
        absorption += a
        total_charge += q
        total_absorption += a
        require(energy == total_charge - total_absorption, 'exact obligation failed')
        if audit:
            events.append((q, a, mass, energy))
        if q > largest[0]:
            largest = [q, n, old_open]
        if n & n + 1 == 0:
            j = (n + 1).bit_length() - 2
            check_mass = sum((size[r] for r in range(1, n + 1) if parent[r] == r and (not closed[r])))
            check_energy = sum((size[r] ** 2 for r in range(1, n + 1) if parent[r] == r and (not closed[r])))
            require(check_mass == mass and check_energy == energy, 'exact obligation failed')
            bank += Fraction(charge, 1 << 8 * j // 5)
            rows.append(dict(j=j, end=n, charge=charge, unary=unary, binary=binary, absorption=absorption, active_mass=mass, active_second=energy, largest_charge=largest, normalized_8_5=float(Fraction(charge, 1 << 8 * j // 5)), cumulative_8_5=float(bank), cumulative_exact=str(bank)))
            charge = absorption = unary = binary = 0
            largest = [0, 0, []]
    if ray:
        require(total_charge == 3 * ((1 << k) - 1) - 2 * k, 'exact obligation failed')
        require(total_absorption == 0, 'exact obligation failed')
    result = dict(k=k, multiplier=multiplier, sign=sign, ray=ray, rows=rows)
    if audit:
        result['events'] = events
    return result

def direct_audit(k=8):
    output = []
    for multiplier, sign, ray in ((3, 1, False), (3, -1, False), (5, 1, False), (3, 1, True)):
        result = run(k, multiplier, sign, ray, audit=True)
        previous_pairs = set()
        for n, event in enumerate(result['events'], 1):
            groups = {}
            for source in range(1, n + 1):
                x = source
                seen = set()
                while x <= n and x not in seen:
                    seen.add(x)
                    root = x
                    x = 2 * x + 1 if ray else (multiplier * x + sign) // 2 if x & 1 else x // 2
                if x > n:
                    groups.setdefault(root, []).append(source)
            pairs = {(a, b) for sources in groups.values() for a in sources for b in sources}
            direct = (len(pairs - previous_pairs), len(previous_pairs - pairs), sum(map(len, groups.values())), len(pairs))
            require(direct == event, (multiplier, sign, ray, n, direct, event))
            previous_pairs = pairs
        output.append(dict(multiplier=multiplier, sign=sign, ray=ray, every_boundary_through=(1 << k) - 1, passed=True))
    return output

def sparse_birth_family(h):
    a = 4 * 3 ** h - 1
    n = 2 * a
    root = (3 * a + 1) // 2
    require(root < n and (3 * root + 1) // 2 > n, 'exact obligation failed')
    require((2 * n - 1) % 3 != 0, 'exact obligation failed')
    todo = [root]
    seen = {root}
    for x in todo:
        candidates = [2 * x]
        if x % 3 == 2:
            candidates.append((2 * x - 1) // 3)
        for y in candidates:
            if 0 < y < n:
                require(y not in seen, 'a repeated ancestor would contradict finite escape')
                seen.add(y)
                todo.append(y)
                require(len(todo) <= 2000000, 'finite census cap; abort, do not report a partial size')
    b = len(seen)
    require(b >= h + 2, 'exact obligation failed')
    return dict(h=h, a=a, boundary=n, root=root, old_component_size=b, unary_pair_charge=2 * b + 1, exponent=math.log(b) / math.log(n))
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--k', type=int, default=20)
    p.add_argument('--multiplier', type=int, default=3)
    p.add_argument('--sign', type=int, default=1)
    p.add_argument('--ray', action='store_true')
    p.add_argument('--family', action='store_true')
    p.add_argument('--audit', action='store_true')
    args = p.parse_args()
    if args.audit:
        print(json.dumps(direct_audit(), indent=2))
    elif args.family:
        for h in range(1, 15):
            print(json.dumps(sparse_birth_family(h)), flush=True)
    else:
        print(json.dumps(run(args.k, args.multiplier, args.sign, args.ray), indent=2))

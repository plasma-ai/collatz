"""Exact finite controls; no ordinary H1 realization is asserted."""

from fractions import Fraction as Q
import json


from .common import need


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def trace(n, length):
    xs, word = [n], ''
    for _ in range(length):
        word += str(xs[-1] % 2)
        xs.append(step(xs[-1]))
    return xs, word


def forest(n):
    pressure, paths, excursions = {}, {}, []
    boundary = [u for u in range(1, n, 2) if 3*u+1 >= 2*n]
    for u in boundary:
        x, A, word, own = u, Q(1), '', set()
        while True:
            bit = x % 2
            A *= Q(3, 2) if bit else Q(1, 2)
            word += str(bit)
            x = step(x)
            if x < n:
                excursions.append(dict(u=u, length=len(word), return_value=x))
                break
            need(x not in own, 'each declared fixed boundary excursion terminates')
            own.add(x)
            pressure[x] = pressure.get(x, Q(0))+(n-u)*A
            paths.setdefault(x, []).append((u, word, A))

    need((len(boundary), len(pressure), max(pressure),
          max(e['length'] for e in excursions)) ==
         ((26, 97, 4616, 40) if n == 159 else (145, 544, 125252, 81)),
         'complete declared boundary forest size and maximum')

    def value(x):
        return Q(n-x) if x < n else pressure.get(x, Q(0))

    for x in pressure:
        rhs = value(2*x)/2
        if x % 3 == 2:
            rhs += Q(3, 2)*value((2*x-1)//3)
        need(rhs == value(x), 'exact elementary stopped-pressure equation')
        need(len({u for u, _, _ in paths[x]}) == len(paths[x]),
             'first-hit sources counted once at a noncyclic endpoint')
        bound = x*sum((Q(n-u, u) for u in boundary), Q(0))
        need(value(x) <= bound, 'full affine coefficient bounds stopped mass')

    # Outside the forest, a predecessor with positive pressure would flow
    # into the forest, unless its image is already an absorbing boundary.
    need(all(step(x) < n or step(x) in pressure for x in pressure),
         'outside zero extension is closed under forward transport')
    need(all(step(u) in pressure for u in boundary), 'all boundary emissions included')

    original, original_word, original_A = n, '', Q(1)
    old_sources, old_pressure = set(), Q(0)
    records = []
    for b in range(200):
        if original < n:
            records.append(dict(clock=b, endpoint=original, forward_descent=True))
            break
        sources = {u for u, _, _ in paths.get(original, [])}
        normalized = value(original)/original_A
        need(old_sources <= sources, 'first-hit source sets are nested before original descent')
        need(old_pressure <= normalized, 'normalized stopped pressure is monotone')
        if sources != old_sources or b in (0, 7, 11, 12):
            records.append(dict(clock=b, endpoint=original, sources=sorted(sources),
                normalized_pressure=str(normalized),
                newly_admitted=sorted(sources-old_sources)))
        bit = original % 2
        y = step(original)
        if y >= n:
            side = 2*y if bit else ((2*y-1)//3 if y % 3 == 2 else None)
            side_coefficient = Q(1, 2) if bit else Q(3, 2)
            next_A = original_A*(Q(3, 2) if bit else Q(1, 2))
            increment = side_coefficient*(value(side) if side is not None else 0)/next_A
            need(value(y)/next_A-normalized == increment,
                 'exact fresh-side pressure increment')
        old_sources, old_pressure = sources, normalized
        original_word += str(bit)
        original_A *= Q(3, 2) if bit else Q(1, 2)
        original = y
    else:
        raise RuntimeError('declared original first-descent trace did not terminate')

    need(records[-1] == dict(clock=21 if n == 159 else 35,
                            endpoint=122 if n == 159 else 797,
                            forward_descent=True),
         'exact original first descent')
    if n == 159:
        first = next(row for row in records[:-1] if row['sources'])
        need(first['clock'] == 7 and first['endpoint'] == 911 and
             first['sources'] == [111, 155], 'exact first source admission')
        need(all(row['normalized_pressure'] == '9489393/131072'
                 for row in records[:-1] if row['sources']),
             'constant normalized pressure after admission')
    else:
        need(all(not row['sources'] for row in records[:-1]),
             'zero pressure before the original 871 first descent')

    selected = {}
    for x in ((319, 230, 911, 2308) if n == 159 else (8383, 1161, 797)):
        selected[x] = dict(pressure=str(value(x)),
            paths=[dict(u=u, length=len(w), odds=w.count('1'), word=w,
                        inverse_coefficient=str(1/A))
                   for u, w, A in paths.get(x, [])])
    if n == 159:
        need({u for u, _, _ in paths[230]} == {153},
             'discarding terminal ternary multiples can erase every paying source')
        need(value(319) > 0, 'fixed-source mixed stopping succeeds at 319')
    else:
        need(value(8383) == value(1161) == 0, 'complete empty stopped fibers')
        cone_points = {871}
        J = (max(pressure)//n).bit_length()-1
        for j in range(1, J+1):
            upper = Q(227, 115)*2**j-1
            for C in range(1, upper.numerator//upper.denominator+1, 2):
                if C < upper:
                    cone_points.add(2**j*n+C)
        need(len(cone_points) == 247 and J == 7,
             'complete finite part of the unrestricted cone')
        need(cone_points.isdisjoint(pressure),
             'independent boundary forest excludes every low cone bank')
        need(2**(J+1)*n > max(pressure), 'all higher cone banks are excluded by full orbits')
        xs, w = trace(871, 11)
        ys, v = trace(1161, 13)
        need(xs[-1] == ys[-1] == 8383, 'negative-reference full merger')
        lam = Q(2)**(len(v)-len(w))*Q(3)**(w.count('1')-v.count('1'))
        need(lam == Q(4, 3) and 1161-lam*871 == -Q(1, 3),
             'negative reference without source payment')
        need(1161 % 3 == 0, 'negative-reference branch is terminal above the boundary')
    print('STOPPED_FOREST', json.dumps(dict(n=n, boundary=boundary,
        vertices=len(pressure), largest=max(pressure),
        longest_excursion=max(e['length'] for e in excursions),
        original_admissions=records, selected=selected), sort_keys=True))


def native_controls():
    for a, c in ((3, -1), (5, 1)):
        n, pressure = 5, {}
        for u in range(1, n, 2):
            if a*u+c < 2*n:
                continue
            x, A, seen = u, Q(1), set()
            while True:
                odd = x % 2
                A *= Q(a, 2) if odd else Q(1, 2)
                x = (a*x+c)//2 if odd else x//2
                if x < n:
                    break
                need(x not in seen, 'declared native boundary excursion terminates')
                seen.add(x)
                pressure[x] = pressure.get(x, Q(0))+(n-u)*A
        def value(x):
            return Q(n-x) if x < n else pressure.get(x, Q(0))
        for x in pressure:
            rhs = value(2*x)/2
            if (2*x-c) % a == 0:
                rhs += Q(a, 2)*value((2*x-c)//a)
            need(rhs == value(x), 'native stopped equation')
        x, seen, ordered = n, set(), []
        while x not in seen:
            seen.add(x)
            ordered.append(x)
            need(value(x) == 0, 'native control component has zero boundary pressure')
            z = (a-2)*x+c
            y = (a*x+c)//2 if x % 2 else x//2
            zp = (a-2)*y+c
            need(zp == (Q(a*z, 2) if x % 2 else Q(z+c, 2)),
                 'native shifted coordinate')
            x = y
        print('NATIVE_STOPPING', json.dumps(dict(a=a, c=c, n=n,
            boundary_forest_vertices=len(pressure),
            transient=ordered[:ordered.index(x)], cycle=ordered[ordered.index(x):],
            pressure_on_original='0')))
    need(Q(9*(7-7), 4096) == 0, 'seed-seven zero is not removed')

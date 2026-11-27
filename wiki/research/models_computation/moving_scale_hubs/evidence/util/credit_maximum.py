"""Complete finite tests for pooled credit and affine-word collisions.

All paths are ordinary integer paths. Cohort paths stop at an upper exit or
the minimum of their eventual internal cycle, using the retained finite graph.
Quarter potentials use integer floors at precision 2^-40. Those are an exact
rational diagnostic, not a claim that finite numerics prove a real asymptotic.
"""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict

from .arithmetic_cells import greedy_partition
from .block_transport import SCALE, root_floor
from .climbers import Reach, require


def step(n, q=3, c=1):
    return (q * n + c) // 2 if n & 1 else n // 2


def pooled(k, q=3, c=1):
    R, H, B = 1 << k, 1 << (3 * k), 1 << (k // 4)
    graph = Reach(H, q, c)
    mass = Counter(dict.fromkeys(range(1, R), 1))
    escaped = killed = stage = bank = deficit = variation = positives = 0
    Q0 = sum(root_floor(n, 4) for n in mass)
    Q1 = previous = None
    peak = 0
    rows = []
    while mass:
        cells, residual = (
            greedy_partition(mass, H, B) if stage and q == 3 else ([], mass.copy())
        )
        new = Counter()
        negative = positive = 0
        for a, spacing, length, weight in cells:
            delta = 0
            for v in (a + spacing * j for j in range(1 << length)):
                x, _, _, _, kind = graph.block(v, length)
                require(kind != 'exit', 'contracting cells do not exit')
                if kind == 'cycle':
                    killed += weight
                    end = 0
                else:
                    new[x] += weight
                    end = x
                delta += weight * (root_floor(end, 4) - root_floor(v, 4))
            require(delta <= 0, 'rounded cell contraction on this finite panel')
            negative -= delta
        for v, weight in residual.items():
            length = k if stage == 0 else max(1, v.bit_length() - 1)
            x, _, _, _, kind = graph.block(v, length)
            if kind == 'cycle':
                killed += weight
                end = 0
            elif kind == 'exit':
                escaped += weight
                end = H
            else:
                new[x] += weight
                end = x
            if stage:
                delta = weight * (root_floor(end, 4) - root_floor(v, 4))
                positive += max(delta, 0)
                negative += max(-delta, 0)
        current = sum(m * root_floor(v, 4) for v, m in new.items())
        current += escaped * root_floor(H, 4)
        if stage == 0:
            Q1 = current
            peak = Q1
        else:
            require(current - previous == positive - negative, 'stage identity')
            bank += negative
            paid = min(bank, positive)
            bank -= paid
            deficit += positive - paid
            variation += max(current - previous, 0)
            positives += positive
            peak = max(peak, current)
            require(deficit == peak - Q1, 'pooled credit equals running excess')
            require(bank == Q1 + deficit - current, 'exact bank balance')
        rows.append(
            dict(
                stage=stage + 1,
                Q=current,
                positive=positive,
                negative=negative,
                bank=bank,
                deficit=deficit,
                live=sum(new.values()),
            )
        )
        mass = new
        require(sum(mass.values()) + escaped + killed == R - 1, 'source conservation')
        previous = current
        stage += 1
        require(stage <= H, 'complete stopping')
    require(deficit == current - Q1 + bank, 'final credit conservation')
    # For j>=2, Q_j <= (p_j+R-1)/SCALE and Q_1 >= p_1/SCALE.
    # At j=1 the real excess is identically zero, without interval error.
    real_zero = all(row['Q'] + R - 1 < Q1 for row in rows[1:])
    if q == 3:
        require(real_zero, 'real scalar maximum exactly zero on this finite panel')
    return dict(
        q=q,
        c=c,
        k=k,
        R=R,
        H=H,
        stages=stage,
        exits=escaped,
        killed=killed,
        Q0=Q0,
        Q1=Q1,
        final=current,
        peak=peak,
        pooled=deficit,
        unused=bank,
        variation=variation,
        residual_positive=positives,
        scale=SCALE,
        real_peak_zero_certified=real_zero,
        rows=rows,
    )


def affine(positions, q=3):
    c = 0
    for j in positions:
        c = q * c + (1 << j)
    return c


def collision_family(m, q=3, sign=1):
    period = 2 if q == 3 else 4
    base_t = period * (m - 1) + 1
    suffix = 0
    while q ** (suffix + 1) <= 2 ** (base_t + suffix):
        suffix += 1
    total_t, total_o = base_t + suffix, 1 + suffix
    constants = []
    words = []
    for i in range(m):
        positions = [period * i] + list(range(base_t, total_t))
        words.append(positions)
        constants.append(sign * affine(positions, q))
    modulus = q**total_o
    require(len({c % modulus for c in constants}) == 1, 'collision family congruence')
    residue = constants[0] * pow(1 << total_t, -1, modulus) % modulus
    low = max(abs(c) for c in constants) + 1
    endpoint = residue + max(0, (low - residue + modulus - 1) // modulus) * modulus
    sources = []
    for c, positions in zip(constants, words):
        n, rem = divmod((1 << total_t) * endpoint - c, modulus)
        require(rem == 0 and 0 < n < endpoint, 'ordinary positive climbing source')
        v, actual = n, []
        for j in range(total_t):
            require(v != endpoint, 'the terminal hit is the first hit')
            if v & 1:
                actual.append(j)
            v = step(v, q, sign)
        require(actual == positions and v == endpoint, 'exact realized parity word')
        sources.append(n)
    require(len(set(sources)) == m, 'distinct initial integers')
    return dict(
        q=q,
        sign=sign,
        multiplicity=m,
        t=total_t,
        o=total_o,
        base_t=base_t,
        suffix=suffix,
        endpoint=endpoint,
        sources=sources,
        residue=constants[0] % modulus,
    )


def positive_window(t=12, o=8, source_bound=256, endpoint_bound=512):
    constants = [affine(js) for js in itertools.combinations(range(t), o)]
    mod, power = 3**o, 1 << t
    fibres = []
    for v in range(1, endpoint_bound + 1):
        ns = []
        for c in constants:
            n, rem = divmod(power * v - c, mod)
            if rem == 0 and 1 <= n < source_bound:
                x, odd = n, 0
                for _ in range(t):
                    odd += x & 1
                    x = step(x)
                require(x == v and odd == o, 'positive-window words')
                ns.append(n)
        require(len(set(ns)) == len(ns), 'no duplicate sources at fixed t,o')
        fibres.append((len(ns), v, ns))
    worst = max(fibres)
    empty = next(row for row in fibres if not row[0])
    return dict(
        t=t,
        o=o,
        modulus=mod,
        source_bound=source_bound,
        endpoint_bound=endpoint_bound,
        worst=worst,
        empty=empty,
        nonempty=sum(bool(row[0]) for row in fibres),
    )


def high_fibres(k, q, c):
    R, H = 1 << k, 1 << (3 * k)
    fibres = defaultdict(list)
    complete = Counter()
    for n in range(1, R):
        v, t, o, seen = n, 0, 0, set()
        while v not in seen:
            fibres[t, o, v].append(n)
            if v >= H:
                complete['upper_exit'] += 1
                break
            seen.add(v)
            o += v & 1
            v = step(v, q, c)
            t += 1
        else:
            complete['cycle'] += 1
    require(sum(complete.values()) == R - 1, 'complete finite graph classes')
    rows = []
    for numerator, denominator in ((5, 4), (3, 2), (2, 1), (3, 1)):
        threshold = 1 << ((k * numerator + denominator - 1) // denominator)
        candidates = [
            (len(ns), key, ns) for key, ns in fibres.items() if key[2] >= threshold
        ]
        worst = max(candidates, default=(0, None, []))
        rows.append(
            dict(threshold=threshold, power=[numerator, denominator], worst=worst)
        )
    return dict(q=q, c=c, k=k, R=R, H=H, complete=dict(complete), rows=rows)


def valuation(x, p):
    answer = 0
    while x and x % p == 0:
        x //= p
        answer += 1
    return answer


def burst_checks():
    rows = []
    for length in range(1, 65):
        v = 3**length - 1
        x = v
        for _ in range(length):
            require(x % 3 == 2, 'integral odd inverse')
            x = (2 * x - 1) // 3
        require(x == 2**length - 1, 'maximal odd inverse burst')
        next_length = valuation(2 * x + 1, 3)
        predicted = 0 if (length + 1) % 2 else 1 + valuation((length + 1) // 2, 3)
        require(next_length == predicted, 'LTE replenishment for ternary powers')
        rows.append((length, next_length))
    # Arbitrary cores restore any requested next burst at one unit of kernel depth.
    regeneration = []
    for target in range(1, 13):
        # 4*u-1=3^target*h; choose the least positive integral u coprime to 3.
        residue = pow(4, -1, 3**target)
        u = residue
        require(
            u % 3 != 0 and valuation(4 * u - 1, 3) >= target, 'replenishment witness'
        )
        v = 3 * u - 1
        x = (2 * v - 1) // 3
        require(valuation(v + 1, 3) == 1, 'initial burst exactly one')
        require(
            valuation(2 * x + 1, 3) >= target, 'arbitrarily large regenerated burst'
        )
        regeneration.append(
            dict(target=target, core=u, start=v, next_length=valuation(4 * u - 1, 3))
        )
    return dict(power_core_rows=rows, arbitrary_core_regeneration=regeneration)


def kernel_witnesses():
    """Positive ordinary lifts of the expanding word 110 at residue -5.

    The endpoints have equal residue modulo Q and valuation zero at n+1.
    Endpoints are chosen as powers of two, so the paths are known to terminate.
    """
    rows = []
    for d in range(1, 6):
        Q = 3**d
        modulus = 9 * Q
        exponent = next(
            e
            for e in range(3, 2 * 3 ** (d + 1) + 3)
            if pow(2, e, modulus) == modulus - 5
        )
        v = 1 << exponent
        z, rem = divmod(v + 5, modulus)
        require(rem == 0 and z > 0, 'power-of-two endpoint exists')
        n = 8 * Q * z - 5
        path = [n]
        for _ in range(3):
            path.append(step(path[-1]))
        require(
            path == [8 * Q * z - 5, 12 * Q * z - 7, 18 * Q * z - 10, 9 * Q * z - 5],
            'word 110 is realized by actual positive integers',
        )
        require(path[-1] == v and 0 < n < v, 'strict forward increase')
        require(
            n % Q == v % Q and valuation(n + 1, 3) == valuation(v + 1, 3) == 0,
            'equal full finite residue and burst valuation',
        )
        rows.append(
            dict(
                d=d,
                Q=Q,
                exponent=exponent,
                n=n,
                v=v,
                path=path,
                residue=v % Q,
                valuation=0,
            )
        )
    return rows


def tagged_packet(k=15):
    """Deterministic *integer* identity assignment: smallest source ids first.

    There is no invariant identity assignment once an aggregate packet is split.
    This chooses one explicitly, retaining all three actual original integers.
    """
    R, H, B = 1 << k, 1 << (3 * k), 1 << (k // 4)
    graph = Reach(H, 3, 1)
    groups = {n: [n] for n in range(1, R)}
    tagged = set()
    selected_cells = []
    events = []
    snapshot = None
    killed = escaped = stage = 0
    while groups:
        mass = Counter({v: len(ids) for v, ids in groups.items()})
        cells, residual = greedy_partition(mass, H, B) if stage else ([], mass.copy())
        offset = Counter()
        new = defaultdict(list)
        for a, M, b, weight in cells:
            for v in (a + M * j for j in range(1 << b)):
                ids = groups[v][offset[v] : offset[v] + weight]
                offset[v] += weight
                x, _, _, _, kind = graph.block(v, b)
                require(kind != 'exit', 'cell cannot exit')
                if kind == 'cycle':
                    killed += weight
                    end = 0
                else:
                    new[x].extend(ids)
                    end = x
                if stage == 2 and v == 334:
                    selected_cells.append(
                        dict(
                            a=a,
                            M=M,
                            b=b,
                            weight=weight,
                            tagged=sorted(tagged.intersection(ids)),
                        )
                    )
                for n in tagged.intersection(ids):
                    events.append(
                        dict(
                            stage=stage + 1,
                            source=n,
                            v=v,
                            end=end,
                            block=b,
                            component='cell',
                            kind=kind,
                            delta=root_floor(end, 4) - root_floor(v, 4),
                        )
                    )
        for v, weight in residual.items():
            ids = groups[v][offset[v] :]
            require(len(ids) == weight, 'integer identity partition')
            if stage == 1 and v == 175:
                require(weight == 3, 'retained packet has mass three')
                tagged = set(ids)
            length = k if stage == 0 else max(1, v.bit_length() - 1)
            x, _, _, _, kind = graph.block(v, length)
            if kind == 'cycle':
                killed += weight
                end = 0
            elif kind == 'exit':
                escaped += weight
                end = H
            else:
                new[x].extend(ids)
                end = x
            if stage == 2 and v == 334:
                snapshot = dict(
                    mass=mass[v],
                    residual=weight,
                    end=end,
                    block=length,
                    tagged=sorted(tagged.intersection(ids)),
                    cells=selected_cells,
                    residual_delta=weight * (root_floor(end, 4) - root_floor(v, 4)),
                )
            for n in tagged.intersection(ids):
                events.append(
                    dict(
                        stage=stage + 1,
                        source=n,
                        v=v,
                        end=end,
                        block=length,
                        component='residual',
                        kind=kind,
                        delta=root_floor(end, 4) - root_floor(v, 4),
                    )
                )
        groups = {v: sorted(ids) for v, ids in new.items()}
        require(
            sum(map(len, groups.values())) + killed + escaped == R - 1,
            'all original identities conserved',
        )
        stage += 1
        require(stage <= H, 'complete stopping')
    for n in tagged:
        path = [e for e in events if e['source'] == n]
        require(
            path and path[0]['v'] == 175 and path[-1]['end'] == 0,
            'tagged complete path',
        )
        require(
            all(a['end'] == b['v'] for a, b in zip(path, path[1:])),
            'tagged stages follow one original orbit',
        )
        require(
            sum(e['delta'] for e in path) == -root_floor(175, 4),
            'complete tagged telescoping',
        )
    return dict(
        k=k,
        original_sources=sorted(tagged),
        snapshot_334=snapshot,
        stages=stage,
        killed=killed,
        exits=escaped,
        events=events,
        scale=SCALE,
    )

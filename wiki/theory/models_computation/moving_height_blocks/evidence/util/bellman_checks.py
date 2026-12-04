"""Finite native tests for minimum-source dominance and insertion-family cutoffs."""
from dataclasses import asdict
from .blocks import B, block, require, inserted_source, prefix_data

def endpoint_cap(U, J, d=3):
    for _ in range(J):
        U = d ** U.bit_length() - 2
    return U

def family_cutoff(z, i, U, J, d=3, c=1):
    w = block(z, d, c)
    _, C = prefix_data(w.vals, i, d, c)
    D, q = (d ** i, (d - 1) * d ** (i - 1))
    P = endpoint_cap(U, J, d)
    a, b = (D * P + C, D * z + C)
    require(a > 0 and b > 0, 'Failed: a > 0 and b > 0')
    M = ((a // b).bit_length() - 1) // q if a >= b else -1
    return (M, P, C, q)

def forward_minima(U, J, d, c):
    labels = {x: x for x in range(3, U + 1, 2)}
    rows = [labels]
    for _ in range(J):
        after = {}
        for y, original in labels.items():
            z = B(y, d, c)
            if z >= original:
                after[z] = min(after.get(z, original), original)
        labels = after
        rows.append(labels)
    return rows

def direct_minima(U, J, d, c):
    rows = [{} for _ in range(J + 1)]
    for x in range(3, U + 1, 2):
        n = x
        rows[0][x] = x
        for j in range(1, J + 1):
            n = B(n, d, c)
            if n < x:
                break
            rows[j][n] = min(rows[j].get(n, x), x)
    return rows

def controls_and_profiles():
    rows = []
    U, J = (1023, 16)
    for d, c, controls in ((3, 1, ()), (3, -1, (5, 17)), (5, 1, (13, 17, 27))):
        grouped = forward_minima(U, J, d, c)
        direct = direct_minima(U, J, d, c)
        require(grouped == direct, 'Failed: grouped == direct')
        control_rows = []
        for x in controls:
            n, labels = (x, [])
            for j in range(1, J + 1):
                n = B(n, d, c)
                require(n >= x and grouped[j][n] <= x, 'Failed: n >= x and grouped[j][n] <= x')
                labels.append(grouped[j][n])
            control_rows.append(dict(x=x, last=n, min_source_labels=labels))
        rows.append(dict(d=d, c=c, U=U, J=J, active_endpoints=[len(r) for r in grouped], max_endpoint_bits=[max((y.bit_length() for y in r), default=0) for r in grouped], controls=control_rows))
    return rows

def test_family_cutoffs():
    checked, maps = (0, [])
    for d, c in ((3, 1), (3, -1), (5, 1)):
        count = 0
        for z in range(3, 128, 2):
            w = block(z, d, c)
            for i in range(1, w.t + 1):
                for U, J in ((17, 1), (127, 2), (1023, 3)):
                    M, P, C, q = family_cutoff(z, i, U, J, d, c)
                    if M >= 0:
                        v = z if M == 0 else inserted_source(z, i, M, d, c)[0]
                        require(v <= P and B(v, d, c) == w.end, 'Failed: v <= P and B(v, d, c) == w.end')
                    first = max(0, M + 1)
                    v = z if first == 0 else inserted_source(z, i, first, d, c)[0]
                    require(v > P and B(v, d, c) == w.end, 'Failed: v > P and B(v, d, c) == w.end')
                    count += 1
        checked += count
        maps.append(dict(d=d, c=c, cases=count))
    return dict(cases=checked, maps=maps)

def unpaid_fibre(z, U, J, d=3, c=1):
    out = []
    for x in range(3, min(z, U) + 1, 2):
        n = x
        for _ in range(J):
            n = B(n, d, c)
            if n < x:
                break
        else:
            if n == z:
                out.append(x)
    return out

def certify_counterexamples():
    rows = []
    for z, J, x in ((1435, 1, 447), (3049, 2, 1055), (20221, 3, 10919)):
        lift = 4 * z + 1
        f0 = unpaid_fibre(z, z, J)
        f1 = unpaid_fibre(lift, z, J)
        require(not f0 and x in f1, 'Failed: not f0 and x in f1')
        require(B(z) == B(lift) and B(z) >= x, 'Failed: B(z) == B(lift) and B(z) >= x')
        n = x
        prefix = []
        for _ in range(J):
            w = block(n)
            require(w.end >= x, 'Failed: w.end >= x')
            prefix.append(asdict(w))
            n = w.end
        require(n == lift, 'Failed: n == lift')
        rows.append(dict(z=z, lift=lift, J=J, U=z, x=x, base_fibre=f0, lift_fibre=f1, base_block=asdict(block(z)), lifted_block=asdict(block(lift)), prefix=prefix))
    return rows

def retained_originals():
    base_sources = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, 2 ** 3000 - 1, 4934522710657, 493122600554790303, 739683900832185455, 986245201109580607, 1479367801664370911, 1972490402219161213]
    specifications = [(3, 1, x) for x in base_sources]
    specifications += [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]
    rows = []
    for d, c, x in specifications:
        common = []
        n, T, A, C = (x, 0, 0, 0)
        for _ in range(16):
            w = block(n, d, c)
            C = d ** w.t * C + (1 << A) * w.C
            T += w.t
            A += w.A
            n = w.end
            require(n << A == d ** T * x + C, 'Failed: n << A == d ** T * x + C')
            common.append((n, T, A, C))
        descents = []
        for m in (0, 1, 2):
            q = (d - 1) * m
            s = 1 << q
            lift = s * x + c * (s - 1) // d
            n, T, A, C = (lift, 0, 0, 0)
            first = None
            for j, (z, t, a, f) in enumerate(common, 1):
                w = block(n, d, c)
                C = d ** w.t * C + (1 << A) * w.C
                T += w.t
                A += w.A
                n = w.end
                require(n == z and T == t and (A == a + q), 'Failed: n == z and T == t and (A == a + q)')
                require(C == s * f - c * (s - 1) * d ** (T - 1), 'Failed: C == s * f - c * (s - 1) * d ** (T - 1)')
                require(n << A == d ** T * lift + C, 'Failed: n << A == d ** T * lift + C')
                if n < lift and first is None:
                    first = j
            descents.append(first)
        if descents[0] is not None:
            require(all((j is not None and j <= descents[0] for j in descents)), 'Failed: all((j is not None and j <= descents[0] for j in descents))')
        rows.append(dict(d=d, c=c, x=str(x) if x.bit_length() < 200 else '2^3000-1', first_descents_m012=descents))
    return rows

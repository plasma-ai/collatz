"""Exact second annular induction, retaining cuts and every native guard."""

from __future__ import annotations

from util.native import require


def b(d):
    return (4 * d + 1) // 3


def h(d):
    return None if d % 4 == 2 else (3 * d + (0, 1, 0, -1)[d % 4]) // 4


def j(q, m):
    ell = b(m)
    z = h(3 * q)
    if z is None:
        return None
    if z >= ell:
        z = h(z)
    return None if z is None or z % 2 else z // 2


def cut(m):
    return (9 * m + 13) // 16


def einv(z):
    v = b(2 * z)
    return None if v % 3 else v // 3


def cinv(z):
    v = b(b(2 * z))
    return None if v % 3 else v // 3


def second(z, m):
    t = cut(m)
    require(m // 2 <= z < t, 'm // 2 <= z < t')
    q = cinv(z)
    length = 1
    if q is None:
        return (None, length)
    while q >= t:
        q = einv(q)
        length += 1
        if q is None:
            return (None, length)
        require(length <= 4, 'length <= 4')
    return (q, length)


def cycles(graph):
    done = set()
    out = []
    for start in graph:
        if start in done:
            continue
        trace = []
        at = {}
        q = start
        while q is not None and q not in done and (q not in at):
            at[q] = len(trace)
            trace.append(q)
            q = graph.get(q)
        if q in at:
            row = trace[at[q] :]
            k = row.index(min(row))
            out.append(row[k:] + row[:k])
        done.update(trace)
    return out


def run():
    mask_e = []
    mask_c = []
    for z in range(27):
        e = einv(z)
        c = cinv(z)
        if z < 9 and e is not None:
            mask_e.append([z, 9 * e - 8 * z])
        if c is not None:
            mask_c.append([z, 27 * c - 32 * z])
    single = []
    double = []
    for z in range(2187):
        c = cinv(z)
        e = None if c is None else einv(c)
        if e is not None:
            if z < 243:
                single.append([z, 243 * e - 256 * z])
            ee = einv(e)
            if ee is not None:
                double.append([z, 2187 * ee - 2048 * z])
    checked = defined = 0
    inverse_checked = 0
    lengths = {}
    exceptions = []
    samples = []
    for m in range(4, 1025, 2):
        ell = b(m)
        t = cut(m)
        graph = {q: j(q, m) for q in range(m // 2, (ell + 1) // 2)}
        inv = {v: q for q, v in graph.items() if v is not None}
        require(
            len(inv) == sum(v is not None for v in graph.values()),
            'len(inv) == sum((v is not None for v in graph.values()))',
        )
        for z in graph:
            formula = cinv(z) if z < t else einv(z)
            require(
                formula == inv.get(z),
                'formula == inv.get(z)',
                (m, z, formula, inv.get(z)),
            )
            inverse_checked += 1
        induced = {}
        for z in range(m // 2, t):
            q, length = second(z, m)
            direct = inv.get(z)
            direct_length = 1
            while direct is not None and direct >= t:
                direct = inv.get(direct)
                direct_length += 1
                require(direct_length <= 4, 'direct_length <= 4')
            require(direct == q, 'direct == q', (m, z, direct, q))
            if q is not None:
                require(length == direct_length, 'length == direct_length')
                require(m // 2 <= q < t, 'm // 2 <= q < t')
                lengths[length] = lengths.get(length, 0) + 1
                defined += 1
                if length not in (2, 3):
                    exceptions.append([m, z, q, length])
                if length == 2:
                    require(
                        [z % 243, 243 * q - 256 * z] in single,
                        '[z % 243, 243 * q - 256 * z] in single',
                    )
                if length == 3:
                    require(
                        [z % 2187, 2187 * q - 2048 * z] in double,
                        '[z % 2187, 2187 * q - 2048 * z] in double',
                    )
                if m < 300:
                    samples.append([m, z, q, length])
            induced[z] = q
            checked += 1
        require(not cycles(graph), 'not cycles(graph)')
        require(not cycles(induced), 'not cycles(induced)')
    require(cut(30) == 17 and cinv(15) is None, 'cut(30) == 17 and cinv(15) is None')
    require(
        27 * 18 - 32 * 15 == 6 and einv(18) == 16,
        '27 * 18 - 32 * 15 == 6 and einv(18) == 16',
    )
    require(second(16, 30) == (15, 3), 'second(16, 30) == (15, 3)')
    require(243 * 16 - 256 * 15 == 48, '243 * 16 - 256 * 15 == 48')
    require(2187 * 15 - 2048 * 16 == 37, '2187 * 15 - 2048 * 16 == 37')
    require(second(16, 32) == (17, 2), 'second(16, 32) == (17, 2)')
    anchored = 0
    anchored_residues = {r for r, _ in single}
    for m in range(4, 1025, 2):
        z = m // 2
        q, length = second(z, m)
        require(
            (q is not None) == (z % 243 in anchored_residues),
            '(q is not None) == (z % 243 in anchored_residues)',
        )
        if q is not None:
            require(length == 2 and q > z, 'length == 2 and q > z')
            anchored += 1
    small_length_cases = 0
    for m in range(4, 36, 2):
        for z in range(m // 2, cut(m)):
            q = cinv(z)
            if q is not None:
                require(q >= cut(m), 'q >= cut(m)')
            small_length_cases += 1
    for z in range(2, 7):
        c = cinv(z)
        e = None if c is None else einv(c)
        ee = None if e is None else einv(e)
        require(e is None and ee is None, 'e is None and ee is None')
    require(
        all((13 * z + c > 0 for z, c in single if z >= 2)),
        'all((13 * z + c > 0 for z, c in single if z >= 2))',
    )
    require(13 * 243 > 83 and 139 * 2187 > 907, '13 * 243 > 83 and 139 * 2187 > 907')
    report = dict(
        maximum_m=1024,
        inverse_inputs=inverse_checked,
        second_inputs=checked,
        defined=defined,
        return_lengths=lengths,
        exceptional_lengths=exceptions,
        inverse_single_mask=mask_e,
        inverse_double_mask=mask_c,
        one_e_mask=single,
        two_e_mask=double,
        correction_ranges=[
            [min((c for _, c in mask)), max((c for _, c in mask))]
            for mask in (single, double)
        ],
        small_length_cases=small_length_cases,
        anchored_first_returns=anchored,
        moving_cut_witness=[[30, 16, 15, 3], [32, 16, 17, 2]],
        relaxed_cycle=dict(
            m=30,
            cut=17,
            cycle=[15, 16],
            false_C_inverse=[15, 18, 6],
            exact_reverse_edge=[16, 15, 3],
        ),
        samples=samples[:30],
        scope='exact second first returns; finite agreement does not exclude all cycles',
    )
    summary = {
        k: v
        for k, v in report.items()
        if k not in ('one_e_mask', 'two_e_mask', 'samples')
    }
    summary['one_e_residues'] = len(single)
    summary['two_e_residues'] = len(double)
    return report

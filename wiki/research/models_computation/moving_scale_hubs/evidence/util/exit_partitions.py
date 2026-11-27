"""Exact bounded first-exit tests and whole-source scale transport.

Cycle detection or exit resolves every n<A. No assertion about a quinary
trajectory after its first exit is used. All arithmetic is integral.
"""

from __future__ import annotations

from collections import Counter, defaultdict


def require(ok, why):
    if not ok:
        raise ValueError(why)


def step(x, q, c):
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


def exits(q, c, A):
    ex = [None] * A
    for n in range(1, A):
        if ex[n] is not None:
            continue
        trail = []
        seen = set()
        x = n
        while x < A and ex[x] is None and x not in seen:
            trail.append(x)
            seen.add(x)
            x = step(x, q, c)
        value = x if x >= A else (0 if x in seen else ex[x])
        for y in trail:
            ex[y] = value
    require(all(x is not None for x in ex[1:]), 'complete exit partition')
    atoms = defaultdict(list)
    for n in range(1, A):
        if ex[n]:
            atoms[ex[n]].append(n)
    largest = max(atoms, key=lambda e: len(atoms[e]))
    ratio = max(atoms, key=lambda e: len(atoms[e]) * min(atoms[e]))
    return (
        ex,
        atoms,
        dict(
            q=q,
            c=c,
            A=A,
            trapped=sum(x == 0 for x in ex[1:]),
            Phi=len(atoms[largest]),
            Phi_min=min(atoms[largest]),
            m=min(min(v) for v in atoms.values()),
            upper_law_test=dict(
                exit=ratio,
                size=len(atoms[ratio]),
                minimum=min(atoms[ratio]),
                ratio_numerator=len(atoms[ratio]) * min(atoms[ratio]),
                ratio_denominator=A,
            ),
        ),
    )


def transport(q, c, A, base, large):
    ex, atoms, _ = base
    nx, natoms, _ = large
    B = 2 * A
    push = Counter()
    newborn = Counter(nx[n] for n in range(A, B) if nx[n])
    rows = defaultdict(list)
    absorbed = 0
    for e, src in atoms.items():
        # If a quinary first exit already overshoots B, it IS the B exit.
        target = e if e >= B else nx[e]
        require(all(nx[n] == target for n in src), 'complete transfer identity')
        if target:
            push[target] += len(src)
            rows[target].append(e)
        else:
            absorbed += len(src)
    require(
        push + newborn == Counter({e: len(v) for e, v in natoms.items()}),
        'old plus new atoms',
    )
    require(
        sum(push.values()) + absorbed == sum(map(len, atoms.values())),
        'old source conservation',
    )
    target = max(rows, key=lambda e: len(rows[e]), default=0)
    return dict(
        q=q,
        c=c,
        A=A,
        B=B,
        old_surviving=sum(push.values()),
        old_absorbed=absorbed,
        newborn=sum(newborn.values()),
        max_old_atom_mergers=len(rows[target]) if target else 0,
        merger_target=target,
        merger_atoms=[
            dict(exit=e, mass=len(atoms[e]), minimum=min(atoms[e]))
            for e in rows[target]
        ],
        largest_old_mass=max(push.values(), default=0),
        largest_new_mass=max(newborn.values(), default=0),
    )


def trace(n, q, c, limit=400):
    seen = set()
    values = []
    x = n
    while x not in seen and len(values) < limit:
        seen.add(x)
        values.append(x)
        x = step(x, q, c)
    return dict(
        start=n,
        q=q,
        c=c,
        steps=len(values),
        repeated=x if x in seen else None,
        maximum=max(values),
        values=values,
    )


def check(checker):
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        old = None
        for A in [256, 512, 1024, 2048, 4096]:
            current = exits(q, c, A)
            labels, atoms, summary = current
            for n in range(1, A):
                z = n
                seen = set()
                while z < A and z not in seen:
                    seen.add(z)
                    z = step(z, q, c)
                require(
                    labels[n] == (z if z >= A else 0),
                    'independent complete first-exit walk',
                )
            if old is not None:
                row = transport(q, c, A // 2, old, current)
                if (q, c, A) == (3, 1, 1024):
                    require(row['largest_old_mass'] == 141, 'named old mass')
                    require(
                        old[2]['Phi'] == 86 and 141**32 > 2**21 * 86**32,
                        'false subfloor one-step old-mass contraction',
                    )
            if (q, c) == (3, 1):
                expected = {256: 44, 512: 86, 1024: 226, 2048: 484, 4096: 1041}
                require(
                    summary['Phi'] == expected[A] and summary['m'] == 27,
                    'named persistent bounded basin',
                )
            old = current
            checker.check(f'complete first-exit partition {q}x{c:+} A={A}', True)
    bounded = trace(27, 3, 1)
    require(
        bounded['maximum'] == 4616 and bounded['repeated'] == 2,
        'bounded persistence witness',
    )
    checker.check('persistent small-scale source has a completed bounded orbit', True)

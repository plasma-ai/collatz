"""All-height order test on every finite fragment of the paired grammar.

This includes arbitrary internal cuts and is stronger than the cyclic
paired-source condition. Each complete finite word is tested once.
"""

from .order_grammar import GO

G = {}
for mask in range(1, 16):
    for e in (1, 2):
        new = 0
        for p in range(4):
            if mask >> p & 1 and (p, e) in GO:
                new |= 1 << GO[(p, e)]
        G[mask, e] = new


def level(k, contracting_only=True):
    v = 3**k
    cells = {}
    invs = {}

    def visit(t, mask, a, rho, word):
        if t == k:
            u = 2**a
            if not k < a < 2 * k or (contracting_only and u <= v):
                return
            mod = 2 * u
            inv = invs.get(a)
            if inv is None:
                inv = pow(v, -1, mod)
                invs[a] = inv
            x = ((u - rho) * inv) % mod
            z = (v * x + rho) // u
            cells.setdefault(a, []).append((x, z, word))
            return
        for e in (1, 2):
            new = G[mask, e]
            if new:
                visit(t + 1, new, a + e, 3 * rho + 2**a, word | ((e - 1) << t))

    visit(0, 15, 0, 0, 0)
    results = []
    failures = []
    for a, rows in sorted(cells.items()):
        rows.sort()
        min_gap = None
        for left, right in zip(rows, rows[1:]):
            gap = right[1] - left[1]
            min_gap = gap if min_gap is None else min(min_gap, gap)
            if gap <= 0:
                failures.append(dict(k=k, a=a, left=left, right=right, wrap=False))
        gap = rows[0][1] + 2 * v - rows[-1][1]
        min_gap = gap if min_gap is None else min(min_gap, gap)
        if gap <= 0:
            failures.append(dict(k=k, a=a, left=rows[-1], right=rows[0], wrap=True))
        input_gaps = [right[0] - left[0] for left, right in zip(rows, rows[1:])]
        input_gaps.append(rows[0][0] + 2 ** (a + 1) - rows[-1][0])
        rhos = [2**a * z - v * x for x, z, _ in rows]
        rho_range = max(rhos) - min(rhos)
        results.append(
            dict(
                k=k,
                a=a,
                words=len(rows),
                minimum_output_gap=min_gap,
                minimum_input_gap=min(input_gaps),
                rho_range=rho_range,
                crude_separation=(min(input_gaps) * v > rho_range),
            )
        )
    return dict(
        k=k, cells=results, failures=failures, words=sum(len(z) for z in cells.values())
    )

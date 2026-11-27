"""Exact small-lift counts at block masses twelve through forty-six."""

BLOCKS = ((4, 9, 0, 0), (5, 27, 1, 13), (6, 81, 5, 11))


def check_small_inputs():
    counts, minima, small = {}, {}, {}

    def visit(a, q, tau, residue):
        if a >= 12:
            counts[a] = counts.get(a, 0) + 1
            z = residue if residue else 1 << a
            minima[a] = min(minima.get(a, 1 << 100), z)
            for j, (num, den) in enumerate(((1, 2), (2, 3), (3, 4))):
                if z**den <= 1 << (num*a):
                    small[a, j] = small.get((a, j), 0) + 1
        for mass, multiplier, forcing, domain in BLOCKS:
            if a+mass > 46:
                continue
            image = (q*residue+tau) >> a
            lift = ((domain-image)*pow(q, -1, 1 << mass)) % (1 << mass)
            following = residue+(lift << a)
            visit(a+mass, q*multiplier, multiplier*tau+(forcing << a), following)

    visit(0, 1, 0, 0)
    rows = [{'mass': a, 'words': counts[a], 'minimum': minima[a],
             'small_counts': [small.get((a, j), 0) for j in range(3)]}
            for a in sorted(counts)]
    return {'rows': rows,
            'totals': [sum(row['small_counts'][j] for row in rows) for j in range(3)]}

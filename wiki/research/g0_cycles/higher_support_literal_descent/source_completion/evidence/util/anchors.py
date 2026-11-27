"""Compute and verify actual integer paths for a finite anchor premise."""


def prove_anchors(cap, m, b, stop_values):
    done = set(stop_values)
    next_rows = {}
    paths = 0
    longest = 0
    for n in range(1, cap + 1, 2):
        x = n
        path = []
        seen = set()
        while x not in done:
            if x in seen:
                return dict(complete=False, new_cycle=x, start=n)
            seen.add(x)
            path.append(x)
            z = m * x + b
            if z <= 0:
                raise ArithmeticError("positive anchor orbit")
            e = (z & -z).bit_length() - 1
            y = z >> e
            next_rows[x] = (y, e)
            x = y
        for y in reversed(path):
            done.add(y)
        longest = max(longest, len(path))
        paths += 1
    for x, (y, e) in next_rows.items():
        if m * x + b != 2**e * y or y % 2 != 1:
            raise ArithmeticError("anchor literal row")
    return dict(
        complete=True,
        tested_anchors=paths,
        extra_values=len(done),
        maximum=max(done),
        longest_new_path=longest,
        next_rows={str(x): v for x, v in sorted(next_rows.items())},
    )

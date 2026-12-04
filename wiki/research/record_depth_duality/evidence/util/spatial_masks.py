"""Complete prefix masks and their smallest cyclic input clusters."""

from __future__ import annotations

from .anchored_cuts import step, word


def run(length=17):
    rows, mod, power = ([(0, 0)], 1, 1)
    result = []
    for j, e in enumerate(word(length), 1):
        new = []
        for r, v in rows:
            ts = range(3) if e == 2 else (-v * pow(power, -1, 3) % 3,)
            for t in ts:
                new.append((r + mod * t, step(v + power * t, e)))
        rows, mod, power = (new, 3 * mod, power << e)
        rs = sorted((r for r, v in rows))
        doubled = rs + [r + mod for r in rs]
        small = {}
        for count in (2, 3, 4):
            if count > len(rs):
                continue
            span, i = min(
                (doubled[i + count - 1] - doubled[i], i) for i in range(len(rs))
            )
            small[count] = {
                'span': span,
                'offsets': [doubled[i + t] - doubled[i] for t in range(count)],
                'base': doubled[i],
            }
        result.append(
            {
                'j': j,
                'letter': 'AB'[e - 1],
                'classes': len(rows),
                'small_clusters': small,
            }
        )
    return result

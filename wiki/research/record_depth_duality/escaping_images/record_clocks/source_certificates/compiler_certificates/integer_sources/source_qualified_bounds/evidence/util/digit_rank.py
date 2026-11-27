"""Verify the native additive-rank obstruction using integers only.

The input is an exact mathematical witness, not a stored solver verdict.
This does not rerun or trust the exploratory LP.
"""

from pathlib import Path
import json


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def counts(n, base):
    row = [0] * base
    while n:
        n, digit = divmod(n, base)
        row[digit] += 1
    return row


def main():
    data = json.loads((Path(__file__).resolve().parents[1]/'assets'/'digit_rank_certificate.json').read_text())
    base, total = data['base'], data['coordinate_total']
    need(base == 72 and type(total) is int and total == 2005, 'base and exact positive coordinate total')
    need(len(data['sources_and_multiplicities']) == 65, 'declared certificate size')
    combined = [0] * base
    for source, multiplicity in data['sources_and_multiplicities']:
        need(type(source) is int and type(multiplicity) is int
             and source > 0 and multiplicity > 0 and source % 8 in (0, 7),
             'positive native witness')
        e = (-source) % 8
        target = (9*source + e) // 8
        need(8*target == 9*source + e, 'exact native edge')
        delta = [b-a for a, b in zip(counts(source, base), counts(target, base))]
        for j, value in enumerate(delta):
            combined[j] += multiplicity * value
        for length in (1, 2, 4, 8):
            scale = base**length
            # Append zeros in branch 0, maximal digits in branch 1.
            big_source = scale*(source + e) - e
            big_target = scale*(target + e) - e
            need(big_source > source, 'increasing source lift')
            need(8*big_target == 9*big_source + e, 'lifted edge')
            lifted_delta = [b-a for a, b in
                            zip(counts(big_source, base), counts(big_target, base))]
            need(lifted_delta == delta, 'unchanged digit-count difference')
            future = big_source
            for _ in range(length + 1):
                need((-future) % 8 == e, 'arbitrary fixed future padding')
                future = (9*future + e)//8
            past = big_source
            for _ in range(length):
                need((8*past-e) % 9 == 0, 'arbitrary fixed past padding')
                past = (8*past-e)//9
                need(past > 0 and (-past) % 8 == e, 'positive padded predecessor')
    need(combined == [total]*base, 'positive combination in every digit coordinate')
    print(f'Exact certificate passed: {len(data["sources_and_multiplicities"])} native edges; '
          f'sum = {total} in all {base} digit coordinates; all tested lifts preserve it.')


if __name__ == '__main__':
    main()

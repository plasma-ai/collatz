"""Reconstruct six specified floor returns; no exhaustive-search claim."""
from pathlib import Path
import json

from bit_transport import cap, rational_cycle, trajectory


def main():
    rows = []
    for seed, last, closing_e, remainder in [
        (31, 167, 4, 6), (41, 445, 5, 24), (47, 251, 4, 2),
        (55, 593, 5, 20), (83, 445, 4, 8), (125, 167, 2, 2),
    ]:
        word, values, endpoint = trajectory(3, 1, seed, 16)
        word.append(closing_e)
        values.append(endpoint)
        if not (endpoint == last and len(word) == 17 and sum(word) == 27):
            raise AssertionError('Literal prefix or exponent total differs')
        if not (3 * last + 1 == (seed << closing_e) + remainder
                and 0 < remainder < (1 << closing_e) and remainder % 9):
            raise AssertionError('Closing remainder differs or passes mod nine')
        if not all(n >= 5 and n % 2 and n % 3 for n in values):
            raise AssertionError('Integer domain lost')
        if not all(q > n for q, n in zip(rational_cycle(word), values)):
            raise AssertionError('Unit rational comparison failed')
        shift = next(i for i in range(17) if cap(word[i:] + word[:i]))
        rows.append(dict(seed=seed, last=last, e=closing_e, R=remainder,
                         cap_rotation=shift, word=word, values=values))
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('Six exact floor returns, all rejected by the mod-nine condition.')


if __name__ == '__main__':
    main()

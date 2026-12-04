"""Exact bounded first test of the proposed completion window; no asymptotic inference."""
import argparse
import json
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def census(limit: int, horizon: int, sign: int) -> dict:
    powers = [3**n for n in range(horizon + 1)]
    rows = [dict(n=n, retained=0, exhausted=0, folded=0, double=0,
                 singletons=0, max_occupancy=0, max_occupancy_source=None,
                 cap_counts=[0] * (limit.bit_length()))
            for n in range(horizon + 1)]
    samples = {}
    for y in range(1, limit + 1, 2):
        x, A = y, 0
        for n in range(horizon + 1):
            q = powers[n]
            numerator = x << A
            if sign == 1 and numerator > limit * q:
                break
            row = rows[n]
            row['retained'] += 1
            exhausted = y < (1 << (A + 1))
            folded = x < 2 * q
            row['exhausted'] += exhausted
            row['folded'] += folded
            row['double'] += exhausted and folded
            min_cap = max(y, (numerator + q - 1) // q)
            cap_exponent = (min_cap - 1).bit_length()
            row['cap_counts'][cap_exponent] += 1
            if exhausted and folded and sign == 1:
                modulus = 1 << (A + 1)
                residue = ((1 << A) - q * limit) % modulus
                lower = q * (y - limit)
                occupancy = (-residue) // modulus - (lower - 1 - residue) // modulus
                actual = numerator - q * limit
                require(lower <= actual <= 0, 'lower <= actual <= 0')
                require((actual - residue) % modulus == 0, '(actual - residue) % modulus == 0')
                require(occupancy >= 1, 'occupancy >= 1')
                row['singletons'] += occupancy == 1
                if occupancy > row['max_occupancy']:
                    row['max_occupancy'] = occupancy
                    row['max_occupancy_source'] = y
            if y in (1, 3, 5, 7, 17, 27, 703, 837799) and n in (0, 1, 2, 5, 10, 20, 40, 60):
                samples[f'{y}:{n}'] = dict(x=x, A=A, numerator=numerator,
                                           denominator=q, exhausted=exhausted, folded=folded)
            if n != horizon:
                t = 3 * x + sign
                a = (t & -t).bit_length() - 1
                x = t >> a
                A += a
    for row in rows:
        running = 0
        counts = {}
        for e, count in enumerate(row.pop('cap_counts')):
            running += count
            if e in (5, 8, 10, 12, 16, 20):
                counts[str(1 << e)] = running
        row['cap_counts'] = counts
    return dict(limit=limit, horizon=horizon, sign=sign, exact=True,
                source_count=(limit + 1) // 2, rows=rows, samples=samples)


def focused() -> dict:
    result = {}
    for sign, y, cap in ((1, 3, 4), (1, 27, 32), (-1, 5, 8), (-1, 17, 32)):
        x, A, B = y, 0, 0
        rows = []
        for n in range(10):
            q = 3**n
            require((x << A) == q * y + sign * B, '(x << A) == q * y + sign * B')
            D = q * cap - (x << A)
            rows.append(dict(n=n, x=x, A=A, B=B, D=D,
                             normalized_numerator=x << A, normalized_denominator=q))
            t = 3 * x + sign
            a = (t & -t).bit_length() - 1
            B = 3 * B + (1 << A)
            A += a
            x = t >> a
        result[f'{sign}:{y}:{cap}'] = rows
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=2**20)
    parser.add_argument('--horizon', type=int, default=60)
    parser.add_argument('--sign', type=int, choices=(-1, 1), required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = census(args.limit, args.horizon, args.sign)
    result['focused'] = focused()
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(sign=args.sign, limit=args.limit, horizon=args.horizon,
                          last=result['rows'][-1], output=str(args.output))))

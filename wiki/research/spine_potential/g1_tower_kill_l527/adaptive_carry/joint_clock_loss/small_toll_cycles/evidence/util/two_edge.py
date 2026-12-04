"""Exhaust all two-edge cycles in a finite D,K,C box, with no bank cap."""

import argparse
import json
import time
from math import gcd
from pathlib import Path
from core import canonical, ceil_log2, check_cycle, compare, from_key, require


def search(q, sign, exponent_cap, toll_cap, modulus=None):
    modulus = modulus or 2 * q
    E, T = exponent_cap, toll_cap
    qs = [q**d for d in range(2 * E + 1)]
    twos = [1 << k for k in range(E + 1)]
    tolls = [c for c in range(1, T + 1) if gcd(c, modulus) == 1]
    counts = dict(
        triples=0,
        exponent_quadruples=0,
        bank_one_excluded=0,
        toll_pairs=0,
        integral_candidates=0,
    )
    keys = set()
    for d0 in range(1, E + 1):
        a = qs[d0]
        for d1 in range(1, E + 1):
            b = qs[d1]
            total = qs[d0 + d1]
            for k0 in range(1, E + 1):
                counts['triples'] += 1
                x = twos[k0]
                Hmax = T * (b + x)
                if sign == 1:
                    ymin = total // x + 1
                    ymax = (total + Hmax) // x
                else:
                    ymin = max(1, (total - Hmax + x - 1) // x)
                    ymax = (total - 1) // x
                if ymax < ymin:
                    continue
                kl = max(1, ceil_log2(ymin))
                ku = min(E, ymax.bit_length() - 1)
                for k1 in range(kl, ku + 1):
                    counts['exponent_quadruples'] += 1
                    y = twos[k1]
                    delta = sign * (x * y - total)
                    require(delta > 0, 'correct determinant sign')
                    if delta > T * (a + y):
                        counts['bank_one_excluded'] += 1
                        continue
                    inverse = pow(x, -1, delta) if delta > 1 else 0
                    residue = (-b * inverse) % delta
                    for c0 in tolls:
                        c1 = (residue * c0) % delta
                        if c1 == 0:
                            c1 = delta
                        for c1 in range(c1, T + 1, delta):
                            if gcd(c1, modulus) != 1:
                                continue
                            counts['toll_pairs'] += 1
                            H0 = b * c0 + x * c1
                            H1 = a * c1 + y * c0
                            require(H0 % delta == 0, 'first numerator division')
                            require(H1 % delta == 0, 'second numerator division')
                            m0, m1 = H0 // delta, H1 // delta
                            counts['integral_candidates'] += 1
                            if gcd(m0, modulus) != 1 or gcd(m1, modulus) != 1:
                                continue
                            edges = [
                                dict(m=m0, n=m1, D=d0, K=k0, C=c0),
                                dict(m=m1, n=m0, D=d1, K=k1, C=c1),
                            ]
                            # Independent recurrence check, not just numerator divisibility.
                            require(
                                (m1 << k0) == a * m0 + sign * c0, 'first recurrence'
                            )
                            require(
                                (m0 << k1) == b * m1 + sign * c1, 'second recurrence'
                            )
                            keys.add(canonical(edges))
    return counts, sorted(keys)


def summarize(keys, q, sign, modulus, caps, toll_cap):
    rows = []
    for E in caps:
        for h in range(1, 5):
            best = None
            count = 0
            for key in keys:
                if (
                    min(min(v[2:4]) for v in key) < h
                    or max(max(v[2:4]) for v in key) > E
                ):
                    continue
                count += 1
                k = sum(v[3] for v in key)
                p = key[0][4] * key[1][4]
                if best is None or compare(k, p, best[0], best[1]) > 0:
                    best = (k, p, key)
            row = dict(E=E, h=h, t=2, toll_cap=toll_cap, rotation_classes=count)
            if best:
                edges = from_key(best[2])
                row.update(check_cycle(edges, q, sign, modulus, h))
                row['edges'] = edges
            rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cap', type=int, default=64)
    ap.add_argument('--toll', type=int, default=31)
    ap.add_argument('--q', type=int, default=3)
    ap.add_argument('--sign', type=int, default=1)
    ap.add_argument('--modulus', type=int)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    started = time.monotonic()
    counts, keys = search(args.q, args.sign, args.cap, args.toll, args.modulus)
    caps = sorted(
        set(
            [e for e in (4, 8, 16, 32, 64, 128, 256, 512, 1024) if e <= args.cap]
            + [args.cap]
        )
    )
    modulus = args.modulus or 2 * args.q
    data = dict(
        q=args.q,
        sign=args.sign,
        modulus=modulus,
        E=args.cap,
        C=args.toll,
        counts=counts,
        rotation_classes=len(keys),
        rows=summarize(keys, args.q, args.sign, modulus, caps, args.toll),
        all_cycles=[list(key) for key in keys],
    )
    args.out.write_text(json.dumps(data, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                output=str(args.out),
                seconds=time.monotonic() - started,
                counts=counts,
                rotation_classes=len(keys),
                final_rows=data['rows'][-4:],
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    main()

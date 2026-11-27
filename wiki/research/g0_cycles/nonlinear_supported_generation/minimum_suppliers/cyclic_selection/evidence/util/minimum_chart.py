"""First test of the source-minimum chart (8*x-17)/9 on binary words."""

from itertools import product
from fractions import Fraction as F
from affine_checks import cycle


def follow(y, d, limit=10000):
    seen = {}
    orbit = []
    letters = []
    while y not in seen and len(orbit) < limit and (y.bit_length() < 4096):
        seen[y] = len(orbit)
        orbit.append(y)
        z = 3 * y + d
        a = (z & -z).bit_length() - 1
        if not a >= 1:
            raise RuntimeError("Failed obligation: a >= 1")
        letters.append(a)
        y = z >> a
    if y in seen:
        k = seen[y]
        return (k, tuple(letters[k:]), orbit)
    return None


def main():
    tested = 0
    high_failure = None
    first_failure = None
    for n in range(3, 18):
        for w in product((1, 2), repeat=n):
            if w == (2,) * n or 2 ** sum(w) <= 3**n:
                continue
            if any((w > w[i:] + w[:i] for i in range(1, n))):
                continue
            xs = cycle(w)
            m = min(xs)
            if m <= 3:
                continue
            idx = xs.index(m)
            if not (w[(idx - 1) % n] == 2 and w[(idx - 2) % n] == 2):
                raise RuntimeError(
                    "Failed obligation: w[(idx - 1) % n] == 2 and w[(idx - 2) % n] == 2"
                )
            d = m.denominator
            yn = F(8 * m.numerator - 17 * d, 9)
            if not (yn.denominator == 1 and int(yn) % 2 and (yn > 0)):
                raise RuntimeError(
                    "Failed obligation: yn.denominator == 1 and int(yn) % 2 and (yn > 0)"
                )
            y = int(yn)
            hit = follow(y, d)
            tested += 1
            if hit is None:
                continue
            k, v, orbit = hit
            if k or sum(v) * n != sum(w) * len(v):
                record = dict(
                    source=w,
                    source_min=str(m),
                    source_min_phase=idx,
                    offset=d,
                    target_start=y,
                    preperiod=k,
                    target_cycle=v,
                    target_native_orbit=orbit,
                    tested=tested,
                )
                if first_failure is None:
                    first_failure = record
                    print("first exact failure", record, flush=True)
                if m > 33:
                    high_failure = record
                    print("above-33 exact failure", record, flush=True)
                    return
        print("complete length", n, "tested", tested, flush=True)
    print("no above-33 failure found", high_failure, flush=True)


if __name__ == "__main__":
    main()

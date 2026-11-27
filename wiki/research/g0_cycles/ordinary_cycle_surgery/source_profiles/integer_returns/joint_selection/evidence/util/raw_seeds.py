"""Complete fixed signed-seed failures on three explicit native sources."""

from math import gcd

from .joint_windows import cycle, numerator, require


def exhaust(word, c):
    xs, phases = cycle(word, c)
    separated = False
    for i, x in enumerate(phases):
        for y in phases[i+1:]:
            difference = abs(x-y)
            if difference and difference//(difference & -difference) < c:
                separated = True
                break
        if separated:
            break
    require(separated, "raw-family input already has an old phase separator")
    b = sum(word)-len(word)
    mu = sum(e > 1 for e in word)
    seeds = set()
    for i, x in enumerate(xs):
        for y in xs[i:]:
            candidates = [x+y-c, abs(x-y)+c, 2*x-y, 2*y-x]
            if (x+y) % 4 == 2:
                candidates.append((x+y)//2)
            seeds.update(z for z in candidates if z > c and z % 2)
    # A near return has end < z+2c < 3z and a <= k+b. Thus it needs
    # 3^k*z < 2^(k+b)*(z+2c). Once false, it stays false. This upper
    # bound is false at k=2b+2 for these sources, even with z+2c=3z.
    bound = 2*b+2
    require(3**bound >= 3*2**(bound+b), "complete raw-prefix period bound")
    powers = [3**k for k in range(bound+1)]
    eligible = 0
    best = None
    for z in sorted(seeds):
        cur, a, high = z, 0, 0
        for k in range(1, bound+1):
            if ((z+2*c) << (k+b)) <= powers[k]*z:
                break
            n = 3*cur+c
            e = (n & -n).bit_length()-1
            cur = n >> e
            a += e
            high += e > 1
            if cur <= c or a-k > b:
                break
            if (a-k, high) >= (b, mu) or (1 << a) <= powers[k]:
                continue
            eligible += 1
            error = abs(cur-z)
            best = error if best is None else min(best, error)
            if error < 2*c:
                raise RuntimeError("declared raw signed-seed failure has a qualifying path")
    return len(seeds), eligible, best


def main():
    expected = {3: (187777, 22761012), 4: (187725, 20993618),
                6: (188275, 16180896)}
    for high, counts in expected.items():
        word = [1]*306
        for j in range(high):
            word[(j*306)//high] += 179//high+(j < 179 % high)
        d = 2**485-3**306
        c = d//gcd(d, numerator(word))
        require(c == d, "complete native forcing for generated source")
        seeds, eligible, best = exhaust(word, c)
        require((seeds, eligible) == counts, "complete raw signed-seed domains")
        require(best is not None and best >= 2*c, "no qualifying near return")
        if high == 3:
            require(best > 16*c, "three-high source misses even the wider margin")
        print(f"{high} high letters: {seeds} seeds, {eligible} eligible prefixes, no hit")

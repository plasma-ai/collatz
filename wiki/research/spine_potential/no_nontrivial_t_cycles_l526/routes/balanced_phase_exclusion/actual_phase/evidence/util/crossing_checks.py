"""Exact crossing laws, rotation flux, and retained signed counterexample."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb


def words(length: int, weight: int) -> list[tuple[int, ...]]:
    result = []
    for positions in combinations(range(length), weight):
        row = [0] * length
        for i in positions:
            row[i] = 1
        result.append(tuple(row))
    return result


def carry(word: tuple[int, ...]) -> int:
    value = 0
    for i, bit in enumerate(word):
        if bit:
            value = 3 * value + 2**i
    return value


def first_return(word: tuple[int, ...], cut: int, j: int) -> tuple[int, tuple[int, ...]]:
    count = sum(word[:cut])
    length = len(word)
    target = 1 - word[0]
    for r in range(1, length):
        count += word[(r + cut - 1) % length] - word[r - 1]
        if count == j + target and word[r] == target and word[(r + cut) % length] == 1 - target:
            return r, word[r:] + word[:r]
    raise ValueError("A crossing must have a later opposite cyclic crossing")


def laws(length: int, weight: int):
    m = length // 2
    cut, j = m - 1, weight // 2 - 1
    k2 = weight - j
    d = abs(2**length - 3**weight)
    left, right = words(m - 2, j), words(m, k2 - 1)
    alpha, beta = 3**k2, 2**cut
    offset = 2**(cut - 1) * 3**(k2 - 1)
    other_offset = pow(2, -1, d) * 3**(weight - 1) % d
    up = [(alpha * carry(u) + offset) % d for u in left]
    down = [(3**(k2 - 1) * carry(u) + other_offset) % d for u in left]
    reflected = [-beta * carry(v) % d for v in right]
    return d, left, right, up, down, reflected, offset, other_offset


def small_flux_check() -> tuple[bool, int]:
    ok, cells = True, 0
    for length in range(4, 13, 2):
        m, cut = length // 2, length // 2 - 1
        for weight in range(2, length):
            j, k2 = weight // 2 - 1, weight - (weight // 2 - 1)
            if not 0 <= j <= m - 2 or not 1 <= k2 <= m + 1:
                continue
            delta = 2**length - 3**weight
            if abs(delta) <= 1:
                continue
            cells += 1
            d, left, right, up, down, reflected, c, e = laws(length, weight)
            images = set()
            target = {(1,) + u + (0,) + v for u in left for v in right}
            up_count = down_count = diagonal_count = 0
            for i, u in enumerate(left):
                for t, v in enumerate(right):
                    w = (0,) + u + (1,) + v
                    wd = (1,) + u + (0,) + v
                    su, sv = carry(u), carry(v)
                    ok &= carry(w) == 2 * (3**k2 * su + c + 2**cut * sv)
                    ok &= carry(wd) == 3**(weight - 1) + 2 * 3**(k2 - 1) * su + 2**(cut + 1) * sv
                    ok &= (carry(w) % d == 0) == (up[i] == reflected[t])
                    ok &= (carry(wd) % d == 0) == (down[i] == reflected[t])
                    up_count += up[i] == reflected[t]
                    down_count += down[i] == reflected[t]
                    r, rot = first_return(w, cut, j)
                    images.add(rot)
                    h = sum(w[:r])
                    ok &= 2**r * carry(rot) == 3**h * carry(w) + delta * carry(w[:r])
                    ok &= (carry(w) % d == 0) == (carry(rot) % d == 0)
                    if r == 1:
                        ud, vd = rot[1:cut], rot[cut + 1:]
                        xd = (3**(k2 - 1) * carry(ud) + e) % d
                        yd = -2**cut * carry(vd) % d
                        ok &= h == 0 and 2 * xd % d == up[i] and 2 * yd % d == reflected[t]
                    if weight % 2 == 0 and v == (0,) + u + (1,):
                        diagonal_count += 1
                        ok &= carry(w) == (2**m + 3**(weight // 2)) * carry(v)
            ok &= images == target and up_count == down_count
            if weight % 2 == 0:
                ok &= diagonal_count == len(left)
                ok &= Fraction(diagonal_count, len(left) * len(right)) == Fraction(1, comb(m, weight // 2))
    return ok, cells


def profile(up: list[int], down: list[int], right: list[int], d: int, s: int):
    bins = 2**s
    cr = Counter(((x + 1) * bins - 1) // d for x in right)
    result, qs = [], []
    for values in (up, down):
        cf = Counter(((x + 1) * bins - 1) // d for x in values)
        by_size = Counter()
        for i in cf.keys() & cr.keys():
            size = (i + 1) * d // bins - i * d // bins
            by_size[size] += cf[i] * cr[i]
        result.append({str(n): p for n, p in sorted(by_size.items())})
        qs.append(Fraction(d, len(values) * len(right))
                  * sum((Fraction(p, n) for n, p in by_size.items()), Fraction()))
    return result, qs


def scalar_counterexample_check(data: dict) -> bool:
    length, weight = data["A"], data["K"]
    d, left, right, up, down, reflected, c, e = laws(length, weight)
    ok = (d == data["D"] and len(left) == data["left_size"]
          and len(right) == data["right_size"] and len(left) * len(right) == data["N"]
          and c == data["c"] and e == data["e"]
          and 7 * weight > 4 * length and 2 * 3**weight <= 2**length)
    qs = {}
    for row in data["profiles"]:
        pairs, values = profile(up, down, reflected, d, row["s"])
        ok &= pairs == [row["up"], row["down"]]
        qs[row["s"]] = values
    dp, dn = (qs[14][i] - qs[13][i] for i in (0, 1))
    ok &= dp - dn < 0 and -dn / (dp - dn) == Fraction(*data["theta_lower"])
    dp, dn = (qs[17][i] - qs[16][i] for i in (0, 1))
    ok &= dp - dn > 0 and -dn / (dp - dn) == Fraction(*data["theta_upper"])
    return ok and Fraction(*data["theta_lower"]) > Fraction(*data["theta_upper"])


def transport_check(data: dict) -> bool:
    length, weight = data["A"], data["K"]
    cut, j = length // 2 - 1, weight // 2 - 1
    k2 = weight - j
    d, left, right, up, down, reflected, c, e = laws(length, weight)
    ok = True
    for row in data["joint"]:
        s, bins = row["s"], 2**row["s"]
        right_cells = defaultdict(list)
        for v, y in zip(right, reflected):
            right_cells[((y + 1) * bins - 1) // d].append((v, y))
        single = 0
        joint = Counter()
        for u, x in zip(left, up):
            address = ((x + 1) * bins - 1) // d
            for v, _ in right_cells[address]:
                single += 1
                w = (0,) + u + (1,) + v
                r, rot = first_return(w, cut, j)
                h = sum(w[:r])
                ud, vd = rot[1:cut], rot[cut + 1:]
                xd = (3**(k2 - 1) * carry(ud) + e) % d
                yd = -2**cut * carry(vd) % d
                if ((xd + 1) * bins - 1) // d == ((yd + 1) * bins - 1) // d:
                    joint[(r, h)] += 1
        pairs, _ = profile(up, down, reflected, d, s)
        ok &= single == row["single_up"] and sum(pairs[1].values()) == row["single_down"]
        ok &= [[r, h, n] for (r, h), n in sorted(joint.items())] == row["types"]
        ok &= sum(joint.values()) > Fraction(data["N"], 2**(2*s))
    w = tuple(map(int, data["word"]))
    r, rot = first_return(w, cut, j)
    ok &= len(w) == length and sum(w) == weight and w[0] == 0 and w[cut] == 1
    ok &= sum(w[1:cut]) == j
    x = (3**k2 * carry(w[1:cut]) + c) % d
    y = -2**cut * carry(w[cut + 1:]) % d
    xd = (3**(k2 - 1) * carry(rot[1:cut]) + e) % d
    yd = -2**cut * carry(rot[cut + 1:]) % d
    ok &= [x, y] == data["up_addresses"] and [xd, yd] == data["down_addresses"]
    ok &= r == data["r"] and sum(w[:r]) == data["h"]
    ok &= 2**r * carry(rot) == 3**sum(w[:r]) * carry(w) + d * carry(w[:r])
    ok &= x != y and xd != yd and 2**r * (xd - yd) == 3**sum(w[:r]) * (x - y)
    return ok


def chain_check(data: dict) -> bool:
    length, weight = data["A"], data["K"]
    cut, j = length // 2 - 1, weight // 2 - 1
    k2 = weight - j
    d, left, right, up, _, reflected, c, e = laws(length, weight)

    def addresses(w):
        u, v = w[1:cut], w[cut + 1:]
        x = ((3**k2 * carry(u) + c) if w[0] == 0
             else (3**(k2 - 1) * carry(u) + e)) % d
        return x, -2**cut * carry(v) % d

    ok = True
    for row in data["chains"]:
        bins = 2**row["s"]
        rc = defaultdict(list)
        for v, y in zip(right, reflected):
            rc[((y + 1) * bins - 1) // d].append(v)
        alive = []
        for u, x in zip(left, up):
            alive.extend((0,) + u + (1,) + v for v in rc[((x + 1) * bins - 1) // d])
        counts = [len(alive)]
        for _ in range(row["stable_through"]):
            new = []
            for w in alive:
                _, rot = first_return(w, cut, j)
                x, y = addresses(rot)
                if ((x + 1) * bins - 1) // d == ((y + 1) * bins - 1) // d:
                    new.append(rot)
            alive = new
            counts.append(len(alive))
        expected = row["counts"]
        ok &= counts == expected + [expected[-1]] * (row["stable_through"] + 1 - len(expected))
    orbit = data["persistent_orbit"]
    bins = 2**orbit["s"]
    states = orbit["states"]
    for i, row in enumerate(states):
        w = tuple(map(int, row["word"]))
        r, rot = first_return(w, cut, j)
        x, y = addresses(w)
        ok &= len(w) == length and sum(w) == weight
        ok &= sum(w[:cut]) == j + w[0] and w[cut] == 1 - w[0]
        ok &= [x, y] == [row["x"], row["y"]] and x != y
        ok &= ((x + 1) * bins - 1) // d == row["address"] == ((y + 1) * bins - 1) // d
        ok &= r == row["r"] and sum(w[:r]) == row["h"]
        ok &= carry(w) == row["S"] and carry(w) % d == row["SmodD"] != 0
        ok &= ''.join(map(str, rot)) == states[(i + 1) % len(states)]["word"]
    return ok

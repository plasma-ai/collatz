"""Unchanged ordinary inputs: exact credit crossings, common futures and cofactors."""

from fractions import Fraction as F

from arithmetic import (
    G, I, J, K, affine, depth, edge, floor_check, full_depth,
    literal, price, require, residue, step,
)


def ninth_root(n):
    low, high = 0, 1 << ((n.bit_length() + 8) // 9)
    while low < high:
        mid = (low + high + 1) // 2
        if mid**9 <= n:
            low = mid
        else:
            high = mid - 1
    return low


def first_crossing(initial, budget, limit):
    bracket = ninth_root(budget - 1)
    require(bracket**9 < budget <= (bracket + 1)**9, "exact completion ceiling")
    y, power = initial, 1
    for t in range(limit + 1):
        numerator = y << t
        if numerator <= bracket * power:
            good = True
        elif numerator >= (bracket + 1) * power:
            good = False
        else:
            good = numerator**9 < budget * power**9
        if not good:
            require(t > 0 and numerator**9 >= budget * power**9, "actual first crossing")
            py, pt, pp = previous
            require((py << pt)**9 < budget * pp**9, "strict immediately preceding credit")
            return t, y, power
        previous = y, t, power
        if y % 2 == 0:
            power *= 3
        y = step(y)
    return None


def orbit(initial, limit=100000):
    y, word, seen = initial, "", {}
    while y not in seen:
        require(len(word) < limit, "orbit must repeat before explicit cap")
        seen[y] = len(word)
        word += "1" if y % 2 == 0 else "0"
        y = step(y)
    return seen, word, y


def check_finite(data):
    expected_repeats = [
        [5941, 5214, 5213, 5212], [8551, 7794, 7793, 7792],
        [11268, 10603, 10602, 10601], [5724, 6422, 6421, 6420],
        [833, 832, 831, 830], [3812, 3811, 3810, 3809],
    ]
    expected_cone = [5, 5, 5, 6, 2, 2]
    expected_failures = [
        [296, 234, 397, 397], [340, 226, 245, 344], [332, 254, 362, 477],
        [329, 323, 386, 263], [24, 33, 113, 53], [422, 222, 268, 255],
    ]
    require(len(data["heads"]) == 6, "six unchanged head fixtures")
    for index, row in enumerate(data["heads"]):
        Z, k, h = int(row["Z"]), row["k"], row["h"]
        word = row["word"]
        expected_word = I * k + J * h + "".join((I if i % 2 == 0 else J) * r for i, r in enumerate(row["runs"]))
        require(word == expected_word and h == 1, "specified input word")
        literal(Z, word)
        require(floor_check(Z, word) == (index != 4) and full_depth(Z) == 6,
                "five finite floors, mixed head fails its floor, all complete input D six")
        M = (Z + 4) // 2 ** (k + 1)
        stride = 2 ** (2 * k + 3 * h)
        limit = 2 * k + 3 * h + 3 * sum(row["runs"])
        budget = price(Z) * 2 ** (16 * k)
        members = list(map(int, row["members"]))
        require(len(set(members)) == len(members) == 47, "specified original bank domain")
        automatic = 0
        for c in members:
            N = M + c * stride
            require(N > 1 and depth(N) == 2 * k and price(N) < price(Z), "whole original bank member paid")
            automatic += (N + 2**limit - 1)**9 < budget
        require(automatic == 43, "43 word-independent finite passes")
        require(row["first_failures"] == expected_failures[index], "exact failure fixture")
        for offset, expected in enumerate(row["first_failures"]):
            N = M + (int(row["cmax"]) - offset) * stride
            cross = first_crossing(N, budget, limit)
            require(cross is not None and cross[0] == expected, "near-ceiling exact first failure")

        X0 = (5 * literal(Z, I * k + J) + 12) // 2
        V = F(8, 27) * X0
        require(V.denominator == 1 and depth(int(V)) == 5, "fixed graph ancestor")
        V = int(V)
        post = word[3 * (k + 1):]
        blocks = [I if post[t:t + 3] == I else K for t in range(0, len(post), 3)]
        target_word = "".join(blocks)
        target_values, x = {X0}, X0
        for bit in target_word:
            x = literal(x, bit)
            target_values.add(x)
        orbits = {}
        for j in range(2, 6):
            N = V // 2**j
            require(price(N) < price(Z), "unchanged halved original price")
            seen, sw, repeated = orbit(N)
            require(len(sw) == expected_repeats[index][j - 2], "source full orbit repetition clock")
            require(not target_values.intersection(seen), "no literal join to any retained H vertex")
            orbits[j] = seen, sw
            state = F(2) ** (3 - j) / 27, F(0), I
            cone_entry = None
            y, x = N, X0
            for t in range(len(blocks) - 1):
                state, source_word = edge(state, blocks[t + 1])
                y, x = literal(y, source_word), literal(x, blocks[t])
                require(y == state[0] * x + state[1], "both actual coordinates on unchanged source")
                if cone_entry is not None:
                    require(state[1] >= 9 * state[0], "cone persists on actual original")
                elif state[1] >= 9 * state[0]:
                    cone_entry = t + 1
            require(cone_entry == (expected_cone[index] if j == 2 else 1), "first cone entrance")
        Q = F(27 * V + 32, 64)
        require(Q.denominator == 1, "original Q integer")
        require(depth(int(Q)) == [6, 6, 6, 9, 0, 0][index], "deep original actual entrance depth")
        require((price(int(Q)) < price(Z)) == (index < 4), "deep original actual price")

        # Common-future identities among original sources, with guards proved
        # over the retained input cylinder by exact dyadic precision.
        pairs = [(3, 4, 4, 3), (3, 5, [57, 75, 75, 91][index], [55, 73, 73, 89][index])] if index < 4 else []
        if index == 5:
            pairs += [(2, 3, 5, 4), (2, 4, 14, 12), (2, 5, 14, 11)]
        if index == 4:
            # Identify all four by exact shared values, then check whether
            # their corresponding words are uniform original identities.
            for j in (3, 4, 5):
                common = orbits[2][0].keys() & orbits[j][0].keys()
                value = min(common, key=lambda v: orbits[2][0][v] + orbits[j][0][v])
                pairs.append((2, j, orbits[2][0][value], orbits[j][0][value]))
        A = F(5, 6) * G**k
        for j, jj, s, t in pairs:
            w, v = orbits[j][1][:s], orbits[jj][1][:t]
            a, b = affine(w)
            c, e = affine(v)
            require(a / 2**j == c / 2**jj and b == e, "original-source uniform common future")
            require(literal(V // 2**j, w) == literal(V // 2**jj, v), "actual positive source join")
            require((a * A * 2 ** len(word) / 2**j).denominator == 1 and
                    (c * A * 2 ** len(word) / 2**jj).denominator == 1,
                    "common-future guards covered by original input cylinder")

    family = data["cofactor"]
    k, period, fixed = family["k"], family["period"], family["fixed_subsequence_U"]
    require(k == 8 and period == 344373768 and fixed == 12617649715, "fixed cofactor progression")
    require(pow(8, period, 9**9) == 1 and pow(9, period, 64) == 1 and period % 4 == 0,
            "all-progression arithmetic guards")
    require(((F(3, 4) * G**8)**9) / 2**8 > 1, "uniform depth-three forward floor")
    require(F(5, 48) * G**8 < F(1, 3), "uniform original cofactor payment factor")
    require(len(family["rows"]) == 5, "five ordinary cofactor fixtures")
    for row in family["rows"]:
        r, U = row["r"], row["U"]
        Z, N = int(row["Z"]), int(row["N"])
        X0 = 8**r * U - 4
        require(0 < U < 123974556480 and U % 8 == 3, "positive bounded cofactor guard")
        require(Z == F(2, 45) * F(8, 9)**k * (8 ** (r + 1) * U - 5) - 4,
                "ordinary original formula")
        require(27 * N == X0 and price(N) < price(Z), "same original N3 payment")
        require((5 * literal(Z, I * k + J) + 12) // 2 == X0, "original H entrance")
        require(literal(N, "11001" + "0" * (3 * r - 5)) == U + 1, "literal cofactor endpoint")
        X = literal(X0, I * r)
        require(X == 9**r * U - 4 == int(row["Xend"]), "actual growing H endpoint")
        literal(X, K + I)
        ratio = F(8**r + 4, 8**r * U - 4)
        require(F(1, U) < ratio <= F(2, U), "cofactor cost bounds")
        require(F((U + 1) * 8**r, 27) - N == F(8**r + 4, 27), "whole original completion deposit")
        require(floor_check(Z, I * k + J + I * r + J), "entire finite forward floor")
        require(full_depth(Z) == row["input_D"] == 6 and full_depth(N) == row["source_D"] == 6,
                "complete finite cofactor depths")
        seen, _, _ = orbit(U + 1)
        require(2 in seen and 3 in seen, "fixed cofactor endpoint converges")

    fixed = data["fixed_continuation"]
    Z = int(fixed["Z"])
    require(Z == int(data["heads"][-1]["Z"]), "unchanged eighty-run original")
    initial, y, first_floor, first_non, word, at_one = price(Z), Z, None, None, "", None
    for t in range(5000):
        if first_floor is None and price(y) < initial:
            first_floor = t
        if y == 2:
            at_one = t
            break
        word += "1" if y % 2 == 0 else "0"
        if t % 3 == 2 and first_non is None and word[-3:] not in (I, J):
            first_non = t - 2
        y = step(y)
    require((first_floor, first_non, at_one) == (903, 741, 4105), "finite premise failure clocks")
    require(word[741:744] == "100", "first word outside input alphabet")
    budget = price(Z) * 2**288
    for row in fixed["members"]:
        N = int(row["source_z"])
        require(N == (Z + 4) // 2**19 + int(row["c"]) * 2**39, "unchanged selected source")
        seen, _, _ = orbit(N)
        require(seen.get(2) == row["cycle_time"], "selected source reaches native one")
        require(full_depth(N) == row["source_D"] and price(N) < price(Z),
                "selected original complete depth and price")
        cross = first_crossing(N, budget, 7000)
        require(cross is not None and cross[0] == row["first_credit_failure"]["t"], "post-capacity exact failure")
        require(full_depth(cross[1]) == row["first_credit_failure"]["full_D"], "complete D at credit failure")

"""Exact witnesses for carry equations, epoch replenishment, and finite pd tests."""

import math

from .cylinders import require


def val(n, prime):
    require(n > 0, "n > 0")
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def forward(z, target):
    initial = z
    L = O = E = 0
    word = []
    while L < target:
        d = val(z, 2)
        require(d in (2, 3), "d in (2, 3)")
        word.append(d)
        E = 3**d * E + 2 ** (L + d)
        L += d + 1
        O += d
        z = (3**d * z + 2**d) // 2 ** (d + 1)
    require(val(z, 2) in (2, 3), "val(z, 2) in (2, 3)")
    require(2**L * z == 3**O * initial + E, "2 ** L * z == 3 ** O * initial + E")
    return {
        "L": L,
        "O": O,
        "E": E,
        "terminal": z,
        "terminal_depth": val(z, 2),
        "word": word,
    }


def backward(z, target):
    initial = z
    J = K = C = 0
    word = []
    while K < target:
        v = val(2 * z - 1, 3)
        require(v >= 2, "v >= 2")
        d = 3 if v >= 3 else 2
        C = 2 ** (d + 1) * C + 2**d * 3**K
        J += d + 1
        K += d
        word.append(d)
        z = 2**d * ((2 * z - 1) // 3**d)
        require(z >= 4 and val(z, 2) == d, "z >= 4 and val(z, 2) == d")
    require(3**K * z == 2**J * initial - C, "3 ** K * z == 2 ** J * initial - C")
    return {"J": J, "K": K, "C": C, "oldest": z, "word": word}


def cylinder_for_epochs(pattern):
    word = [d for m in pattern for d in [2] * m + [3]]
    J = K = C = 0
    for d in word:
        C = 2 ** (d + 1) * C + 2**d * 3**K
        J += d + 1
        K += d
    q = 3**K
    r = C * pow(2**J, -1, q) % q
    z = r + q * ((8 - r) * pow(q, -1, 16) % 16)
    if z < 4:
        z += 16 * q
    initial = z
    observed = []
    for m in pattern:
        require(val(z + 4, 3) == 2 * m + 2, "val(z + 4, 3) == 2 * m + 2")
        for _ in range(m):
            require((2 * z - 1) % 9 == 0, "(2 * z - 1) % 9 == 0")
            z = 4 * ((2 * z - 1) // 9)
        require((2 * z - 1) % 27 == 0, "(2 * z - 1) % 27 == 0")
        z = 8 * ((2 * z - 1) // 27)
        require(z >= 4 and val(z, 2) == 3, "z >= 4 and val(z, 2) == 3")
        observed.append(m)
    return {
        "pattern": observed,
        "z": initial,
        "oldest": z,
        "K": K,
        "J": J,
        "modulus": 16 * q,
    }


def shortcut(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def pd_horizon(x):
    z = x + 1
    d = val(z, 2)
    left = z**3
    right = 2 ** (3 * d)
    H = 0
    while left >= right:
        left *= 27
        right *= 32
        H += 1
    return H


def finite_pd(x):
    H = pd_horizon(x)
    d0 = val(x + 1, 2)
    y = x
    answer = True
    for s in range(H):
        if 3 * val(y + 1, 2) - 2 * s > 3 * d0:
            answer = False
        y = shortcut(y)
    for s in range(H, H + 20):
        require(
            3 * val(y + 1, 2) - 2 * s < 3 * d0, "3 * val(y + 1, 2) - 2 * s < 3 * d0"
        )
        y = shortcut(y)
    return (answer, H)


def run():
    fixture = [[86964497809404, 85224378852212], [95209853112924, 93469734155732]]
    rows = []
    for a, p in fixture:
        F, P = (forward(a, 47), backward(p, 30))
        require(
            2**46 <= a < 2**47 and 2**46 <= p < 2**47,
            "2 ** 46 <= a < 2 ** 47 and 2 ** 46 <= p < 2 ** 47",
        )
        rows.append({"a": a, "p": p, "future": F, "past": P})
    F, P = (rows[0]["future"], rows[0]["past"])
    G, Q = (rows[1]["future"], rows[1]["past"])
    lhs = 2 ** (P["J"] + Q["J"]) * 3 ** G["O"] * (
        2 ** F["L"] * F["terminal"] - F["E"]
    ) - 3 ** (F["O"] + G["O"]) * 2 ** Q["J"] * (3 ** P["K"] * P["oldest"] + P["C"])
    rhs = 2 ** (P["J"] + Q["J"]) * 3 ** F["O"] * (
        2 ** G["L"] * G["terminal"] - G["E"]
    ) - 3 ** (F["O"] + G["O"]) * 2 ** P["J"] * (3 ** Q["K"] * Q["oldest"] + Q["C"])
    require(lhs == rhs, "lhs == rhs")
    high_three = []
    for v in range(3, 32, 2):
        c = 49 * pow(3**v, -1, 64) % 64
        if c % 3 == 0:
            c += 64
        h = (c * 3**v - 1) // 4
        z = 9 * h - 4
        previous = 8 * ((2 * z - 1) // 27)
        require(val(z, 2) == 3, "val(z, 2) == 3")
        require(
            val(z + 4, 2) == val(previous + 4, 2) == 2,
            "val(z + 4, 2) == val(previous + 4, 2) == 2",
        )
        require(val(z + 4, 3) == 2, "val(z + 4, 3) == 2")
        require(val(previous + 4, 3) == v - 1, "val(previous + 4, 3) == v - 1")
        require(
            previous >= 4 and val(previous, 2) == 3,
            "previous >= 4 and val(previous, 2) == 3",
        )
        high_three.append({"v": v, "c": c, "z": z, "previous": previous})
    high_two = []
    for r in range(5, 41):
        h = next(
            (h for h in range(1, 55, 2) if h % 3 and val(4 * 2**r * h + 1, 3) == 1)
        )
        z = 9 * 2**r * h - 4
        previous = 8 * ((2 * z - 1) // 27)
        require(
            val(z, 2) == 2 and val(previous, 2) == 3,
            "val(z, 2) == 2 and val(previous, 2) == 3",
        )
        require(
            val(z + 4, 3) == 2 and val(previous + 4, 3) == 0,
            "val(z + 4, 3) == 2 and val(previous + 4, 3) == 0",
        )
        require(
            val(z + 4, 2) == r and val(previous + 4, 2) == 2,
            "val(z + 4, 2) == r and val(previous + 4, 2) == 2",
        )
        high_two.append({"r": r, "h": h, "z": z, "previous": previous})
    patterns = [
        [0, 0, 0, 0, 0],
        [1, 4, 0, 2, 0, 5],
        [0, 2, 1, 3, 1, 0, 4],
        [6, 0, 1, 0, 3, 2],
    ]
    epoch_cylinders = [cylinder_for_epochs(pattern) for pattern in patterns]
    z = 68
    previous = 8 * ((2 * z - 1) // 27)
    require(previous == 40, "previous == 40")
    require(
        (previous + 4) * 27 == 16 * (z + 4) + 36,
        "(previous + 4) * 27 == 16 * (z + 4) + 36",
    )
    epoch_example = {
        "z": z,
        "previous": previous,
        "actual_log2_descent": math.log2((z + 4) / (previous + 4)),
        "homogeneous_log2_descent": math.log2(27 / 16),
    }
    pd_examples = []
    for x in (1, 2, 3, 5, 7, 27, 31, 63, 127, 603, 1096359):
        is_pd, H = finite_pd(x)
        pd_examples.append({"x": x, "pd": is_pd, "horizon": H})
    source_examples = []
    for source in (1, 5, 27, 603):
        orbit = []
        seen = set()
        x = source
        while x not in seen:
            require(len(orbit) < 10000, "len(orbit) < 10000")
            seen.add(x)
            orbit.append(x)
            x = shortcut(x)
        selected = [y for y in orbit if val(y + 1, 2) <= 3 and finite_pd(y)[0]]
        twice = orbit + [x, shortcut(x), shortcut(shortcut(x))] * 4
        repeated_selected = {y for y in twice if val(y + 1, 2) <= 3 and finite_pd(y)[0]}
        require(
            set(selected) == repeated_selected, "set(selected) == repeated_selected"
        )
        source_examples.append(
            {
                "source": source,
                "distinct_values": len(orbit),
                "shallow_pd_values": sorted(selected),
                "selected_count": len(selected),
            }
        )
    depth_four = []
    for length in (3, 6, 12):
        modulus = 2 ** (5 * (length + 1))
        z = -16 * pow(49, -1, modulus) % modulus
        initial = z
        for _ in range(length):
            require(val(z, 2) == 4, "val(z, 2) == 4")
            z = (81 * z + 16) // 32
        require(val(z, 2) == 4, "val(z, 2) == 4")
        depth_four.append({"blocks": length, "z": initial, "terminal": z})
    minus = [5, 7, 10]
    require(
        [(3 * x - 1) // 2 if x % 2 else x // 2 for x in minus] == minus[1:] + minus[:1],
        "[(3 * x - 1) // 2 if x % 2 else x // 2 for x in minus] == minus[1:] + minus[:1]",
    )
    require(2**3 * 4 == 3**2 * 4 - 4, "2 ** 3 * 4 == 3 ** 2 * 4 - 4")
    require(3**2 * 4 == 2**3 * 4 + 4, "3 ** 2 * 4 == 2 ** 3 * 4 + 4")
    quinary = [13, 33, 83, 208, 104, 52, 26]
    require(
        [(5 * x + 1) // 2 if x % 2 else x // 2 for x in quinary]
        == quinary[1:] + quinary[:1],
        "[(5 * x + 1) // 2 if x % 2 else x // 2 for x in quinary] == quinary[1:] + quinary[:1]",
    )
    quinary_pairs = []
    common_evaluation = None
    for shift in (0, 24000, 48000):
        a, p = (2236 + shift, 2188 + shift)
        terminal = (25 * a + 4) // 8
        oldest = (16 * p - 8) // 125
        require(
            a % 3 == p % 3 == terminal % 3 == oldest % 3 == 1,
            "a % 3 == p % 3 == terminal % 3 == oldest % 3 == 1",
        )
        require(
            val(a, 2) == val(terminal, 2) == 2, "val(a, 2) == val(terminal, 2) == 2"
        )
        require(
            val(p, 2) == 2 and val(oldest, 2) == 3,
            "val(p, 2) == 2 and val(oldest, 2) == 3",
        )
        require(a.bit_length() == p.bit_length(), "a.bit_length() == p.bit_length()")
        require(8 * terminal == 25 * a + 4, "8 * terminal == 25 * a + 4")
        require(125 * oldest == 16 * p - 8, "125 * oldest == 16 * p - 8")
        D = 2 ** (4 + 3) * terminal - 2**4 * 4 - 5 ** (2 + 3) * oldest - 5**2 * 8
        G = 2**4 * 5**2
        require(D == G * 48, "D == G * 48")
        if common_evaluation is not None:
            require(
                D * common_evaluation[1] == common_evaluation[0] * G,
                "D * common_evaluation[1] == common_evaluation[0] * G",
            )
        common_evaluation = (D, G)
        quinary_pairs.append({"a": a, "p": p, "terminal": terminal, "oldest": oldest})
    for rho_num, rho_den, records in (
        (5, 4, [(3, 12, 12), (4, 20, 20)]),
        (2, 1, [(3, 12, 12), (6, 68, 68)]),
    ):
        ordered = sum(
            (
                u != v
                and u[1] - u[2] == v[1] - v[2]
                and (rho_num * min(u[0], v[0]) <= rho_den * max(u[0], v[0]))
                for u in records
                for v in records
            )
        )
        require(ordered == 2, "ordered == 2")
    result = {
        "four_history_fixture": rows,
        "four_history_equation": True,
        "ternary_replenishment": high_three,
        "binary_release": high_two,
        "arbitrary_epoch_cylinders": epoch_cylinders,
        "affine_epoch_correction": epoch_example,
        "finite_pd_examples": pd_examples,
        "rooted_source_examples": source_examples,
        "depth_four_positive_completions": depth_four,
        "quinary_four_and_six_history_pairs": quinary_pairs,
        "signed_cycle": minus,
        "quinary_cycle": quinary,
    }
    return result

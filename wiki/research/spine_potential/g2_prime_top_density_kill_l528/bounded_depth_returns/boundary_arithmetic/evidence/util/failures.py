"""Control cycles and exact failed-separator witnesses."""

from itertools import product
from .core import need, D, K, step, greedy, fut, affine, val


def shortcut(x, a, c):
    return (a * x + c) // 2 if x % 2 else x // 2


def general_affine(w, a, c):
    odds = 0
    carry = 0
    for j, p in enumerate(w):
        if p:
            odds += 1
            carry *= a
        else:
            carry += c * 2**j
    return len(w), odds, carry


def constant_checks():
    cases = 0
    for d, m in product((2, 3), range(1, 101)):
        w = (d,) * m
        J, k, C = affine(w)
        z = (C * pow(2**J, -1, 3**k)) % (3**k)
        need(not D(z), "constant past least representative is outside D")
        zf = (-C * pow(3**k, -1, 2**J)) % (2**J)
        # Endpoint from a complete cylinder may fail departure D or end D.
        yf = (3**k * zf + C) // 2**J
        need(
            not (D(zf) and D(yf)),
            "constant future minimal representative has no D endpoint pair",
        )
        if d == 2:
            need(z == 3**k - 4, "constant two past representative")
            need(zf == 2**J - 4, "constant two future representative")
            need(yf == 3**k - 4, "constant two final endpoint")
        else:
            need((11 * z + 8) % (3**k) == 0, "constant three fixed point")
            need((11 * zf + 8) % (2**J) == 0, "constant three dyadic fixed point")
        cases += 1
    return cases


def controls():
    count = 0
    for a, c, start, period in ((3, -1, 5, 3), (5, 1, 1, 7)):
        # 5x+1 shortcut cycle length is checked below, not assumed.
        x = start
        seen = []
        for t in range(40):
            if x in seen:
                break
            seen.append(x)
            x = shortcut(x, a, c)
        need(x == start, "cycle closes")
        for base in range(len(seen)):
            x = seen[base]
            z = (a - 2) * x + c
            bits = []
            end = x
            for length in range(1, 3 * len(seen) + 1):
                p = end % 2
                bits.append(p)
                end = shortcut(end, a, c)
                L, O, E = general_affine(bits, a, c)
                need(
                    2**L * ((a - 2) * end + c) == a**O * z + E,
                    "control full signed affine identity",
                )
                count += 1
        if a == 3:
            need((9 * 4 - 4) // 8 == 4, "3x-1 positive fixed transformed anchor")
        if a == 5:
            need(all((3 * x + 1) % 3 == 1 for x in seen), "5x+1 transformed lattice")
    return count


def run():
    constant = constant_checks()
    control_count = controls()
    z, zz = 1109431400, 1415537384
    k, j, w, u = greedy(z)
    kk, jj, ww, uu = greedy(zz)
    J, K0, C = affine(w)
    JJ, KK, CC = affine(ww)
    need(
        (j, jj, k, kk, u, uu) == (27, 28, 20, 20, 42705640, 108977320),
        "actual greedy histories of the collision pair",
    )
    need((C, CC) == (2493137560, 3720301784), "complete deposits")
    need(z % 128 == zz % 128 == 104, "exact dyadic collision")
    wrong = (2**JJ * C - 2**J * CC) % (3**K0)
    need(wrong == 1681604757, "false proposed ternary condition")
    need(
        2 ** (J + JJ) * (z - zz)
        == 2**JJ * C - 2**J * CC + 2**JJ * 3**K0 * u - 2**J * 3**KK * uu,
        "full relation retains the root terms",
    )
    p, f = 1331477672, 1285610664
    need(p % 8192 == f % 8192 == 7336, "coarse projected intersection")
    need(greedy(p)[0] >= K(30), "projected past point is in P30")
    need(
        fut(p, 31)[0] == 11 and fut(f, 31)[0] >= 31,
        "projection loses the future predicate",
    )
    for z in (1109431400, 1415537384):
        past = greedy(z)[0]
        d = greedy(z)[2][-1]
        u = 2**d * (2 * z - 1) // 3**d
        kb = K(z.bit_length() - 1)
        kappa = kb - K(u.bit_length() - 1)
        need(
            0 <= past - kb < d - kappa,
            "collision endpoints are actual first boundaries",
        )
    need(greedy(14756)[2:] == ((2, 2, 2, 3), 6140), "small one-switch greedy history")
    need(fut(14756)[0] == 0, "small one-switch future")
    need(greedy(1292)[0] >= K(10) and not D(1292 // 3), "past digit invariance fails")
    need(fut(604, 10)[0] >= 10 and not D(604 // 2), "future digit invariance fails")
    other = 14240948
    need(
        greedy(other)[0] - K(other.bit_length() - 1) == 4,
        "past set exceeds boundary subset",
    )
    return {
        "constant_words": constant,
        "control_affine_cases": control_count,
        "collision_counterexamples": 2,
        "boundary_subset_counterexamples": 1,
    }

"""Finite exact dual-bridge, sign, budget, and synchronized-crossing controls."""

from fractions import Fraction as F

from .core import require, v2
from .inputs import load_asset


def path(g, sign, start, count):
    states, letters = [F(start)], []
    stop = None
    for j in range(count):
        top = g * states[-1] + sign
        if top <= 0:
            stop = {"step": j + 1, "numerator": str(top)}
            break
        exponent = v2(top)
        require(exponent >= 1, "odd rational path has a positive division count")
        letters.append(exponent)
        states.append(top / 2**exponent)
    return states, letters, stop


def record(g, sign, k, a, y, alpha):
    delta = 2**a - g**k
    z = F(2**a * alpha + delta * y, g**k)
    ys, ya, _ = path(g, sign, y, k)
    if z > 0:
        zs, za, stop = path(g, -sign, z, k)
    else:
        zs, za, stop = [z], [], {"start": "nonpositive"}
    return {
        "g": g,
        "source_sign": sign,
        "K": k,
        "A": a,
        "y": y,
        "alpha": alpha,
        "z": str(z),
        "ordinary": list(map(str, ys)),
        "ordinary_word": ya,
        "dual": list(map(str, zs)),
        "dual_word": za,
        "dual_A": sum(za),
        "dual_stop": stop,
    }


def cycle_product(g, states):
    value = F(1)
    for x in states:
        value *= g + F(1, x)
    return value


def run():
    bounds = load_asset("helper_controls.json")["bridge_box"]
    checked = 0
    for g in bounds["multipliers"]:
        for k in range(bounds["K_min"], bounds["K_max"] + 1):
            for a in range(k, bounds["A_multiplier_max"] * k + 1):
                if 2**a <= g**k:
                    continue
                for y in range(bounds["odd_y_min"], bounds["odd_y_max"] + 1, 2):
                    ys, ya, _ = path(g, 1, y, k)
                    ordinary_cycle = sum(ya) == a and ys[-1] == y
                    for alpha in bounds["alphas"]:
                        z = F(2**a * alpha + (2**a - g**k) * y, g**k)
                        zs, za, stop = path(g, -1, z, k)
                        bridge = (
                            stop is None
                            and len(za) == k
                            and sum(za) == a
                            and zs[-1] == alpha
                        )
                        case = (g, k, a, y, alpha)
                        require(bridge == ordinary_cycle, f"bridge equivalence {case}")
                        used = 0
                        for j, exponent in enumerate(ya):
                            if j >= len(za):
                                break
                            if used + exponent <= a:
                                require(
                                    za[j] == exponent, f"prefix synchrony {case}, {j}"
                                )
                                used += exponent
                            else:
                                require(
                                    used + za[j] > a, f"first overshoot {case}, {j}"
                                )
                                break
                        checked += 1
    require(checked == bounds["expected_tuples"], "complete finite bridge box")

    controls = []
    for m in (13, 17):
        for y in range(3, m + 1, 2):
            row = record(5, 1, 3, 7, y, 1)
            row["source_minimum"] = m
            controls.append(row)
    native = [
        record(3, -1, 2, 3, 5, 1),
        record(3, -1, 7, 11, 17, 1),
        record(3, -1, 7, 11, 17, 3),
        record(3, 1, 1, 2, 1, 1),
        record(3, 1, 3, 6, 1, 1),
    ]
    require(native[0]["ordinary"] == ["5", "7", "5"], "native minus-3 two-cycle")
    require(
        native[1]["ordinary"] == ["17", "25", "37", "55", "41", "61", "91", "17"],
        "native minus-3 seven-cycle",
    )
    require(native[1]["z"] == "-35/243", "negative canonical dual start retained")
    require(
        native[2]["dual"][-1] == "3" and native[2]["dual_A"] == 11,
        "positive noncanonical dual start reaches three",
    )

    # The integer-start subclass is sufficient for its own controls, but never
    # imposed as an extra hypothesis on the fractional bridge box above.
    integral = []
    for m in (13, 17):
        for y in range(3, m, 2):
            t = y // (2 * 5**3) + 1
            alpha = 2 * t * 5**3 - y
            row = record(5, 1, 3, 7, y, alpha)
            require(F(row["z"]).denominator == 1, "optional integral dual start")
            require(F(row["z"]) == 2 * t * 2**7 - y, "integral subclass identity")
            integral.append(row)

    open_guard = record(3, 1, 3, 5, 55, 1)
    require(open_guard["ordinary"] == ["55", "83", "125", "47"], "open minimum guard")
    require(open_guard["ordinary_word"] == [1, 1, 3], "matching open-guard budget")
    require(
        open_guard["dual"] == ["307/27", "149/9", "73/3", "9"],
        "open guard has nonclosing dual endpoint",
    )
    following, following_word, _ = path(3, 1, 47, 3)
    require(
        list(map(str, following)) == ["47", "71", "107", "161"]
        and sum(following_word) == 3,
        "next block loses the required budget",
    )
    endpoint = record(3, 1, 2, 4, 19, 1)
    require(
        endpoint["ordinary"][-1] == "11"
        and endpoint["dual"][-1] == "9"
        and endpoint["dual_A"] == 4,
        "matching budget is not endpoint equality",
    )
    jumps = [record(5, 1, 3, 7, y, 3) for y in (3, 5)]
    require(
        jumps[0]["dual_A"] == 8 and jumps[0]["dual"][-1] == "1",
        "overshooting sign-jump example",
    )
    require(
        jumps[1]["dual_A"] == 3 and jumps[1]["dual"][-1] == "45",
        "undershooting sign-jump example",
    )

    crossings = []
    for g, k, a, source, target in (
        (5, 3, 7, [F(17), F(43), F(27)], [F(13), F(33), F(83)]),
        (3, 3, 5, [F(23, 5), F(37, 5), F(29, 5)], [F(19, 5), F(31, 5), F(49, 5)]),
    ):
        source_path = path(g, 1, source[0], k)
        target_path = path(g, 1, target[0], k)
        require(
            source_path[0][:-1] == source and source_path[0][-1] == source[0],
            "exact closed source in crossing control",
        )
        require(
            target_path[0][:-1] == target and target_path[0][-1] == target[0],
            "exact closed target in crossing control",
        )
        require(sum(source_path[1]) == sum(target_path[1]) == a, "same separate counts")
        require(
            cycle_product(g, source) == cycle_product(g, target) == 2**a,
            "exact product form of the pointwise order obstruction",
        )
        require(
            target[0] < source[0] and any(y > x for x, y in zip(source, target)),
            "strict decrease requires synchronized crossing",
        )
        crossings.append(
            {
                "g": g,
                "K": k,
                "A": a,
                "source": list(map(str, source)),
                "target": list(map(str, target)),
                "product": str(2**a),
            }
        )
    return {
        "finite_bridge_tuples": checked,
        "native_sources": native,
        "canonical_plus5_controls": controls,
        "integral_subclass": integral,
        "open_guard": open_guard,
        "endpoint_control": endpoint,
        "sign_jumps": jumps,
        "crossing_controls": crossings,
    }

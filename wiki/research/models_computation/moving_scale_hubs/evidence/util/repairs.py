"""Exact finite graph checks; no asymptotic inference."""

import math
from collections import Counter

from util.graph import boundary_graph, step


def sterile_last_low():
    k = 160
    m, a, D = (2**k - 1, 3**k - 1, 2**k)
    if not m % 3 == 0:
        raise ValueError("m % 3 == 0")
    x = m
    for j in range(k):
        if not x == 3**j * 2 ** (k - j) - 1:
            raise ValueError("x == 3 ** j * 2 ** (k - j) - 1")
        if not x % 2 == 1:
            raise ValueError("x % 2 == 1")
        x = step(x, 3, 1)
        if not x >= D:
            raise ValueError("x >= D")
    if not x == a:
        raise ValueError("x == a")
    count, x = (0, m)
    while x <= a:
        count += 1
        x *= 2
    numerator, denominator = (236623599, 222935164968095780060)
    lhs = numerator**64 * a**41
    rhs = count**64 * denominator**64 * (2 * D) ** 41
    if not lhs > rhs:
        raise ValueError("lhs > rhs")
    x, tail_steps = (a, 0)
    while x != 1 and tail_steps < 100000:
        x = step(x, 3, 1)
        tail_steps += 1
    if not x == 1:
        raise ValueError("x == 1")
    return {
        "k": k,
        "m": m,
        "a": a,
        "D": D,
        "P_m(a)": count,
        "a_to_1_steps": tail_steps,
        "exact_floor_comparison": "c4*(a/(2*D))**(41/64) > P_m(a)",
        "power_integer_comparison": "PASS",
    }


def actual_paths():
    if not (step(1, 3, 1) == 2 and step(2, 3, 1) == 1):
        raise ValueError("step(1, 3, 1) == 2 and step(2, 3, 1) == 1")
    labels, _ = boundary_graph(1, 64, 3, 1)
    if not (labels[23] == 80 and labels[27] == 71):
        raise ValueError("labels[23] == 80 and labels[27] == 71")
    path = [27]
    while path[-1] != 23:
        path.append(step(path[-1], 3, 1))
        if not len(path) < 200:
            raise ValueError("len(path) < 200")
    return {
        "cycle_partition": {"a": 2, "E": 2, "H": 1, "Lstar": [1], "sum_P": 2},
        "first_exit_not_backward_closed": {
            "A": 64,
            "m": 23,
            "n": 27,
            "exit_m": 80,
            "exit_n": 71,
            "n_to_m_path": path,
        },
    }


def coalescence(A, q, c):
    labels, times = boundary_graph(1, A, q, c)
    R = [n for n in range(1, A) if labels[n] >= A]
    masses = [0] * A
    for n in R:
        masses[n] = 1
    for n in sorted(R, key=lambda n: times[n], reverse=True):
        y = step(n, q, c)
        if y < A:
            masses[y] += masses[n]
    exits = Counter(labels[n] for n in R)
    moment = sum(v * v for v in exits.values())
    duration = sum(times[n] for n in R)
    branch_products = 0
    top_branch = (0, 0, 0, 0)
    for z in R:
        children = []
        if 2 * z < A:
            children.append(2 * z)
        if (2 * z - c) % q == 0:
            u = (2 * z - c) // q
            if 1 <= u < A:
                if not u % 2:
                    raise ValueError("u % 2")
                children.append(u)
        if not masses[z] == 1 + sum(masses[v] for v in children):
            raise ValueError("masses[z] == 1 + sum((masses[v] for v in children))")
        if len(children) == 2:
            p = masses[children[0]] * masses[children[1]]
            branch_products += p
            top_branch = max(
                top_branch, (p, z, masses[children[0]], masses[children[1]])
            )
    if not moment == 2 * duration - len(R) + 2 * branch_products:
        raise ValueError("moment == 2 * duration - len(R) + 2 * branch_products")
    return {
        "map": [q, c],
        "A": A,
        "exit_starts": len(R),
        "M2": moment,
        "total_exit_time": duration,
        "branch_products": branch_products,
        "top_branch_product_z_even_odd": top_branch,
        "M2_exponent": math.log(moment, A),
        "branch_share": 2 * branch_products / moment,
    }


def two_scale(A, q, c):
    labels_a, _ = boundary_graph(1, A, q, c)
    labels_b, _ = boundary_graph(1, 2 * A, q, c)
    phi = Counter(v for v in labels_a[1:] if v >= A)

    def image(v):
        return v if v >= 2 * A else labels_b[v]

    old = Counter()
    multiplicities = Counter()
    survivors_diagonal = 0
    for v, weight in phi.items():
        y = image(v)
        if y >= 2 * A:
            old[y] += weight
            multiplicities[y] += 1
            survivors_diagonal += weight * weight
    injection = Counter(labels_b[n] for n in range(A, 2 * A) if labels_b[n] >= 2 * A)
    total = Counter(v for v in labels_b[1:] if v >= 2 * A)
    if not old + injection == total:
        raise ValueError("old + injection == total")
    low_energy = sum(v * v for v in phi.values())
    upper_energy = sum(v * v for v in total.values())
    loss = low_energy - survivors_diagonal
    merge = sum(v * v for v in old.values()) - survivors_diagonal
    source = sum(v * v for v in injection.values())
    cross = 2 * sum((v * injection.get(y, 0) for y, v in old.items()))
    if not upper_energy - low_energy == merge + source + cross - loss:
        raise ValueError("upper_energy - low_energy == merge + source + cross - loss")
    return {
        "map": [q, c],
        "A": A,
        "M2_A": low_energy,
        "M2_2A": upper_energy,
        "lost_diagonal": loss,
        "old_merge_cross": merge,
        "source_energy": source,
        "old_new_cross": cross,
        "max_boundary_merge_multiplicity": max(multiplicities.values(), default=0),
        "old_weighted_energy_ratio": sum(v * v for v in old.values()) / low_energy,
    }

"""Clock-insertion repair of the two failed repeated-word batch targets."""

from functools import lru_cache

from .cuts import arc, candidate, controls, determinant, need, phases
from .batches import compile_trace
from .periods import complete_lower_class


def reach(w, v):
    for i in range(len(w)):
        u = arc(w, i, len(w))
        for j in range(len(v)):
            target = arc(v, j, len(v))
            @lru_cache(None)
            def suffix(start, at):
                if at == len(target):
                    return () if start == len(u) else None
                for end in range(start + 1, len(u) - (len(target) - at - 1) + 1):
                    size = end - start
                    if size == 1 and u[start] != target[at]:
                        continue
                    tail = suffix(end, at + 1)
                    if tail is not None:
                        return (size,) + tail
                return None
            sizes = suffix(0, 0)
            if sizes is not None:
                return u, target, sizes, i, j
    return None


def main():
    source, d = (1,) * 12 + (2, 3, 7), 13 * 186793
    bounds, all_lower = complete_lower_class()
    report = {"minimum_bounds": bounds, "targets": []}
    for v, row in sorted(all_lower.items()):
        if not row["nonconstant"]:
            continue
        witness = reach(source, v*2)
        need(witness is not None, ("signed-clock batch reach", v))
        u, target, sizes, i, j = witness
        trace = compile_trace(u, target, sizes, 3, d)
        need(len(trace) == 5, "minimum five-merge witness")
        actual = candidate(target, 3, d)
        need(actual["period"] == 5 and actual["integer"] and actual["positive"], actual)
        need(actual["normalized_conductor"] == 13, actual)
        report["targets"].append({"primitive_word": v, "source_rotation": i,
            "target_rotation": j, "source_word": u, "target_word": target,
            "block_sizes": sizes, "trace": trace, "actual_target": actual})
        print(v, "maximum/13", row["maximum"] + "/13", "sizes", sizes,
              "clock_insertions", [x["removed_bits"] for x in trace if x["removed_bits"] < 0])

    # Exact first test of negative clocks on the retained ordinary controls.
    # For these small controls, total <= n*ceil(log2(m+|d|)) is a safe finite
    # positive-integer bound (negative forcing only lowers each factor).
    tested, accepted = 0, []
    for name, m, forcing, w in controls:
        if name.startswith("prime_") or len(w) == 1:
            continue
        xs = phases(w, m, forcing)
        need(all(x.denominator == 1 for x in xs), "integer control")
        ceiling = (m + abs(forcing)).bit_length()
        for i in range(len(w)):
            u = arc(w, i, len(w))
            for s in range(1, ceiling*(len(w)-1) - sum(w) + 1):
                v = (u[0] + u[1] + s,) + u[2:]
                dt = determinant(v, m)
                h = (2**s*m - 1)*xs[(i+1) % len(w)] + 2**s*forcing
                z = phases(v, m, forcing)[0]
                need(z == xs[i] - m**(len(w)-2)*2**u[0]*h/dt, ("negative-clock formula", name, i, s))
                need((z.denominator == 1) == (int(h) % abs(dt) == 0), ("negative-clock admission", name, i, s))
                recovered = (dt*z + forcing*m**(len(w)-2)*(2**s*(m + 2**u[0]) - 1)) / (2**s*determinant(w, m))
                need(recovered == xs[i], ("negative-clock inverse", name, i, s))
                tested += 1
                row = candidate(v, m, forcing)
                if row["integer"] and row["positive"] and row["nonconstant"]:
                    accepted.append({"source": name, "phase": i, "inserted_bits": s, "target": row})
    report["negative_clock_control_tests"] = tested
    report["negative_clock_control_nonconstant"] = accepted
    print("negative_clock_control_tests", tested, "accepted_nonconstant", accepted)
    return report

"""Pay the last weighted scale row by an explicit deeper cutoff."""

from budget_paths import require
import importlib.util
from flint import fmpq
import scale_dissipation as p


def ceil_log4(n):
    power, result = (1, 0)
    while power < n:
        power *= 4
        result += 1
    return result


def cutoff(N):
    L = ceil_log4(N)
    J = L + ceil_log4(L + 1) + 2
    require(4 * J * N <= 4**J, "deep_scale: 4 * J * N <= 4 ** J")
    return J


def check(label, xs, starts, N, a=3, c=1, full=False):
    J = cutoff(N)
    row = p.run_source(
        label, xs, starts, [N], a, c, full, maxr=J - 1, verify_schur=True
    )[0]
    ws = [fmpq(r["w"]) for r in row["rows"]]
    require(len(ws) == J, "deep_scale: len(ws) == J")
    S = sum(ws, fmpq(0))
    moment = sum(
        (r * fmpq(row["rows"][r]["dissipation"]) for r in range(1, J)), fmpq(0)
    )
    terminal = J * ws[-1]
    require(
        S == moment + terminal and terminal <= 1,
        "deep_scale: S == moment + terminal and terminal <= 1",
    )
    tail = fmpq(4, 3) * N * fmpq(1, 4**J)
    require(S + tail <= moment + 1 + tail, "deep_scale: S + tail <= moment + 1 + tail")
    regularization = sum(
        (r * fmpq(row["rows"][r]["regularization"]) for r in range(1, J)), fmpq(0)
    )
    reopt = sum(
        (r * fmpq(row["rows"][r]["reoptimization"]) for r in range(1, J)), fmpq(0)
    )
    extension = sum(
        (r * fmpq(row["rows"][r]["extension"]) for r in range(1, J)), fmpq(0)
    )
    require(
        regularization + reopt + extension == moment,
        "deep_scale: regularization + reopt + extension == moment",
    )
    out = dict(
        source=label,
        N=N,
        J=J,
        full_history_certificate=full,
        forcing_failures=len(row["forcing_failures"]),
        sum=str(S),
        weighted_moment=str(moment),
        regularization=str(regularization),
        reoptimization=str(reopt),
        extension=str(extension),
        final_scale_boundary=str(terminal),
        scale_tail_upper=str(tail),
        infinite_sum_upper=str(S + tail),
    )
    return out


def run():
    for N in list(range(1, 257)) + [4**k + d for k in range(1, 31) for d in [-1, 0, 1]]:
        cutoff(N)
    rows = []
    for label, n, N, a, c in [
        ("cycle", 1, 128, 3, 1),
        ("source16", 16, 128, 3, 1),
        ("source27", 27, 128, 3, 1),
        ("glide_full_pd", 2081751768559, 511, 3, 1),
        ("powers", 2**128, 128, 3, 1),
        ("odd_completion", (4**64 - 1) // 3, 128, 3, 1),
        ("signed_cycle", 5, 128, 3, -1),
        ("quinary_cycle", 13, 32, 5, 1),
    ]:
        xs, starts = p.complete_case(n, N, a, c)
        rows.append(check(label, xs, starts, N, a, c, True))
    xs = [4 * (t + 5) ** 2 + 1 for t in range(130)]
    rows.append(check("quadratic_nonorbit", xs, set(range(130)), 128))
    xs = p.orbit(7, 130, 5, 1)
    rows.append(
        check("quinary7_prefix_no_H2_assertion", xs, set(range(130)), 128, 5, 1)
    )
    spec = importlib.util.spec_from_file_location(
        "deep_formal_controls", p.BASE / "evidence/util/source_mass_controls.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for family in ["L4901_k1", "L4901_k2", "L4902"]:
        bits = []
        j = 0
        while len(bits) < 130:
            bits += module.stage(j, family)["word"]
            j += 1
        xs = [2 - b for b in bits[:130]]
        starts = {t for t in range(129) if xs[t] == 1 or xs[t + 1] == 2}
        rows.append(check(family, xs, starts, 128))
    return rows

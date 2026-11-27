"""Exact coupled successor costs and complete regularization dissipation.

The spaces are closed under earlier scales as well as earlier cuts.  The
successor is applied to each original exponent even for non-orbit controls.
No independent phase averages or numerical quadrature are used.
"""

from budget_paths import BASE
from budget_paths import require
from collections import Counter
import importlib.util
from flint import ctx, fmpq, fmpq_mat
from phase_orbits import complete, orbit, full_pd, step
from retained_bank import current_features, independent_extension, matrix, solve
from grouped_filters import autocorrelation

ctx.threads = 1


def parity_counts(xs, ys, width):
    pieces = {k: Counter() for k in ["ee", "eo", "oe", "oo"]}
    N = len(xs)
    for h in range(-min(width, N - 1), min(width, N - 1) + 1):
        for i in range(max(0, -h), min(N, N - h)):
            j = i + h
            k = ("o" if xs[i] % 2 else "e") + ("o" if xs[j] % 2 else "e")
            pieces[k][h, ys[j] - ys[i]] += 1
    total = sum(pieces.values(), Counter())
    require(
        total == autocorrelation(ys, width),
        "scale_dissipation: total == autocorrelation(ys, width)",
    )
    return total


def padded(q, n):
    return fmpq_mat([[q[i, 0] if i < q.nrows() else 0] for i in range(n)])


def sq(G, v):
    return (v.transpose() * G * v)[0, 0]


def run_source(
    label,
    xs,
    starts,
    cuts,
    a=3,
    c=1,
    full_certificate=False,
    maxr=6,
    verify_schur=False,
):
    native = [[{(0, 0): 1}] for _ in range(maxr + 1)]
    out = []
    for N in cuts:
        original = xs[:N]
        successor = [step(x, a, c) for x in original]
        forcing_bad = [i for i in range(N) if xs[i + 1] != successor[i]]
        if full_certificate:
            require(not forcing_bad, "scale_dissipation: not forcing_bad")
        eps = 3 * (xs[0] + 1) * fmpq(3, 4) ** N
        closed = [{(0, 0): 1}]
        previous = None
        rows = []
        for r in range(maxr + 1):
            features, _, _ = current_features(original, starts, r)
            native[r] = independent_extension(native[r], features)
            closed = independent_extension(closed, native[r][1:])
            width = max((h for f in closed for h, d in f)) - min(
                (h for f in closed for h, d in f)
            )
            ac = parity_counts(original, successor, width)
            lam = fmpq(1, 4**r)
            G = matrix(closed, ac, lam)
            q, w = solve(G)
            if verify_schur:
                constant = 1 + lam * N
                require(G[0, 0] == constant, "scale_dissipation: G[0, 0] == constant")
                if len(closed) > 1:
                    H = fmpq_mat(
                        [
                            [G[i, j] for j in range(1, len(closed))]
                            for i in range(1, len(closed))
                        ]
                    )
                    b = fmpq_mat([[G[i, 0]] for i in range(1, len(closed))])
                    t = (b.transpose() * H.solve(b))[0, 0]
                else:
                    t = fmpq(0)
                require(0 <= t < constant, "scale_dissipation: 0 <= t < constant")
                require(
                    w == 1 - 1 / (constant - t),
                    "scale_dissipation: w == 1 - 1 / (constant - t)",
                )
                require(
                    lam * N / constant - w == t / (constant * (constant - t)),
                    "scale_dissipation: lam * N / constant - w == t / (constant * (constant - t))",
                )
            G0 = matrix(closed, ac, fmpq(0))
            C = (G - G0) / lam
            original_G = matrix(closed, autocorrelation(original, width), lam)
            _, v = solve(original_G)
            if not forcing_bad:
                require(
                    abs(v - w) <= min(fmpq(1), 2 * fmpq(1, 2**r) + 4 * lam),
                    "scale_dissipation: abs(v - w) <= min(fmpq(1), 2 * fmpq(1, 2 ** r) + 4 * lam)",
                )
            row = dict(r=r, dimension=len(closed), w=str(w), original=str(v))
            if previous is not None:
                prev_bank, prev_G, prev_q, prev_w = previous
                m = len(prev_bank)
                require(
                    closed[:m] == prev_bank,
                    "scale_dissipation: closed[:m] == prev_bank",
                )
                old_G = fmpq_mat([[G[i, j] for j in range(m)] for i in range(m)])
                qo, wo = solve(old_G)
                old_C = fmpq_mat([[C[i, j] for j in range(m)] for i in range(m)])
                regularization = 3 * lam * sq(old_C, prev_q)
                reopt = sq(old_G, prev_q - qo)
                gain = sq(G, padded(qo, len(closed)) - q)
                D = prev_w - w
                require(
                    D == regularization + reopt + gain,
                    "scale_dissipation: D == regularization + reopt + gain",
                )
                require(
                    regularization >= 0 and reopt >= 0 and (gain >= 0),
                    "scale_dissipation: regularization >= 0 and reopt >= 0 and (gain >= 0)",
                )
                require(wo - w == gain, "scale_dissipation: wo - w == gain")
                defect = w - fmpq(3, 4) * prev_w
                row.update(
                    dissipation=str(D),
                    regularization=str(regularization),
                    reoptimization=str(reopt),
                    extension=str(gain),
                    defect=str(defect),
                    scaled_positive_defect=str((1 << r) * max(defect, 0)),
                    P0=defect <= eps,
                    P1=defect <= eps + fmpq(1, 2**r),
                )
            rows.append(row)
            previous = ([dict(f) for f in closed], G, q, w)
        J = min(maxr + 1, (N - 1).bit_length() // 2 + 2)
        values = [fmpq(row["w"]) for row in rows[:J]]
        S = sum(values, fmpq(0))
        signed = sum((fmpq(row["defect"]) for row in rows[1:J]), fmpq(0))
        positive = sum((max(fmpq(row["defect"]), 0) for row in rows[1:J]), fmpq(0))
        moment = sum((r * fmpq(rows[r]["dissipation"]) for r in range(1, J)), fmpq(0))
        require(
            fmpq(1, 4) * S == values[0] + signed - fmpq(3, 4) * values[-1],
            "scale_dissipation: fmpq(1, 4) * S == values[0] + signed - fmpq(3, 4) * values[-1]",
        )
        require(
            S == J * values[-1] + moment,
            "scale_dissipation: S == J * values[-1] + moment",
        )
        require(
            S <= 4 * (values[0] + positive),
            "scale_dissipation: S <= 4 * (values[0] + positive)",
        )
        entry = dict(
            source=label,
            n=xs[0],
            a=a,
            c=c,
            N=N,
            full_history_certificate=full_certificate,
            cut_is_shallow_pd=N in starts,
            forcing_failures=forcing_bad,
            height_allowance=str(eps),
            J=J,
            sum=str(S),
            signed_defect_sum=str(signed),
            positive_defect_sum=str(positive),
            weighted_dissipation=str(moment),
            final_scale_boundary=str(J * values[-1]),
            rows=rows,
        )
        out.append(entry)
    return out


def complete_case(n, length, a=3, c=1):
    tail, K, p = complete(n, a, c)
    xs = orbit(n, max(length + 2, len(tail)), a, c)
    starts = full_pd(xs, K, p, 3 if c == -1 else 2)
    return (xs, starts)


def run():
    output = []
    cases = [
        ("cycle", 1, 3, 1),
        ("source16", 16, 3, 1),
        ("source27", 27, 3, 1),
        ("powers", 2**64, 3, 1),
        ("odd_completion", (4**32 - 1) // 3, 3, 1),
        ("glide", 2081751768559, 3, 1),
        ("signed_cycle", 5, 3, -1),
        ("quinary_cycle", 13, 5, 1),
    ]
    for label, n, a, c in cases:
        cuts = [8, 16, 32, 64, 128, 256] + (
            [512] if label in ["cycle", "glide"] else []
        )
        xs, starts = complete_case(n, max(cuts), a, c)
        output += run_source(label, xs, starts, cuts, a, c, True)
    cuts = [16, 64, 128, 256]
    xs = orbit(7, 258, 5, 1)
    output += run_source(
        "quinary7_prefix_no_H2_assertion", xs, set(range(258)), cuts, 5, 1
    )
    xs = [4 * (t + 5) ** 2 + 1 for t in range(258)]
    output += run_source("quadratic_nonorbit", xs, set(range(258)), cuts)
    path = BASE / "evidence/util/source_mass_controls.py"
    spec = importlib.util.spec_from_file_location("budget_formal_controls", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for label in ["L4901_k1", "L4901_k2", "L4902"]:
        bits = []
        j = 0
        while len(bits) < 258:
            bits += module.stage(j, label)["word"]
            j += 1
        xs = [2 - b for b in bits[:258]]
        starts = {t for t in range(257) if xs[t] == 1 or xs[t + 1] == 2}
        output += run_source(label, xs, starts, cuts)
    return output

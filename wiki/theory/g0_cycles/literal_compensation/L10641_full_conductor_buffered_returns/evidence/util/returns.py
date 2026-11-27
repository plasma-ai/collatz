"""Finite identities proving the two unbounded families and fixed returns."""

from exact import F, H, O, P, U, Z, at, comp, fixture, inv, lm, prefixes, ray, require, smooth, sub


def common(chart, theta):
    lp = lm(P)
    expected = tuple((1 - theta) * x + theta * y for x, y in zip((1, 0), inv(lp)))
    require(chart == expected and 0 < theta < 1, "convex P-inverse chart")
    require(all(smooth(x) for x in chart), "all chart denominators supported on 2,3")
    require(comp(chart, lp) == comp(lp, chart), "bare P intertwiner")
    require(at(chart, Z) == Z and chart[0] > 0, "positive chart fixing z")
    require(0 < comp(chart, lp)[0] < 1, "strict bare-P contraction")


def unbounded(record, buffered):
    chart, interior = tuple(map(F, record["T"])), tuple(map(F, record["S"]))
    entry = tuple(record["entry"] if buffered else record["Aword"])
    loop = tuple(record["loop"] if buffered else record["V"])
    exit_word = tuple(record["exit"] if buffered else record["Bword"])
    minimum, buffers = (6, 2) if buffered else (8, 1)
    common(chart, F(1529, 4608) if buffered else F(359, 384))
    require(comp(lm(entry), chart) == comp(interior, lm(U * 6)), "entry identity")
    require(comp(lm(loop), interior) == comp(interior, lm(U)), "unbounded loop identity")
    require(comp(lm(exit_word), interior) == comp(chart, lm(P * buffers)), "exit identity")
    require(loop == (2, 1), "increasing loop above one")
    require((len(entry + exit_word), sum(entry + exit_word)) == (12 + 10 * buffers, 18 + 16 * buffers), "all-length count identity")
    entry_gaps = [sub(comp(O, lm(U * minimum)), comp(f, chart)) for f in prefixes(entry)]
    require(all(ray(g) for g in entry_gaps), "every entry phase below source peak")
    require(entry_gaps == [tuple(map(F, row)) for row in record["entry_gaps"]], "entry certificate values")
    zmap = comp(lm(entry), chart)
    require(at(zmap, Z) > 1, "all loop inputs above one")
    nu = F(9, 8)
    endpoint = nu ** (6 - minimum)
    exit_gaps = []
    for s, t in prefixes(exit_word):
        slope = O[0] * nu**6 - s * zmap[0]
        constant = 5 * O[0] * nu**6 - s * (zmap[1] + 7)
        remainder = O[1] - 5 * O[0] + 7 * s - t
        require(ray((slope, constant)) and ray((slope, constant + endpoint * remainder)), "all-length exit endpoint inequalities")
        exit_gaps.append({"slope": str(slope), "constant": str(constant), "remainder": str(remainder)})
    require(exit_gaps == record["exit_gaps"], "exit certificate values")
    for row in record["fixtures"]:
        fixture(row, tuple(map(F, row["T"])) if buffered else chart)
    if not buffered:
        fixture(record["short_gap_counter"], chart, lower=False)
        fixture(record["short_gap_exceptional"], chart, lower=False)
    require(comp(chart, lm(P, 5)) != comp(lm(P, 5), chart), "multiplier-five intertwiner fails")


def fixed(record, buffered):
    rows = record["finite_certificates"] if buffered else [record]
    for row in rows:
        chart = tuple(map(F, row["T"]))
        j = row["j"] if buffered else 4
        target = tuple(row["target"] if buffered else row["Q"])
        theta = F(row["theta"]) if buffered else F(763, 768)
        buffers = 2 if buffered else 1
        source = U * j + P * buffers
        common(chart, theta)
        require((len(source), sum(source)) == (len(target), sum(target)), "fixed-return counts")
        require(comp(lm(target), chart) == comp(chart, lm(source)), "fixed-return identity")
        gaps = [sub(comp(O, lm(U * j)), comp(f, chart)) for f in prefixes(target)]
        require(all(ray(g) for g in gaps), "every fixed-return target phase")
        retained = row["gaps"] if buffered else row["E4_gaps"]
        require(gaps == [tuple(map(F, g)) for g in retained], "fixed-return certificate values")
    if buffered:
        require(len(rows) == 33, "retained positive certificates")
        for key, row in record["selected_finite"].items():
            require(int(key) == row["j"] and row in rows, "three selected fixed-j families")
    else:
        for row in record["fixtures"]:
            fixture(row, tuple(map(F, record["T"])))


def unit_bounds(record):
    require(lm(P) == (F(59049, 65536), F(148813, 65536)), "literal P map")
    require(lm(U) == (F(9, 8), F(5, 8)), "literal u map")
    require(H == 148813 + 5 * 6487, "shifted common carry")
    require(all(ray(sub(O, f), strict=False) for f in prefixes(P)), "O is the complete P maximum on the source ray")
    require(O in prefixes(P), "source peak is attained")
    fixed_points, slopes = [], []
    for j in range(1, 8):
        s, t = lm(U * j + P * (j + 1))
        require(0 < s < 1, "contracting short-run return")
        fixed_points.append(t / (1 - s))
        slopes.append(s)
    bound = at(lm(U * 7), max(fixed_points))
    retained = record["unit_mixed_short_bound"]
    require(list(map(str, fixed_points)) == retained["fixed_points"], "short-run fixed points")
    require(list(map(str, slopes)) == retained["slopes"], "short-run multipliers")
    require(str(bound) == retained["P_input_upper"] and bound < 3858, "uniform P-entry bound")
    require((-148813 * pow(59049, -1, 65536)) % 65536 == 56315, "ordinary P-entry residue")
    require(3858 < 56315 and lm(U * 8 + P * 9)[0] > 1, "unit contradiction and precise j=8 failure")
    s, t = lm(U + P * 2)
    require(str(at(lm(U), t / (1 - s))) == record["unit_one_run_bound"]["P_input_upper"], "one-run sharper bound")

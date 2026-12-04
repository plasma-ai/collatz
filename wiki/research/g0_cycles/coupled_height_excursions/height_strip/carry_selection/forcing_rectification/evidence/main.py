"""Exact rectification fixtures and finite controls; no open supplier is assumed."""
from fractions import Fraction
from itertools import product
import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.joint_sources import check_joint_sources
from util.cyclic_compatibility import check_cyclic_compatibility
from util.packet_repairs import check_packet_repairs
from util.factor_sources import check_factor_sources
from util.finite_correction import check_finite_correction
from util.seams import check_seam_witnesses
from util.seam_census import check_word_cells
from util.path_census import check_bounded_paths, check_pair_traces
from util.crossing_shift import check_crossings
from util.absolute_fold import check_folds
from util.carry_rounding import check_carry_rounding
from util.normal_form_quotients import check_normal_form_quotients
from util.normal_form_transport import check_normal_form_transport
from util.thirding_bounds import check_thirding_bounds
from util.finite_unit_bounds import check_finite_unit_bounds
from util.complete_bounds import (check_box_counterexample, check_envelopes,
                                  check_minimum_floor, check_seam_bounds,
                                  check_compiled_censuses)

from util.arithmetic import (
    band_values, compositions, digit_prefix, inverse_options, low,
    primitive_period, profile, require, rho, splice, target, valuation,
)

ASSETS = Path(__file__).resolve().parent / "assets" / "fixtures.json"


def unit_calibration():
    for t in (1, 3, 5):
        p = profile((2,) * (2 * t))
        v, N, R = target(p, [0] * t)
        require(v == [2] * t and N == p["D"] and all(z == 1 for z in R),
                "unit integral reconstruction of the fixed point")
        require(primitive_period(p["word"]) == 1 and p["a"] == 2 * t,
                "calibration has neither the primitive source nor strict rank premise")


def empty_cell(fixture):
    d, w = fixture["forcing"], fixture["word"]
    p = profile(w, d)
    t, a, D = p["t"], p["a"], p["D"]
    for key in ("t", "a", "D", "M"):
        require(p[key] == fixture[key], key)
    for key in ("S", "H", "alpha"):
        require(p[key][:t] == fixture[key], key)
    require(all(x.denominator == 1 and x > 0 and int(x) % 2 for x in p["x"]),
            "one ordinary positive changed-forcing cycle")
    require(primitive_period(w) == 2 * t and t % 2 == 1, "primitive odd-half source")
    require(len(set(p["H"])) > 1, "nonconstant absolute height")
    require(all(x.denominator == d for x in p["xu"]), "nonordinary rationalization")
    require(all(u.denominator == d for u in p["U"]), "missing ordinary U")
    require(gcd(d, D) == 1, "coprime half forcing")
    V = [(-1)**i * p["U"][i] for i in range(t + 1)]
    require(V[t] == V[0], "negative-multiplier periodic trace")
    for i in range(t):
        b = (-1)**i * p["s"][i] * ((1 << p["H"][i]) - 1)
        require((1 << p["alpha"][i]) * V[i + 1] == -3 * V[i] + b,
                "negative trace keeps signed variable forcing")
    count = 0
    for v in compositions(t, a):
        count += 1
        require(rho(v) % D != 0 and d * rho(v) % D != 0, "empty full half cell")
        q = [0]
        for i in range(t):
            q.append(q[-1] + v[i] - p["alpha"][i])
        require(q[-1] == q[0], "unrestricted height closure")
        q = [z - min(q) for z in q[:-1]]
        require(min(q) == 0 and max(q) <= a - t, "normalized height bound")
        vv, _, _ = target(p, q)
        require(vv == list(v), "every half word is parametrized")
    require(count == fixture["half_words"], "complete half-cell count")
    legal = boundary = 0
    for q in product(*(range(h + 1) for h in p["H"][:t])):
        if min(p["alpha"][i] + q[(i + 1) % t] - q[i] for i in range(t)) <= 0:
            continue
        legal += 1
        boundary += all(z in (0, h) for z, h in zip(q, p["H"]))
        _, N, R = target(p, q)
        require(N % D != 0, "strip remains nonordinary")
        W = [p["S"][i % t] - 2 * R[i] for i in range(t + 1)]
        for i in range(t):
            forcing = 1 + (1 << p["H"][i]) - (1 << (q[i] + 1))
            require((1 << p["alpha"][i]) * W[i + 1] == 3 * W[i] + forcing,
                    "rectified forcing and D-conductor equations")
            require(0 < R[i] < p["S"][i], "positive target within S")
    require((legal, boundary) == (fixture["strip_legal"], fixture["boundary_legal"]),
            "complete strip and boundary counts")
    for q, expected in zip(([0] * t, p["H"][:t]), fixture["corrections"]):
        _, _, R = target(p, q)
        P = [d * z for z in p["P"][:t + 1]]
        E = [R[i] - P[i] for i in range(t + 1)]
        delta = sum(p["c"][i] * ((1 << q[i]) - d * (1 << p["ell"][i]))
                    for i in range(t))
        charge = delta - (1 << a) * d * p["U"][0]
        require(D * E[0] == charge and E[0] == Fraction(expected), "full signed charge")
        require(E[t] == E[0] + d * p["U"][0], "twisted correction seam")
        for i in range(t):
            require((1 << p["alpha"][i]) * E[i + 1]
                    == 3 * E[i] + (1 << q[i]) - d * (1 << p["ell"][i]),
                    "all signed correction edges")
    for c in p["c"]:
        for q in range(a - t + 1):
            for jump in (1, 2):
                require(gcd(c * (1 << q) * ((1 << jump) - 1), D) == 1,
                        "isolated one/two-level edit changes D-residue")


def interior_target(fixture):
    d = fixture["forcing"]
    p = profile(fixture["word"], d)
    t, D = p["t"], p["D"]
    require((t, p["a"], D) == (7, 12, 1909), "interior cell")
    require(primitive_period(p["word"]) == 14, "primitive interior source")
    require(all(x.denominator == 1 and int(x) % 2 for x in p["x"]),
            "ordinary interior source")
    P, Q = [int(d * z) for z in p["P"][:t]], [int(d * z) for z in p["Q"][:t]]
    require(P == fixture["P"] and Q == fixture["Q"], "exact donors")
    hits = []
    for q in product(*(range(h + 1) for h in p["H"][:t])):
        if min(p["alpha"][i] + q[(i + 1) % t] - q[i] for i in range(t)) <= 0:
            continue
        v, N, R = target(p, q, d)
        if N % D == 0:
            hits.append((list(q), v, [int(z) for z in R[:-1]]))
    require(hits == [(fixture["q"], fixture["v"], fixture["R"])],
            "unique complete same-forcing strip target")
    q, R = fixture["q"], fixture["R"]
    require(primitive_period(fixture["v"]) == 7, "strict original primitive target rank")
    require(all(R[i] >> q[i] > 1 for i in range(t)), "positive target avoids 1")
    require(not ({R[i] >> q[i] for i in range(t)} & set(p["x"])),
            "target shares no source odd value")
    masks, nonliteral = [], []
    for i in range(t):
        width = max(P[i], Q[i], R[i]).bit_length() + 1
        agree = (~(P[i] ^ Q[i])) & ((1 << width) - 1)
        masks.append((R[i] ^ P[i]) & agree)
        seed = fixture["seeds"][i]
        require(seed in band_values(P[i], Q[i]), "correction starts at an actual donor band")
        require(seed + sum(fixture["corrections"][i]) == R[i], "signed powers repair row")
        require(all(abs(z) == low(abs(z)) for z in fixture["corrections"][i]),
                "each correction term is a signed power of two")
        require((q[i], R[i]) in inverse_options(R[(i + 1) % t], p["alpha"][i],
                                                p["H"][i], d), "inverse target edges")
        S = d * p["S"][i]
        T = S - R[i]
        f = d * (1 + (1 << p["H"][i]) - (1 << q[i]))
        Tn = d * p["S"][(i + 1) % t] - R[(i + 1) % t]
        require(T > 0 and T.denominator == 1 and f > 0, "positive discarded branch")
        require((1 << p["alpha"][i]) * Tn == 3 * T + f, "discarded forcing equation")
        if f != d * low(int(T)):
            nonliteral.append((i, int(T), f))
    require(masks == fixture["agreement_masks"] and all(masks), "agreement-bit failures")
    require(nonliteral == [(6, 29585, 15189)], "interior height changes discarded forcing")
    delta = d * sum(p["c"][i] * ((1 << q[i]) - (1 << p["ell"][i])) for i in range(t))
    charge = delta - (1 << p["a"]) * d * p["U"][0]
    require(charge == 1954816 == D * (R[0] - P[0]), "completed simultaneous charge")
    edits = []
    for i in range(t):
        qq = list(q)
        qq[i] += 1
        if qq[i] > p["H"][i] or min(
            p["alpha"][j] + qq[(j + 1) % t] - qq[j] for j in range(t)
        ) < 1:
            continue
        _, N, RR = target(p, qq, d)
        require(N % D != 0, "legal isolated edit destroys integrality")
        edits.append((i, RR[0]))
    require(edits == [(5, Fraction(317566, 23)), (6, Fraction(368318, 23))],
            "exact isolated edit witnesses")


def interfaces():
    checked = 0
    for P in range(1, 65):
        for Q in range(1, 65):
            if P == Q:
                continue
            for b in range(8):
                for c in range(8):
                    R = splice(P, Q, b)
                    require(R != splice(Q, P, c) or R in (P, Q), "opposite cut intersection")
                    checked += 1
    require(checked == 258048, "complete finite intersection domain")
    for d in (1, 59, 2741):
        for x in range(3, 24, 2):
            for y in range(x + 2, 26, 2):
                for h in range(-3, 4):
                    ell, r = max(-h, 0), max(h, 0)
                    P, Q = x << ell, y << r
                    ex, ey = valuation(3 * x + d), valuation(3 * y + d)
                    hn = h + ey - ex
                    alpha = ex + ell - max(-hn, 0)
                    require(alpha > 0, "normalized local splice exponent")
                    Pn = ((3 * x + d) >> ex) << max(-hn, 0)
                    Qn = ((3 * y + d) >> ey) << max(hn, 0)
                    for b in range(max(abs(h) + 1, alpha), max(P, Q).bit_length() + 2):
                        R = splice(P, Q, b)
                        numerator = 3 * R + d * low(R)
                        require(numerator % (1 << alpha) == 0, "ordinary splice edge")
                        CA = (3 * (P % (1 << b)) + d * (1 << ell)) >> b
                        CB = (3 * (Q % (1 << b)) + d * (1 << r)) >> b
                        require(numerator // (1 << alpha)
                                == splice(Pn, Qn, b - alpha) + (CB - CA) * (1 << (b - alpha)),
                                "full cut correction for unit and changed forcing")
    _, pc, ps = digit_prefix(Fraction(24), 3, 8)
    _, qc, qs = digit_prefix(Fraction(5), 0, 8)
    require(pc[4] == qc[4] == 1 and (ps[4], qs[4]) == (2, 1), "binary vs full carry")
    R = splice(24, 5, 4)
    require(R == 21 and (3 * R + 1) // 16 == 4 and splice(5, 1, 0) == 5,
            "equal binary carry counterexample")
    for H in range(12):
        for q in range(13):
            for r in range(13):
                if (1 << q) + (1 << r) == 1 + (1 << H):
                    require(sorted((q, r)) == [0, H], "two literal branches are boundary")


def control_cycles_and_carries(fixtures):
    for start, m, d in [(-1, 3, 1), (-5, 3, 1), (-17, 3, 1),
                        (5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)]:
        values, word, x = [], [], start
        while x not in values:
            require(len(values) < 100, "named control finite cycle")
            values.append(x)
            n = m * x + d
            e = valuation(n)
            word.append(e)
            x = n // (1 << e)
        require(x == start and min(word) > 0, "exact named control cycle")
        require(not (len(word) % 2 == 0 and sum(word) % 2 == 0),
                "no primitive even-even antecedent")
        if start > 0:
            for i, value in enumerate(values):
                require((0, value) in inverse_options(values[(i + 1) % len(values)],
                                                       word[i], 8, d, m),
                        "all positive control inverse edges")
        C, states = 0, []
        for k in range(abs(start).bit_length() + 8):
            f = d * int(k == 0)
            z = m * ((start >> k) & 1) + f + C
            require(z % 2 == ((m * start + d) >> k) & 1, "signed control digit")
            C = z // 2
            states.append(C)
        if start < 0:
            require(states[-1] == 2, "negative unit terminal state")
        elif d < 0:
            require(states[0] == 1 and states[-1] == 0, "minus forcing interface")
        else:
            require(states[0] == 3 and states[-1] == 0, "five multiplier interface")
            require(set(states) <= {0, 1, 2, 3, 4}, "five multiplier states")
    for fixture in fixtures:
        p = profile(fixture["word"], fixture["forcing"])
        all_states = set()
        for i, x in enumerate(p["x"]):
            q, d = p["ell"][i], fixture["forcing"]
            R = int(x) << q
            C = 0
            for k in range(max(R.bit_length(), q + d.bit_length()) + 8):
                z = 3 * ((R >> k) & 1) + (((d << q) >> k) & 1) + C
                require(z % 2 == ((3 * R + (d << q)) >> k) & 1, "changed forcing digit")
                C = z // 2
                all_states.add(C)
        require(max(all_states) == 3, "changed forcing adds state three")


def inverse_checks():
    for Z in range(1, 100):
        for alpha in range(1, 7):
            for H in range(7):
                options = inverse_options(Z, alpha, H)
                expected = [
                    (q, ((Z << alpha) - (1 << q)) // 3) for q in range(H + 1)
                    if q <= alpha + valuation(Z) - 1 and ((Z << alpha) - (1 << q)) % 3 == 0
                ]
                require(options == expected, "complete inverse criterion")
                for q, R in options:
                    if q + 2 <= min(H, alpha + valuation(Z) - 1):
                        require((q + 2, R - (1 << q)) in options, "unit inverse decrement")
                        require(R % 3 or (R - (1 << q)) % 3, "two options cannot both vanish mod3")
    require(inverse_options(5, 1, 3) == [(0, 3)], "single 3-divisible predecessor")
    require(inverse_options(5, 3, 4) == [(0, 13), (2, 12)], "unit repair example")
    require(inverse_options(5, 4, 4, -1) == [(0, 27), (2, 28)], "minus repair example")
    require(inverse_options(13, 5, 6, 1, 5) == [(0, 83), (4, 80)], "five repair example")


def prefix_checks(fixture):
    p = profile(fixture["word"], fixture["forcing"])
    d = p["xu"][0].denominator
    order, power = 1, 2 % d
    while power != 1:
        order += 1
        power = (2 * power) % d
    require(order == fixture["order"], "exact denominator binary order")
    for i, R in enumerate(p["P"]):
        bits, _, states = digit_prefix(R, p["ell"][i], 2 * order + 128)
        require(R.denominator == d and bits >> 128 != 0, "rational nonzero high tail")
        require(0 in states[128:], "zero interface does not terminate support")
    w, E = p["word"], sum(p["word"])
    for K in (8, 32, 128):
        x0 = p["xu"][0]
        modulus = 1 << (E + K)
        start = x0.numerator * pow(x0.denominator, -1, modulus) % modulus
        require(start > x0 and start % 2, "ordinary positive integer lift")
        values = [start]
        for exponent in w:
            n = 3 * values[-1] + 1
            require(valuation(n) == exponent, "one integer realizes the exact word")
            values.append(n >> exponent)
        defect = values[-1] - start
        require(defect < 0 and defect % (1 << K) == 0, "congruent seam is not closure")
        expected = -Fraction((1 << E) - 3**len(w), 1 << E) * (start - x0)
        require(defect == expected, "exact ordinary segment defect")
        for i, n in enumerate(values):
            x = p["xu"][i % len(w)]
            require((x.denominator * n - x.numerator) % (1 << K) == 0,
                    "all phases match the rational prefix")
        if K == 8:
            require([start, values[-1]] == fixture["prefix8"], "retained ordinary endpoints")


def graph_checks(fixture):
    p = profile(fixture["word"], fixture["forcing"])
    t = p["t"]
    S = p["S"][:t]
    require(all(s.denominator == 1 for s in S), "ordinary S graph domain")
    nodes = {(i, R) for i in range(t) for R in range(1, int(S[i]))
             if valuation(R) <= p["H"][i] and R % 3 and R >> valuation(R) > 1}
    successors, predecessors = {}, {node: [] for node in nodes}
    for i, R in sorted(nodes):
        numerator = 3 * R + low(R)
        if numerator % (1 << p["alpha"][i]):
            continue
        nxt = ((i + 1) % t, numerator >> p["alpha"][i])
        if nxt in nodes:
            successors[(i, R)] = nxt
            predecessors[nxt].append((i, R))
    require(len(nodes) == fixture["graph_nodes"], "complete graph nodes")
    require(len(successors) == fixture["graph_edges"], "complete graph edges")
    paths = []
    for start in sorted(nodes):
        path, seen, current = [start], {start}, start
        while current in successors:
            current = successors[current]
            require(current not in seen, "no directed cycle of any length")
            path.append(current)
            seen.add(current)
        paths.append(path)
    longest = max(paths, key=len)
    require([list(z) for z in longest] == fixture["longest_path"], "longest graph path")
    require(sum(not v for v in predecessors.values()) == fixture["inverse_dead_ends"],
            "complete inverse dead ends")


def boundary_lift(p):
    t = p["t"]
    sigma = [p["s"][i] * (1 if p["U"][i] > 0 else -1) for i in range(t)]
    q = [p["H"][i] * (sigma[i] < 0) for i in range(t)]
    target(p, q)
    Uhat = [Fraction(1 << p["A"][k], 3**k) * p["U"][k] for k in range(t + 1)]
    phi, i = Uhat[0], 0
    while i < t:
        if sigma[i] * p["s"][i] == -1:
            start = i
            while i < t and sigma[i] * p["s"][i] == -1:
                i += 1
            phi += Uhat[i] - Uhat[start]
        else:
            i += 1
    return q, phi


def switch_and_size_checks(data):
    p = profile(data["word"])
    t, a = p["t"], p["a"]
    require(p["U"][:t] == data["U"] and p["S"][0].denominator > 1, "ordinary-U relaxation")
    q, phi = boundary_lift(p)
    require(q == data["q"] and phi == Fraction(data["Phi"]), "exact switch-point sum")
    require(3**t * phi == data["integer_lift"], "correct integer lift")
    bad = Fraction(3**t, 1 << a) * phi
    require(bad == Fraction(data["noninteger_lift"]) and bad.denominator > 1,
            "proposed dyadically divided lift is not an integer")
    half1 = (1, 2) + (1,) * 18 + (13,)
    half2 = (2, 1) + (1,) * 18 + (13,)
    p = profile(half1 + half2)
    require((p["t"], p["a"], max(p["H"])) == (21, 34, 1), "size counterexample dimensions")
    maximum = max(map(abs, p["U"]))
    require(maximum == Fraction(6347497291776, 27640222387) and maximum > 7,
            "claimed rational-profile U bound fails")
    safe = Fraction(((1 << max(p["H"])) - 1) * (1 << (p["a"] - p["t"]))
                    * (3**p["t"] - (1 << p["t"])), p["M"])
    require(maximum <= safe, "safe geometric cyclic bound")


def switch_identity_checks(fixtures):
    for fixture in fixtures:
        p = profile(fixture["word"])
        t, D = p["t"], p["D"]
        for sigma in product((-1, 1), repeat=t):
            q = [p["H"][i] * (sigma[i] < 0) for i in range(t)]
            if min(p["alpha"][i] + q[(i + 1) % t] - q[i] for i in range(t)) < 1:
                continue
            _, N, _ = target(p, q)
            Uhat = [Fraction(1 << p["A"][k], 3**k) * p["U"][k] for k in range(t + 1)]
            phi, i = Uhat[0], 0
            while i < t:
                if sigma[i] * p["s"][i] == -1:
                    start = i
                    while i < t and sigma[i] * p["s"][i] == -1:
                        i += 1
                    phi += Uhat[i] - Uhat[start]
                else:
                    i += 1
            residue = -(1 << p["a"]) * phi.numerator * pow(phi.denominator, -1, D)
            require((N - residue) % D == 0, "every legal boundary switch identity")
            require((fixture["forcing"] * 3**t * phi).denominator == 1,
                    "ordinary scaled U has the correct integer lift")


def algebra_and_count_checks():
    p, a, aprime, t = 5, 5, 7, 3
    M = (1 << a) + 3**t
    Dprime = (1 << aprime) - 3**t
    require(pow(2, aprime - a, p) == p - 1, "old-prime sign twist")
    require(Dprime == 101 and Dprime % p == (-M) % p != 0, "twist loses old D prime")
    for word, X, Y, m, factor in [
        ((1, 1, 1, 2, 1, 4), 8, 3, 6, 2),
        ((1, 1, 1, 1, 1, 1, 2, 2, 2, 4), 16, 9, 3, 1),
    ]:
        pr = profile(word)
        D, M = pr["D"], pr["M"]
        require(X * X - m * Y * Y == factor * D, "real norm identity")
        require(X * X + m * Y * Y == factor * M, "imaginary norm identity")
        require(gcd(D, M) == gcd(D, 6) == 1, "comaximal conductor ideals")
        require(6 * pow(6, -1, D) % D == 1, "other generator is a D-unit")
        if len(word) == 10:
            require(rho(word) == 65065 and rho(word) % M == 195, "even-a calibration")
    t, a, d = 5, 8, 499
    D, M = (1 << a) - 3**t, (1 << a) + 3**t
    full = {w for w in compositions(2 * t, 2 * a) if d * rho(w) % (D * M) == 0}
    half = [v for v in compositions(t, a) if d * rho(v) % D == 0]
    require(len(full) == 410 and not half, "full count 410 and empty half cell")
    require(all(w[t:] + w[:t] in full for w in full), "half-swap preserves full cell")
    require(not any(w[t:] == w[:t] for w in full), "no half-swap fixed words")
    require(len(full) % 3 == len(full) % 4 == 2, "stronger count congruences fail")
    for w in full:
        pr = profile(w, d)
        require((d * pr["F"]) % D == 0 and (d * pr["S"][0]).denominator == 1,
                "S numerator character is trivial on each ordinary source")


def main():
    args = evidence_parser(__doc__, quick=True).parse_args()
    data = json.loads(ASSETS.read_text())
    joint = json.loads(ASSETS.with_name('joint_sources.json').read_text())
    checker = Checker()
    jobs = [("positive integral unit fixed-point calibration outside the source scope",
             unit_calibration)]
    for fixture in data["empty_cells"]:
        d = fixture["forcing"]
        jobs.extend([
            (f"forcing-{d} complete half cell, strip and signed charge",
             lambda f=fixture: empty_cell(f)),
            (f"denominator-{d} unit prefixes and ordinary nonclosed segments",
             lambda f=fixture: prefix_checks(f)),
            (f"denominator-{d} complete inverse relaxation",
             lambda f=fixture: graph_checks(f)),
        ])
    jobs.extend([
        ("forcing-5063 unique interior target and correction witnesses",
         lambda: interior_target(data["interior"])),
        ("one-cut intersections, complete interface and literal split", interfaces),
        ("named cycle controls and changed-forcing carry states",
         lambda: control_cycles_and_carries(data["empty_cells"])),
        ("complete inverse criteria in the declared finite domain", inverse_checks),
        ("corrected switch lift and rational size counterexample",
         lambda: switch_and_size_checks(data["ordinary_U"])),
        ("all legal boundary switch identities on both fixtures",
         lambda: switch_identity_checks(data["empty_cells"])),
        ("modulus, norm and complete count controls", algebra_and_count_checks),
    ])
    jobs.extend([
        ("joint source controls, complete mirror cells, crossings and nonzero switch charges",
         lambda: check_joint_sources(joint)),
        ("complete finite correction boxes, all carry columns and both rank decreases",
         lambda: check_finite_correction(joint)),
        ("midpoint, fixed-point and sum counterexamples; exact cylinder control witnesses",
         lambda: check_seam_witnesses(joint)),
        ("nine complete exponent-word seam cells, without an input-size cutoff",
         lambda: check_word_cells(joint)),
    ])
    jobs.extend([
        ("crossing reconstruction, exact cycle and crossing-word censuses, finite seam defect", check_crossings),
        ("absolute folds, every constant translation and all canonical cyclic corrections", check_folds),
        ("ordinary carry-rounding counterexamples, block labels, normalized flow and least edits", check_carry_rounding),
        ("universal-cut calibrations, germ controls, ternary seeds and complete good-edge repairs",
         lambda: check_normal_form_quotients(joint)),
        ("normal-form unit transport and reduced gcd classes on all seven source controls",
         lambda: check_normal_form_transport(joint)),
        ("stable thirding, complete strip minima, finite shadow failures and integer block amplitudes",
         lambda: check_thirding_bounds(joint)),
        ("unit defect family, narrow-quotient counterexample and bounded seams through coalescence",
         check_finite_unit_bounds),
    ])
    jobs.extend([
        ("complete ordinary box counterexample, all 12870 targets and finite upper carries", check_box_counterexample),
        ("extreme-word envelope maxima and all retained small target cells", lambda: check_envelopes(joint, data)),
        ("exact joint minimum bound and descent for all odd t through 401", check_minimum_floor),
        ("exact numerator maxima and complete seam starting-value bounds", check_seam_bounds),
        ("all-forcing calibrations, complete (17,27) seams and declared bounded slices", check_compiled_censuses),
    ])
    jobs.extend([
        ("full cyclic corrections, wrapped blocks and literal forcing failures", check_cyclic_compatibility),
        ("modular packet classes, positive paths and the complete bounded forcing cone", check_packet_repairs),
        ("complete one-factor matching in eight declared cells", check_factor_sources),
    ])
    if args.quick:
        print("QUICK: omitting the two explicitly bounded large paired-path censuses.")
    else:
        jobs.extend([
            ("five paired-path cells with both odd inputs at most 1000001",
             lambda: check_bounded_paths(joint)),
            ("1500000 complete paired traces from the declared finite input domain",
             check_pair_traces),
        ])
    for label, job in jobs:
        try:
            job()
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())

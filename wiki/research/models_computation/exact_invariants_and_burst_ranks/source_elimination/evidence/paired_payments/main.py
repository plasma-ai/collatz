"""Recompute guarded paired payments, finite source exclusions, and controls.

The full run is the default and only mode. All mathematical failures use
explicit raises, including literal parity failures, so -O changes no checks.
"""

from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import sys

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser

from util.arithmetic import (
    affine,
    check_canonical_rank,
    controlled_replay,
    native_residue,
    original,
    replay,
    require,
    rho,
    vp,
)
from util.incoming import one_even_run, two_even_runs


HERE = Path(__file__).resolve().parent


def block_algebra(data):
    require(data["schema"] == 1, "unsupported fixture schema")
    require(data["initial_upper_word"] == "EOEEEO", "initial word fixture")
    require(affine(data["initial_upper_word"]) == (9, 38, 64), "initial affine map")
    require(native_residue(data["initial_upper_word"]) == (10, 64),
            "initial U=11 mod 64 guard")
    require(len(data["blocks"]) == 2, "both paired blocks are required")
    for bit, block in enumerate(data["blocks"]):
        driver, upper = block["driver"], block["upper"]
        a, b, N = affine(driver)
        r = block["m_residue"]
        k = block["k"]
        require((a, b, N) == (4782969, block["return_carry"], 4194304),
                f"driver affine return {bit}")
        require(affine(upper) == (a, 3 * b + a - N, N),
                f"upper paired affine return {bit}")
        require(native_residue(driver) == (r, N), f"driver native cylinder {bit}")
        require(native_residue(upper) == ((3 * r - 1) % N, N),
                f"upper native cylinder {bit}")
        require(k == (10 if bit == 0 else 9), "fixed initial odd reserve")
        require(vp(r + 1) == k + 2, "residue has the required exact reserve")
        require(N % (4 * 2**(k + 2)) == 0, "guard is stable on the full cylinder")
        require(3**k * ((r + 1) // 2**(k + 2)) % 4 == 3,
                "early source parity guard on the cylinder")


def early_general(data):
    rows = data["early"]["general_fixtures"]
    require([row["k"] for row in rows] == [0, 1, 9, 10, 20],
            "general early-clause fixture coverage")
    for row in rows:
        k, u = row["k"], row["u"]
        require(k >= 0 and u > 0 and u % 2 == 1 and 3**k * u % 4 == 3,
                "general early-clause guard")
        m = 2**(k + 2) * u - 1
        x = 2**k * u - 1
        meeting = (3**(k + 1) * u - 1) // 4
        require((m, x, meeting) == (row["m"], row["x"], row["meeting"]),
                "general early-clause constants")
        require(0 < x < m, "general source smaller than parameter m")
        upper = "EE" + "O" * k + "EE"
        incoming = "O" * k + "EO"
        require(replay(3 * m - 1, upper)[-1] == meeting, "general upper merger")
        require(replay(x, incoming)[-1] == meeting, "general incoming merger")
        a, b, D = affine(upper)
        c, d, F = affine(incoming)
        require((Fraction(a * 3 * 2**(k + 2), D), Fraction(b - 4 * a, D))
                == (Fraction(3**(k + 1), 4), Fraction(-1, 4)),
                "upper affine coefficients in the free unit u")
        require((Fraction(c * 2**k, F), Fraction(d - c, F))
                == (Fraction(3**(k + 1), 4), Fraction(-1, 4)),
                "incoming affine coefficients in the free unit u")


def early_originals(data):
    rows = data["early"]["original_fixtures"]
    require({(row["bit"], row["i"]) for row in rows}
            == {(bit, i) for bit in (0, 1) for i in (3, 10, 11)},
            "both early-clause payment boundaries are retained")
    for row in rows:
        bit, i, w = row["bit"], row["i"], row["w"]
        R, U = original(i, w)
        block = data["blocks"][bit]
        r, k = block["m_residue"], block["k"]
        require((R, U) == (row["R"], row["U"]), "original coordinates")
        modulus = 2**28
        guard = (64 * r - 31) * pow(3**(i + 1), -1, modulus) % modulus
        require(w % modulus == guard, "complete original-unit binary guard")
        require(U % 64 == 11 and (3 * U + 31) % 64 == 0, "initial overlap guard")
        m = (3 * U + 31) // 64
        require(m == row["m"] and m % 2**22 == r, "guarded paired parameter")
        require(vp(m + 1) == k + 2, "source reserve remains exact")
        u = (m + 1) // 2**(k + 2)
        require(u % 2 == 1 and 3**k * u % 4 == 3, "source literal guard")
        x, Q = (m - 3) // 4, (m + 1) // 4
        require((x, Q) == (row["x"], row["Q"]), "source and canonical rank")
        check_canonical_rank(Q)
        require(x == Q - 1 and rho(x) == Q, "source has the stated native head")
        trace = replay(U - 1, data["initial_upper_word"] + block["upper"])
        require(trace[6] == 3 * m - 1, "initial overlap literal endpoint")
        meeting = replay(x, "O" * k + "EO")[-1]
        clock = k + 10
        require(clock == row["clock"] and trace[clock] == meeting == row["meeting"],
                "early meeting on the same original trajectory")
        next_m = replay(m, block["driver"])[-1]
        require(trace[-1] == 3 * next_m - 1, "literal paired return")
        require(256 * Q == 3**(i + 1) * w + 95, "early original-rank price")
        coefficient = 256 * 2**i - 3**(i + 1)
        require((Q < R) == (coefficient * w > 95) == row["pays"],
                "early strict payment criterion")
        require(row["pays"] == (i <= 10), "early boundary fixture classification")


def fixed_rank_cutoffs(data):
    early = data["early"]["coefficient_table"]
    require([row["i"] for row in early] == list(range(3, 12)),
            "early cutoff table must be complete")
    for row in early:
        i = row["i"]
        C = 256 * 2**i - 3**(i + 1)
        require(C == row["coefficient"], "early exact coefficient")
        require(C > 95 if i <= 10 else C < 0, "early unit margin or negative base")
    # Coefficients in the independent formal variables X=2^i,Y=3^i.
    require((2 * 256, 2 * (-3) - 3) == (256 * 2, -3 * 3),
            "C_(i+1)=2*C_i-3^(i+1), so negativity persists")
    fixed = data["later_fixed"]["coefficient_table"]
    threshold = data["later_fixed"]["shifted_carry"] // 3
    require([row["i"] for row in fixed] == list(range(3, 15)),
            "later cutoff table must be complete")
    for row in fixed:
        i = row["i"]
        C = 2**(i + 35) - 3**(i + 17)
        require(C == row["coefficient"], "later exact coefficient")
        require(C > threshold if i <= 13 else C < 0,
                "later unit margin or negative base")
    require((2 * 2**35, 2 * (-3**17) - 3**17) == (2**36, -3**18),
            "D_(i+1)=2*D_i-3^(i+17), so negativity persists")


def later_fixed(data):
    fixed = data["later_fixed"]
    word = fixed["word"]
    a, b, D = affine(word)
    B = b - a + D
    require(len(word) == 36 and word.count("O") == 18, "later word counts")
    require([a, b, D] == fixed["affine"] == [387420489, 16795251878, 68719476736],
            "later affine constants")
    require(B == fixed["shifted_carry"] == 85127308125 and vp(B, 3) == 1,
            "later exact ternary carry reserve")
    guard = (1 - b * pow(a, -1, D)) % D
    require(guard == fixed["U_residue"] == 66266770059, "later U cylinder")
    require(native_residue(word) == ((guard - 1) % D, D),
            "later guard independently constructed from physical parity")
    require([row["i"] for row in fixed["fixtures"]] == [3, 11, 13, 14],
            "later boundary fixture coverage")
    for row in fixed["fixtures"]:
        i, w = row["i"], row["w"]
        R, U = original(i, w)
        require((R, U) == (row["R"], row["U"]), "later original coordinates")
        require(w % D == guard * pow(3**i, -1, D) % D, "later complete unit guard")
        z = replay(U - 1, word)[-1]
        require(z == row["meeting"], "later literal target fixture")
        require(D * (z + 1) == 3**(i + 18) * w + B,
                "later shifted endpoint identity")
        require(vp(z + 1, 3) == 1, "later terminal reserve is exactly one")
        Q = 2 * (z + 1) // 3
        require(Q == row["Q"], "later canonical rank fixture")
        check_canonical_rank(Q)
        require(replay(Q - 1, "O")[-1] == z, "later literal incoming source")
        require(Q * 2**35 == 3**(i + 17) * w + B // 3, "later original-rank price")
        C = 2**(i + 35) - 3**(i + 17)
        require((Q < R) == (C * w > B // 3) == row["pays"] == (i <= 13),
                "later strict payment criterion")
    hard = next(row for row in fixed["fixtures"] if row["i"] == 11)
    exclusion = data["finite_exclusion"]
    require((hard["i"], hard["w"], hard["R"])
            == (exclusion["i"], exclusion["w"], exclusion["R"]),
            "later payment retains the negative fixture's unchanged original")
    require(word[:28] == exclusion["word"] and hard["Q"] < hard["R"],
            "clock-36 payment extends the excluded clocks 0 through 28")


def variable_tail(data):
    variable = data["variable_tail"]
    prefix = variable["prefix"]
    a, b, D0 = affine(prefix)
    C0 = b - a
    require(prefix == data["later_fixed"]["word"][:-4], "variable-tail prefix")
    require((len(prefix), a, b, D0, C0)
            == (32, 387420489, 16795251878, 2**32, 16407831389),
            "variable-tail affine constants")
    require(C0 == variable["C0"] and C0 % 3 == 2, "even-tail donor residue")
    term_bounds = (
        Fraction(3**17, 2**31) * Fraction(3, 4)**3,
        Fraction(C0, 3 * 2**37),
        Fraction(2, 3 * 2**3),
    )
    bound = sum(term_bounds)
    require(bound == Fraction(*variable["ratio_bound"]), "retained exact ratio bound")
    require(bound < Fraction(1, 6), "uniform variable-tail strict price bound")
    require({(row["i"], row["f"]) for row in variable["fixtures"]}
            == {(3, 4), (5, 6), (11, 12), (14, 14), (14, 16)},
            "variable-tail guard and normalization fixture coverage")
    normalized = 0
    for row in variable["fixtures"]:
        i, f, w = row["i"], row["f"], row["w"]
        R, U = original(i, w)
        require(f >= i and f % 2 == 0, "complete variable-tail length guard")
        require((R, U) == (row["R"], row["U"]), "variable original coordinates")
        word = prefix + "E" * f
        D = 2**(32 + f)
        require(affine(word) == (a, b, D), "even tail leaves the numerator unchanged")
        U_residue = (1 - b * pow(a, -1, D)) % D
        w_residue = U_residue * pow(3**i, -1, D) % D
        require(native_residue(word) == ((U_residue - 1) % D, D),
                "variable complete physical parity guard")
        require(w % D == w_residue, "variable original-unit guard")
        require(w_residue % 2 == 1, "variable cylinder has positive odd representatives")
        unit = w_residue if w_residue % 3 else w_residue + D
        require(unit > 0 and gcd(unit, 6) == 1 and unit % D == w_residue,
                "a positive original unit exists on the complete guard")
        z = replay(U - 1, word)[-1]
        require(z == row["meeting"], "variable literal meeting fixture")
        require(D * z == 3**(i + 18) * w + C0, "variable endpoint formula")
        require(D % 3 == 1 and z % 3 == 2, "even-tail incoming odd guard")
        H = 2 * (z + 1) // 3
        require(H == row["raw_rank"] and replay(H - 1, "O")[-1] == z,
                "variable raw source and literal merger")
        t = vp(H, 3)
        Q = 2**t * (H // 3**t)
        require(t == row["normalization_reserve"], "canonical normalization reserve")
        require(Q == row["canonical_rank"] == rho(H - 1), "canonical variable source")
        check_canonical_rank(Q)
        require(replay(Q - 1, "O" * (t + 1))[-1] == z,
                "normalization preserves a native incoming word")
        terms = (
            Fraction(3**(i + 17), 2**(i + 31 + f)),
            Fraction(C0, 3 * 2**(i + 31 + f) * w),
            Fraction(2, 3 * 2**i * w),
        )
        require(Fraction(H, R) == sum(terms), "variable exact original-rank ratio")
        require(all(term <= cap for term, cap in zip(terms, term_bounds)),
                "each variable-price term satisfies its uniform bound")
        require(Q <= H and Fraction(H, R) <= bound and 6 * Q < R,
                "variable canonical source pays strictly below R/6")
        normalized += t > 0
    require(normalized >= 1, "a nontrivial native normalization must be tested")


def finite_exclusions(data):
    fixture = data["finite_exclusion"]
    i, w = fixture["i"], fixture["w"]
    R, U = original(i, w)
    require((i, w, R, U) == (11, 241274545, fixture["R"], fixture["U"]),
            "fixed exclusion original")
    require((3 * U + 31) // 64 == fixture["m"] == 2003487272959,
            "fixed exclusion parameter")
    require(fixture["word"] == data["initial_upper_word"] + data["blocks"][0]["upper"],
            "fixed exclusion original word")
    trace = replay(U - 1, fixture["word"])
    require(trace == fixture["meetings"] and fixture["clocks"] == [0, 28]
            and len(trace) == 29, "exact original clocks and retained meeting fixtures")
    zero_count = one_count = two_count = branches = 0
    max_e_one = max_e_two = max_f_two = 0
    for clock, y in enumerate(trace):
        s = vp(y + 1, 3)
        Q = 2**s * ((y + 1) // 3**s)
        if Q % 2 == 0:
            check_canonical_rank(Q)
            require(replay(Q - 1, "O" * s)[-1] == y, "pure odd native predecessor")
            require(Q >= R, f"pure odd payment at excluded clock {clock}")
            zero_count += 1
        one = one_even_run(y, R)
        require(not one["hits"], f"one-even-run payment at excluded clock {clock}")
        one_count += one["native_candidates"]
        max_e_one = max(max_e_one, *(cut["emax"] for cut in one["cutoffs"]))
        two = two_even_runs(y, R)
        require(not two["hits"], f"two-even-run payment at excluded clock {clock}")
        require(two["bounds"] == fixture["two_bounds"], "rank-derived two-run cutoffs")
        two_count += two["native_candidates"]
        branches += two["middle_branches"]
        max_e_two = max(max_e_two, two["maximum_e_cutoff"])
        max_f_two = max(max_f_two, two["maximum_f_cutoff"])
    require(zero_count == fixture["zero_even_candidates"], "pure odd candidate count")
    require(one_count == fixture["one_even_candidates"] == 930,
            "complete one-even-run native candidate count")
    require(two_count == fixture["two_even_candidates"] == 4705,
            "complete two-even-run native candidate count")
    require(branches == fixture["two_middle_branches"], "two-run middle branch count")
    require(max_e_one == fixture["one_maximum_e_cutoff"] == 22,
            "one-run maximum rank-derived cutoff")
    require(max_e_two == fixture["two_maximum_e_cutoff"] == 22
            and max_f_two == fixture["two_maximum_f_cutoff"] == 56,
            "two-run maximum rank-derived cutoffs")


def positive_search_controls(data):
    one = data["search_positive_controls"]["one"]
    R, U = original(one["i"], one["w"])
    require(R == one["R"], "positive one-run original")
    trace = replay(U - 1, data["initial_upper_word"] + data["blocks"][0]["upper"])
    y = trace[one["clock"]]
    require(y == one["meeting"], "positive one-run original clock")
    expected = {key: one[key] for key in ("Q", "s", "e", "t", "word")}
    require(expected in one_even_run(y, R)["hits"], "search recovers the known early payment")
    two = data["search_positive_controls"]["two"]
    expected = {key: two[key] for key in ("Q", "s", "e", "t", "f", "r", "word")}
    require(expected in two_even_runs(two["meeting"], two["R"])["hits"],
            "search recovers the known separated-even-run payment")


def order_controls(data):
    cycles = data["order"]["cycle_fixtures"]
    require([(row["j"], row["v"]) for row in cycles] == [(3, 1), (6, 11)],
            "order cycle fixtures")
    for row in cycles:
        j, v = row["j"], row["v"]
        require(j >= 3 and gcd(v, 6) == 1, "cycle original unit")
        Q = 2**j * v
        require(Q % 9 in (2, 8), "cycle canonical reset guard")
        S = (4 * Q - 2) // 3
        UQ, US = 3**j * v, 3 * S // 2
        require((Q, S, UQ, US) == (row["Q"], row["S"], row["U_Q"], row["U_S"]),
                "order cycle exact constants")
        check_canonical_rank(Q)
        check_canonical_rank(S)
        require(vp(S) == 1 and Q < S and US < UQ, "opposite strict rank and endpoint orders")
        require(replay(S - 1, "OE")[-1] == Q - 1, "rank-decreasing cycle merger")
        require(replay(Q - 1, "O" * j)[-1] == UQ - 1,
                "first literal path for endpoint-decreasing cycle merger")
        require(replay(S - 1, "OE" + "O" * j)[-1] == UQ - 1,
                "second literal path for endpoint-decreasing cycle merger")
    lower, upper = data["order"]["incompatible_weight_pair"]
    require(lower["i"] == upper["i"] == 6, "weight contradiction reserve")
    R, U = original(lower["i"], lower["w"])
    Q = (U + 1) // 2
    v = Q // 2
    require((R, U, Q, v) == (704, 8019, 4010, 2005), "endpoint-decrease edge constants")
    require((R, U, Q, v) == (lower["R"], lower["U"], lower["Q"], lower["v"]),
            "retained endpoint-decrease edge")
    require(vp(Q) == 1 and Q % 3 and 3 * v == lower["new_U"] < U,
            "canonical endpoint-decrease edge")
    require(replay(R - 1, "O" * 6 + "E")[-1] == Q - 1,
            "literal endpoint-decrease edge")
    low_bound = Fraction(v, lower["w"])
    require(low_bound == Fraction(lower["lower_Hi_over_H1"]), "lower positive-weight constraint")
    w, v = upper["w"], upper["v"]
    require(gcd(w, 6) == gcd(v, 6) == 1 and w == 2**7 * v - 1,
            "rank-decrease edge unit guard")
    R, Q = 2 * w, 2**6 * v
    z = replay(R - 1, "OEE")[-1]
    require((R, Q, z) == (254, 64, 95) == (upper["R"], upper["Q"], upper["meeting"]),
            "retained rank-decrease edge")
    require(replay(Q - 1, "O")[-1] == z and rho(z) == Q < R,
            "canonical literal rank-decrease merger")
    require((3 * w, 3**6 * v) == (upper["old_U"], upper["new_U"]),
            "rank-decrease edge endpoint coordinates")
    high_bound = Fraction(w, v)
    require(high_bound == Fraction(upper["upper_Hi_over_H1"]), "upper positive-weight constraint")
    require(low_bound == Fraction(2005, 11) > high_bound == 127,
            "no positive H(6)/H(1) satisfies both native edge requirements")


def changed_map_controls(data):
    require(len(data["early"]["controls"]) == 3, "early named control coverage")
    for row in data["early"]["controls"]:
        a, b = row["multiplier"], row["sign"]
        upper = replay(32, "EEEE", a, b)[-1]
        incoming = replay(2, "EO", a, b)[-1]
        require((upper, incoming, upper == incoming)
                == (row["upper"], row["incoming"], row["meets"]),
                "early sign and multiplier control")
        require((upper == incoming) == ((a, b) == (3, 1)), "early coefficient specificity")
    fixture = next(row for row in data["later_fixed"]["fixtures"] if row["i"] == 11)
    require({(row["a"], row["b"]) for row in data["later_fixed"]["controls"]}
            == {(3, -1), (5, 1)}, "later named control coverage")
    for row in data["later_fixed"]["controls"]:
        result = controlled_replay(fixture["U"] - 1, data["later_fixed"]["word"], row["a"], row["b"])
        require(not result["native"] and result["valid_prefix"] == row["valid_prefix"]
                and result["states"][-1] == row["failure_state"],
                "later changed-map native guard failure")
    for row in data["order"]["controls"]:
        left = controlled_replay(253, "OEE", row["a"], row["b"])
        right = controlled_replay(63, "O", row["a"], row["b"])
        require({"native": left["native"], "states": left["states"]} == row["left"]
                and {"native": right["native"], "states": right["states"]} == row["right"],
                "retained order changed-map paths")
        require(not left["native"] or not right["native"]
                or left["states"][-1] != right["states"][-1],
                "changed-map quarter merger must fail")
        require(not controlled_replay(9, "OE", row["a"], row["b"])["native"],
                "changed-map order-cycle word must fail its parity guard")


def explicit_failure_control(_data):
    try:
        require(False, "intentional failure control")
    except ValueError as error:
        require(str(error) == "intentional failure control", "unexpected failure control")
    else:
        raise ValueError("explicit failure guard was disabled")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        data = json.loads((HERE / "assets" / "fixtures.json").read_text())
    except (OSError, ValueError) as error:
        checker.check("load exact retained fixtures", False, str(error))
        return checker.finish()
    checks = (
        ("paired words, affine returns, and complete parity cylinders", block_algebra),
        ("general early source identity: five literal fixtures", early_general),
        ("same-original early payments: both blocks at reserves 3, 10, 11", early_originals),
        ("exact fixed-clause rank cutoffs and negativity recurrences", fixed_rank_cutoffs),
        ("later fixed clause: reserves 3, 11, 13, 14; unchanged original", later_fixed),
        ("variable even tail: exact uniform bound below R/6 and native normalization", variable_tail),
        ("clocks 0..28: 930 one-run and 4705 two-run native candidates; no payment", finite_exclusions),
        ("one- and two-even-run searches recover known positive payments", positive_search_controls),
        ("opposite-order cycles and incompatible positive reserve weights", order_controls),
        ("3x-1 and 5x+1 literal sign, multiplier, and order controls", changed_map_controls),
        ("explicit failure checks remain active under Python optimization", explicit_failure_control),
    )
    for name, check in checks:
        try:
            check(data)
        except (ArithmeticError, KeyError, TypeError, ValueError) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())

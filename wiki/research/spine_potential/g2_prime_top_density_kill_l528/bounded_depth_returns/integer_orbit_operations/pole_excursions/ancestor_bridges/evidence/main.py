# evidence: full
"""Replay L8390-L8394 and the declared finite bridge first tests.

Inputs: owned assets/{fixtures,cycles,positive_rows,shadow}.json; the declared
sibling witness_charges/evidence/util/arithmetic.py and its declared
complete_excursions/evidence/assets/words.json dependency. Arithmetic is exact
integer/Fraction throughout. Default and only mode checks all seven originals,
full ordinary depths, all displayed G2 floors on the 17346-bit source,
the 10000-state inverse-family comparison, complete primitive centers and
the two bounded inverse strips. Expected runtime: several minutes, <4 GiB.
No infinite realization, unrestricted bridge, or L528 solution is checked.
Run: uv run --no-sync python <this repository-relative path>.
"""

from fractions import Fraction as F
from math import gcd

from util.exact import (
    CHECKER,
    W,
    burst,
    candidates,
    coefficients,
    data,
    entrance,
    envelopes,
    exhaustive,
    load,
    macro,
    need,
    replay_fixture,
    run,
    v2,
    v3,
    whole,
)

from tools import evidence_parser


def cycle_checks(rows, macros):
    centers = []
    for row, (iw, ow) in zip(rows, macros, strict=True):
        ll, oo, ci = data(iw)
        _, output_weight, co = data(ow)
        need((ll, oo) == (row["L"], row["O"]), "retained macro counts")
        need(
            output_weight == oo and coefficients(iw, ow, -203, -203) == (0, 0),
            "closed paired affine identity",
        )
        di, do = envelopes(3 * iw)[:ll], envelopes(3 * ow)[:ll]
        need(
            di == envelopes(4 * iw)[:ll] and do == envelopes(4 * ow)[:ll],
            "periodic envelope stability",
        )
        need(
            (di[0], do[0], min(do)) == (3, row["Dm"], row["min_Dm"]), "periodic depths"
        )
        z, zo = F(-ci, 3**oo - 2**ll), F(-co, 3**oo - 2**ll)
        need(z < 0 and zo < 0 and z == 206 * zo + 3, "negative periodic centers")
        centers.append(z)
    need(2**2348 < 3**1482 < 2**2349, "closed return gain between 213 and 214")
    ai, ao = macros[0]
    bi, bo = macros[1]
    la, oa, ca = data(ai)
    lb, ob, cb = data(bi)
    need(
        v2((3**oa - 2**la) * cb - (3**ob - 2**lb) * ca) == 121,
        "cross-word determinant valuation",
    )
    for q, sign in ((3, -1), (5, 1)):
        need(
            coefficients(ai + bi, ao + bo, -203, -203, q, sign) != (0, 0),
            "unchanged cousin closed-word failure",
        )
    return centers


def pull(word, center):
    ll, oo, cc = data(word)
    numerator = 2**ll * center.numerator - cc * center.denominator
    return F(numerator, 3**oo * center.denominator), v3(numerator)


def center_checks(macros, centers):
    ai, bi, ci = (pair[0] for pair in macros)
    b = F(3) - F(206, 2**31)
    need(
        [v3((z - b).numerator) - v3((z - b).denominator) for z in centers]
        == [701, 1401, 2800],
        "correct rational-center contact",
    )
    pre = entrance(808)[0]
    tests = [
        (ai, 1, 701, 99),
        (bi, 2, 1401, 225),
        (ai + bi, 2, 1401, 4),
        (pre + ai, 1, 701, 95),
        (pre + ai + bi, 2, 1401, 0),
    ]
    for word, j, expected_cancel, floor in tests:
        rho, cancel = pull(word, centers[j])
        precision = len(word) + len(macros[j][0])
        height = abs(rho.numerator) + rho.denominator
        need(
            rho < 0 and rho.denominator % 2 == 1 and cancel == expected_cancel,
            "complete primitive pullback",
        )
        need(
            2 ** (precision - floor - 1) < height < 2 ** (precision - floor),
            "exact primitive quality enclosure",
        )
    rho_a = pull(pre, centers[0])[0]
    rho_b = pull(pre + ai, centers[1])[0]
    qa, pa = rho_a.denominator, -rho_a.numerator
    qb, pb = rho_b.denominator, -rho_b.numerator
    need(v2(qa * pb - qb * pa) == 12730, "complete original bank determinant")
    return qb, pb


def endpoint_checks():
    for p, r, z, clearing, endpoint in (
        (-44, 7, 6, 9, -203),
        (-202, 25, 14, 31, -203),
        (-205, 14, 10, 20, -205),
        (-260, 27, 15, 31, -203),
    ):
        pole, shadow = p, ""
        for _ in range(r):
            shadow += str(pole % 2)
            pole = (3 * pole + 1) // 2 if pole % 2 else pole // 2
        need(pole == -1 and shadow.count("0") == z, "inherited negative shadow")
        for h in (20, 60, 200):
            iw, ow, e = burst(p, h)
            nn = len(ow) - h
            if h >= r:
                need((nn, e) == (clearing, endpoint), "fixed inherited clearing")
            q = pow(3**h, -1, 2**nn) if nn else 1
            y, x = 2**h * q - 1, p + 206 * 2**h * q
            xx, yy = run(x, iw), run(y, ow)
            b = F(e + 206) - F(206, 2**nn)
            need(xx == e + 206 * (yy + 1), "ordinary inherited endpoint")
            need(
                xx - b == F(206 * 3**h * q, 2**nn), "rational center, not terminal pole"
            )
            if h >= r and p in (-202, -205):
                need(
                    v3(xx - e) == (0 if p == -202 else 1),
                    "false pole-centered divisibility counterexample",
                )
        if p == -202:
            values = []
            for q, sign in ((3, 1), (3, -1), (5, 1)):
                _, _, carry = data(shadow, q, sign)
                _, _, odd_carry = data("1" * 11, q, sign)
                values.append(carry - q**11 * (202 - 2**14) - 2**14 * odd_carry)
            need(
                values == [0, 5733185508, 523522820500],
                "source-shortening cousin controls",
            )


def bridge_checks(rows, source):
    uword = W["U"]
    lu, ou, cu = data(uword)
    need(
        (lu, ou) == (11, 7) and F(-cu, 3**ou - 2**lu) == -17,
        "native eleven-step negative cycle",
    )
    native, phases = -17, []
    for bit in uword:
        phases.append(native)
        need(native % 2 == int(bit), "native cycle parity")
        native = (3 * native + 1) // 2 if native % 2 else native // 2
    need(
        native == -17
        and phases == [-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34],
        "complete allowed bridge phase list",
    )
    head = whole(0)[0]
    cut = len(W["B"]) + 65 * lu
    need(head[:cut] == W["B"] + 65 * uword, "fixed original padding prefix")
    hh = head[cut:] + burst(-208, 134)[0] + burst(-44, 200)[0]
    for p, h, endpoint in rows[0]["blocks"][:-1]:
        wi, _, e = burst(p, h)
        need(e == endpoint, "bridge short-head endpoint")
        hh += wi
    ll, oo, cc = data(hh)
    w = (F(-17 * 3**oo + cc, 2**ll) + 202) / 2**14 - 1
    owned = load("shadow.json")
    need(
        w
        == F(
            int(owned["shadow_numerator_hex"], 16),
            int(owned["shadow_denominator_hex"], 16),
        ),
        "retained exact dyadic shadow",
    )
    need(
        (ll, oo, w.denominator) == (2239, 1365, 2**2251)
        and w.numerator % 2 == 1
        and -1 < w < F(-1, 2),
        "bridge endpoint dimensions",
    )
    x = run(source, W["B"] + 1089 * uword)
    u = (F(3**oo * x + cc, 2**ll) + 202) / 2**14 - 1
    need(u.denominator == 1 and u > 0, "ordinary shortened source")
    contact = u - w
    need(
        contact == F(3**oo, 2 ** (ll + 14)) * (x + 17),
        "original ternary contact identity",
    )
    need(
        v3(contact.numerator) - v3(contact.denominator) == 9004,
        "actual original ternary contact",
    )
    need(136 * 3**1415 < abs(w.numerator), "every bridge has at least 1416 odd bits")
    lb, ob, cb = data(W["B"])
    eta = F(cb + 17 * 2**36, 3**23)
    need((lb, ob) == (36, 23) and 0 < eta < 2**20, "original size correction")
    previous = F(3**28, 2**126)
    for a in range(1416, 2252):
        j, r = divmod(1365 - a, 7)
        alpha = F(3 ** (23 + r), 2 ** (38 - 11 * j))
        need(
            alpha <= previous and alpha < F(1, 2**81),
            "complete original contraction bound",
        )
        previous = alpha
        for q in (127, 1089):
            k = q + j
            need(k >= 0 and 7 * q + 1365 >= a + 7 * k, "inverse ternary budget")
            need(23 + 7 * q + 1365 - a - 7 * k == 23 + r, "complete ternary exponent")
            need(
                36 + 11 * q + 2239 + 14 - 2251 - 11 * k == 38 - 11 * j,
                "complete binary exponent",
            )
    residuals = []
    for q, sign in ((3, 1), (3, -1), (5, 1)):
        length, a, c = data(uword, q, sign)
        residuals.append(-17 * q**a + c + 17 * 2**length)
    need(residuals == [0, -4726, -1266686], "padding cancellation cousin controls")
    greedy, inverse_word = w, ""
    for _ in range(4):
        residue = greedy.numerator * pow(greedy.denominator, -1, 3) % 3
        if residue == 0:
            break
        if residue == 2:
            greedy = (2 * greedy - 1) / 3
            inverse_word += "O"
        else:
            greedy *= 2
            inverse_word += "E"
    need(
        inverse_word == "OEO" and residue == 0 and greedy.denominator > 1,
        "greedy shadow inverse fails before reaching an integer cycle",
    )
    for bound, expected_depth, expected_peak in ((16, 13, 6), (256, 33, 33)):
        states, den, peak = {w.numerator}, w.denominator, 1
        for depth in range(1, 2252):
            den //= 2
            following = set()
            for a in states:
                if -bound * den <= a < 0:
                    following.add(a)
                if (a - den) % 3 == 0:
                    b = (a - den) // 3
                    if -bound * den <= b < 0:
                        following.add(b)
            states = following
            peak = max(peak, len(states))
            need(len(states) <= 50000, "bounded-strip exact search ceiling")
            if not states:
                break
        need(
            not states and (depth, peak) == (expected_depth, expected_peak),
            "declared strip contains no bridge",
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    rows = load("cycles.json")
    need(
        [(row["L"], row["O"], row["Dm"], row["min_Dm"]) for row in rows]
        == [(2135, 1482, 360, 100), (3906, 2862, 600, 194), (7697, 5613, 843, 261)],
        "complete three-macro domain",
    )
    macros = [macro(row) for row in rows]
    centers = cycle_checks(rows, macros)
    qb, pb = center_checks(macros, centers)
    endpoint_checks()
    for x in range(1, 10001):
        need(
            max(F(3**a, 2 ** (a + e)) for _, a, e in candidates(x)) == exhaustive(x, 2),
            "G2 formula versus exhaustive inverse tree",
        )
    exhaustive.cache_clear()
    positive = {row["r"]: row for row in load("positive_rows.json")}
    fixtures = load("fixtures.json")
    need(
        [(f["kind"], f["p"], f.get("r"), f["mod3"]) for f in fixtures]
        == [("AA", 808, None, False), ("AA", 888, None, True), ("AA", 1024, None, True)]
        + [("ABrA", 808, r, False) for r in (1, 2, 4, 8)],
        "complete seven-original domain",
    )
    need(set(positive) == {1, 2, 4, 8}, "complete positive-row domain")
    strong_source = None
    for f in fixtures:
        n, _, _ = replay_fixture(f, macros)
        if f["p"] == 1024:
            strong_source = n
        if f["kind"] == "ABrA":
            row = positive[f["r"]]
            mm = 12730 + 3906 * f["r"]
            modulus = 2**mm
            aa, bb = int(row["a_hex"], 16), int(row["b_hex"], 16)
            need(
                row["precision"] == mm and (qb * n + pb) % modulus == 0,
                "original saturated bank residue",
            )
            need(
                aa >= 0
                and bb >= 0
                and modulus <= aa * n + bb
                and (aa * n + bb) % modulus == 0,
                "literal positive bank row",
            )
            floor = {1: 9625, 2: 10269, 4: 14177, 8: 27558}[f["r"]]
            need(
                2 ** (mm - floor - 1) < aa + bb < 2 ** (mm - floor),
                "exact positive-row quality enclosure",
            )
        print(
            "Replayed",
            f["kind"],
            "padding",
            f["p"],
            "repetitions",
            f.get("r", 2),
            flush=True,
        )
    need(strong_source is not None, "strong source supplied")
    bridge_checks(rows, strong_source)
    for n in range(1, 128):
        qq = 2 ** (2 * n.bit_length() + 3)
        q, r = divmod(qq, n)
        need(qq <= n * (q + r) < qq + n * n, "nonnegative cone plateau")
        a = (qq - 1) // n
        a -= 1 - a % 2
        b = qq - a * n
        need(
            a > 0 and b > 0 and gcd(a, b) == 1 and qq <= n * (a + b) < qq + 2 * n * n,
            "primitive strict-cone plateau",
        )
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())

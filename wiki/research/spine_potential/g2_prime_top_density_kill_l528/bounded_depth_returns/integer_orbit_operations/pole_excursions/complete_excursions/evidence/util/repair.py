"""Test whole-future shielding and a proved positive-pole endpoint charge."""

import json
import sys
from fractions import Fraction as F

from .burst import burst, candidate
from .common import OUT, need, trace
from .pumping import coefficients, data, envelopes, minp, whole

sys.set_int_max_str_digits(0)
HERE = OUT


def full_fixture(ci, co, end):
    pre, _, _ = whole(0, 0)
    debt = minp(pre + ci)
    mu = F(2187, 2048)
    lo, hi = (0, 1)
    while debt * mu**hi < 1:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if debt * mu**mid < 1:
            lo = mid
        else:
            hi = mid
    p = hi
    iw, ow, _bs = whole(p, 0)
    t0 = len(iw)
    s0 = len(ow)
    iw += ci
    ow += co
    need(minp(iw) >= 1, "repair.full_fixture: minp(iw) >= 1")
    prev, _, _ = whole(p - 1, 0)
    need(minp(prev + ci) < 1, "repair.full_fixture: minp(prev + ci) < 1")
    guard = iw + str((end + 206) % 2)
    Lg, Og, Cg = data(guard)
    mod = 2**Lg
    residue = -Cg * pow(3**Og, -1, mod) % mod
    k = (6 - residue) * pow(mod, -1, 103) % 103
    n = residue + (k or 103) * mod
    xs, ox, dx = trace(n)
    need((xs[36] + 17) % 206 == 0, "repair.full_fixture: (xs[36] + 17) % 206 == 0")
    m = -17 + 9 * ((xs[36] + 17) // 206)
    ys, oy, dy = trace(m)
    need(0 < m < n, "repair.full_fixture: 0 < m < n")
    need(
        "".join(str(x % 2) for x in xs[: len(guard)]) == guard,
        "repair.full_fixture: ''.join((str(x % 2) for x in xs[:len(guard)])) == guard",
    )
    need(
        "".join(str(y % 2) for y in ys[: len(ow)]) == ow,
        "repair.full_fixture: ''.join((str(y % 2) for y in ys[:len(ow)])) == ow",
    )
    t1 = len(iw)
    s1 = len(ow)
    need(
        xs[t0] - 206 * (ys[s0] + 1) == -208,
        "repair.full_fixture: xs[t0] - 206 * (ys[s0] + 1) == -208",
    )
    need(
        xs[t1] - 206 * (ys[s1] + 1) == end,
        "repair.full_fixture: xs[t1] - 206 * (ys[s1] + 1) == end",
    )
    need(25 + oy[s1] - ox[t1] == 0, "repair.full_fixture: 25 + oy[s1] - ox[t1] == 0")
    original_L, original_O, original_C = data(iw)
    need(
        3**original_O * n + original_C == 2**original_L * xs[t1],
        "repair.full_fixture: 3 ** original_O * n + original_C == 2 ** original_L * xs[t1]",
    )
    need(
        3**original_O * n + original_C - end * 2**original_L
        == 206 * 2**original_L * (ys[s1] + 1),
        "repair.full_fixture: 3 ** original_O * n + original_C - end * 2 ** original_L == 206 * 2 ** original_L * (ys[s1] + 1)",
    )
    for t in (t0, t0 + 1776, t1):
        s = t - 36
        K = F((ys[s] + 1) * 2**s, 3 ** oy[s])
        need(K < F(n + 1, 10), "repair.full_fixture: K < F(n + 1, 10)")
    required103 = (3**Og * 6 + Cg) * pow(2, -Lg, 103) % 103
    required9 = Cg * pow(2, -Lg, 9) % 9
    cofactor = required103 + 103 * ((required9 - required103) * pow(103, -1, 9) % 9)
    if not cofactor:
        cofactor = 927
    need(
        cofactor % 3 and cofactor % 103 == required103 and (cofactor % 9 == required9),
        "repair.full_fixture: cofactor % 3 and cofactor % 103 == required103 and (cofactor % 9 == required9)",
    )
    _ax, _ao, ad = trace(cofactor)
    env = envelopes(guard)
    return {
        "p": p,
        "n": str(n),
        "m": str(m),
        "t0": t0,
        "s0": s0,
        "t1": t1,
        "s1": s1,
        "input_steps": len(xs) - 1,
        "output_steps": len(ys) - 1,
        "Dx_start": dx[t0],
        "Dx_end": dx[t1],
        "Dy_start": dy[s0],
        "Dy_end": dy[s1],
        "max_Dx_interval": max(dx[t0 : t1 + 1]),
        "min_Dy_first_charge": min(dy[s0 : s0 + 1776 + 1]),
        "completion_cofactor": cofactor,
        "cofactor_depth": ad[0],
        "parametric_Dx_start": env[t0],
        "parametric_Dx_end": env[t1],
        "parametric_max_Dx": max(env[t0 : t1 + 1]),
    }


def main():
    ci, co, cp, meta = candidate()
    rows = []
    for h in (246, 258, 259, 260, 300, 512, 1024):
        iw, ow, end, info = burst(0, -cp - 207, h)
        L, O, C = data(iw)
        need(
            O == h and coefficients(iw, ow, cp, end) == (0, 0),
            "repair.main: O == h and coefficients(iw, ow, cp, end) == (0, 0)",
        )
        need(
            (end + 206) * 2**L == cp * 3**h + 206 * 2**h + C,
            "repair.main: (end + 206) * 2 ** L == cp * 3 ** h + 206 * 2 ** h + C",
        )
        need(
            cp * 3**h < (end + 206) * 2**L,
            "repair.main: cp * 3 ** h < (end + 206) * 2 ** L",
        )
        ev = envelopes(co + ow)
        rows.append(
            dict(
                h=h,
                **{k: v for k, v in info.items() if k != "h"},
                length=L,
                end_pole=end,
                terminal_zero_root=end + 206,
                combined_expands=3 ** (meta["O"] + O) > 2 ** (meta["L"] + L),
                first_prefix_min_depth=min(ev[: len(co) + 1]),
            )
        )
    need(
        all(not row["combined_expands"] for row in rows),
        "all seven tested combined multipliers contract",
    )
    need(
        rows[0]["first_prefix_min_depth"] == 38
        and rows[1]["first_prefix_min_depth"] == 60,
        "whole preceding-charge overlap depths",
    )
    need(
        3 * 258 - 2 * 338 == 60 + 2 * ((60 - 1) // 3),
        "exact two-burst integer overlap threshold",
    )
    need(
        140 * 3 ** meta["O"] < 707 * 2 ** meta["L"],
        "repair.main: 140 * 3 ** meta['O'] < 707 * 2 ** meta['L']",
    )
    need(
        141 * 3 ** meta["O"] > 707 * 2 ** meta["L"],
        "repair.main: 141 * 3 ** meta['O'] > 707 * 2 ** meta['L']",
    )
    iw, ow, end, info = burst(0, -cp - 207, 258)
    need(
        end == -197 and len(iw) == 509 and (iw.count("1") == 258),
        "repair.main: end == -197 and len(iw) == 509 and (iw.count('1') == 258)",
    )
    combined_i = ci + iw
    combined_o = co + ow
    LL, OO, C5 = data(combined_i, 5)
    _, _, Z5 = data(combined_o, 5)
    need(
        (206 * Z5 - C5 + 9 * 2**LL + 2 * 5**OO) % 5 == 4,
        "repair.main: (206 * Z5 - C5 + 9 * 2 ** LL + 2 * 5 ** OO) % 5 == 4",
    )
    need(
        coefficients(combined_i, combined_o, -208, end, 3, -1)[1]
        == F(9, 103) + F(2 * 3**OO, 103 * 2**LL),
        "repair.main: coefficients(combined_i, combined_o, -208, end, 3, -1)[1] == F(9, 103) + F(2 * 3 ** OO, 103 * 2 ** LL)",
    )
    full = full_fixture(ci + iw, co + ow, end)
    need(
        full["min_Dy_first_charge"] >= 60,
        "repair.main: full['min_Dy_first_charge'] >= 60",
    )
    result = {
        "tests": rows,
        "fixture": full,
        "additional_input_word": iw,
        "additional_output_word": ow,
    }
    (HERE / "repair.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "tests": rows,
                "fixture": {k: v for k, v in full.items() if k not in ("n", "m")},
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

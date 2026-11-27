"""Guarded counterexample to a burst-plus-clearing charge and its repairs."""

import json
from fractions import Fraction as F

from .common import ASSETS, OUT, clear, need, step, trace
from .pumping import GAMMA, coefficients, data, envelopes, minp, whole

HERE = OUT
Q = next(r for r in ASSETS["links"] if r["c0"] == -208)
U = "11110111000"


def burst(j, C, h):
    iw = []
    for _ in range(h):
        j, C, e = step(j, C, 1)
        iw.append(str(e))
    powers = [3**k for k in range(j + 1)]
    N, cp, zw = clear(j, C, powers, True)
    jj, CC = (j, C)
    for b in zw:
        jj, CC, e = step(jj, CC, 0)
        need(str(e) == b, "burst.burst: str(e) == b")
    need(jj == 0 and -CC - 207 == cp, "burst.burst: jj == 0 and -CC - 207 == cp")
    return ("".join(iw) + zw, "1" * h + "0" * N, cp, {"h": h, "J": j, "N": N})


def candidate(q=72, h=589):
    iw = Q["input"] + U * q + Q["close"]
    ow = Q["output"] + U * q + "0" * len(Q["close"])
    bi, bo, cp, info = burst(0, 1, h)
    iw += bi
    ow += bo
    L, O, _ci = data(iw)
    _, Oz, _co = data(ow)
    need(
        O == Oz and coefficients(iw, ow, -208, cp) == (0, 0),
        "burst.candidate: O == Oz and coefficients(iw, ow, -208, cp) == (0, 0)",
    )
    need(3**O > 2**L, "burst.candidate: 3 ** O > 2 ** L")
    return (
        iw,
        ow,
        cp,
        dict(
            q=q,
            L=L,
            O=O,
            pump_length=L - len(bi),
            shielding=3 * h - 2 * (L - len(bi)),
            **info,
        ),
    )


def common_root(beta):
    xs = []
    seen = {}
    iw = []
    while beta not in seen:
        seen[beta] = len(xs)
        xs.append(beta)
        e = beta % 2
        iw.append(str(e))
        beta = (3 * beta - 205) // 2 if e else beta // 2
        need(len(xs) < 10000, "burst.common_root: len(xs) < 10000")
    return (xs, "".join(iw), seen[beta])


def fixture():
    ci, co, cp, info = candidate()
    p = 223
    while True:
        iw, ow, bs = whole(p, 0)
        iw += ci
        ow += co
        if minp(iw) >= 1:
            break
        p += 1
    if p > 223:
        prev, _, _ = whole(p - 1, 0)
        need(minp(prev + ci) < 1, "burst.fixture: minp(prev + ci) < 1")
    guard = iw + str((cp + 206) % 2)
    Lg, Og, Cg = data(guard)
    modulus = 2**Lg
    residue = -Cg * pow(3**Og, -1, modulus) % modulus
    k = (6 - residue) * pow(modulus, -1, 103) % 103
    n = residue + (k or 103) * modulus
    xs, ox, dx = trace(n)
    m = -17 + 9 * ((xs[36] + 17) // 206)
    ys, oy, dy = trace(m)
    need(
        "".join(str(x % 2) for x in xs[: len(guard)]) == guard,
        "burst.fixture: ''.join((str(x % 2) for x in xs[:len(guard)])) == guard",
    )
    need(
        "".join(str(y % 2) for y in ys[: len(ow)]) == ow,
        "burst.fixture: ''.join((str(y % 2) for y in ys[:len(ow)])) == ow",
    )
    need(0 < m < n, "burst.fixture: 0 < m < n")
    t0 = bs[-1]
    s0 = t0 - 36
    need(
        xs[t0] - 206 * (ys[s0] + 1) == -208,
        "burst.fixture: xs[t0] - 206 * (ys[s0] + 1) == -208",
    )
    t1 = len(iw)
    s1 = len(ow)
    need(
        xs[t1] - 206 * (ys[s1] + 1) == cp == 707,
        "burst.fixture: xs[t1] - 206 * (ys[s1] + 1) == cp == 707",
    )
    need(25 + oy[s1] - ox[t1] == 0, "burst.fixture: 25 + oy[s1] - ox[t1] == 0")
    need(dx[t0] <= 18, "burst.fixture: dx[t0] <= 18")
    need(
        min(dy[s0 : s0 + info["pump_length"] + 1]) >= 60,
        "burst.fixture: min(dy[s0:s0 + info['pump_length'] + 1]) >= 60",
    )
    original_L, original_O, original_C = data(iw)
    need(
        3**original_O * n + original_C == 2**original_L * xs[t1],
        "burst.fixture: 3 ** original_O * n + original_C == 2 ** original_L * xs[t1]",
    )
    km = F((ys[s1] + 1) * 2**s1, 3 ** oy[s1])
    need(
        km < GAMMA * F((xs[t1] + 1) * 2**t1, 3 ** ox[t1]),
        "burst.fixture: km < GAMMA * F((xs[t1] + 1) * 2 ** t1, 3 ** ox[t1])",
    )
    need(km < F(n + 1, 10), "burst.fixture: km < F(n + 1, 10)")
    required103 = (3**Og * 6 + Cg) * pow(2, -Lg, 103) % 103
    required9 = Cg * pow(2, -Lg, 9) % 9
    cofactor = required103 + 103 * ((required9 - required103) * pow(103, -1, 9) % 9)
    need(
        cofactor == 134 and cofactor % 3,
        "burst.fixture: cofactor == 134 and cofactor % 3",
    )
    _, _, cofactor_D = trace(cofactor)
    env = envelopes(guard)
    row = dict(
        **info,
        end_pole=cp,
        p=p,
        n=str(n),
        m=str(m),
        t0=t0,
        s0=s0,
        t1=t1,
        s1=s1,
        input_steps=len(xs) - 1,
        output_steps=len(ys) - 1,
        Dx_start=dx[t0],
        Dx_end=dx[t1],
        Dy_start=dy[s0],
        Dy_end=dy[s1],
        min_Dy_pump=min(dy[s0 : s0 + info["pump_length"] + 1]),
        max_Dx_interval=max(dx[t0 : t1 + 1]),
        actual_next_output_bits="".join(str(y % 2) for y in ys[s1 : s1 + 13]),
        completion_cofactor=cofactor,
        cofactor_depth=cofactor_D[0],
        parametric_Dx_start=env[t0],
        parametric_Dx_end=env[t1],
        parametric_max_Dx=max(env[t0 : t1 + 1]),
        input_word=ci,
        output_word=co,
        signed_residual=str(coefficients(ci, co, -208, cp, 3, -1)),
        quinary_residual=str(coefficients(ci, co, -208, cp, 5, 1)),
    )
    roots, cw, cy = common_root(913)
    first_nonpositive = next((i for i, x in enumerate(roots) if x <= 0))
    row["common_root_repair"] = {
        "first_nonpositive": first_nonpositive,
        "pole_at_crossing": roots[first_nonpositive] - 206,
        "word_to_crossing": cw[:first_nonpositive],
        "entire_expands": 3 ** (info["O"] + cw[:first_nonpositive].count("1"))
        > 2 ** (info["L"] + first_nonpositive),
        "eventual_cycle_start": cy,
        "eventual_cycle_length": len(roots) - cy,
        "cycle_weight": cw[cy:].count("1"),
        "cycle": cw[cy:],
    }
    need(
        first_nonpositive == 13 and cw[:13].count("1") == 5,
        "burst.fixture: first_nonpositive == 13 and cw[:13].count('1') == 5",
    )
    need(
        len(cw[cy:]) == 80 and cw[cy:].count("1") == 40,
        "burst.fixture: len(cw[cy:]) == 80 and cw[cy:].count('1') == 40",
    )
    need(3**1127 < 2**1789, "burst.fixture: 3 ** 1127 < 2 ** 1789")
    need(
        row["actual_next_output_bits"] == "0111011000101",
        "burst.fixture: row['actual_next_output_bits'] == '0111011000101'",
    )
    L, O, C5 = data(ci, 5)
    _, _, Z5 = data(co, 5)
    need(
        (206 * Z5 - C5 + 913 * 2**L + 2 * 5**O) % 5 == 2,
        "burst.fixture: (206 * Z5 - C5 + 913 * 2 ** L + 2 * 5 ** O) % 5 == 2",
    )
    need(
        coefficients(ci, co, -208, cp, 3, -1)[1]
        == F(913, 103) + F(2 * 3**O, 103 * 2**L),
        "burst.fixture: coefficients(ci, co, -208, cp, 3, -1)[1] == F(913, 103) + F(2 * 3 ** O, 103 * 2 ** L)",
    )
    for field in ("signed_residual", "quinary_residual"):
        need(
            row[field] != "(Fraction(0, 1), Fraction(0, 1))",
            "burst.fixture: row[field] != '(Fraction(0, 1), Fraction(0, 1))'",
        )
    (HERE / "burst.json").write_text(json.dumps(row, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in row.items()
                if k
                not in (
                    "input_word",
                    "output_word",
                    "n",
                    "m",
                    "quinary_residual",
                    "signed_residual",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    fixture()

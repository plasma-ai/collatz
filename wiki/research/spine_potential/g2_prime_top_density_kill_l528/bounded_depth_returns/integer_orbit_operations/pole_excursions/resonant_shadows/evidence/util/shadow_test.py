"""Exact tests of the current shadow proposal; rebuild the original fixtures.

No cached evidence is consumed. All conclusions are finite unless the report
gives a proof. The output contains compact certificates, not entire orbits.
"""

from fractions import Fraction as F
import json
from util.arithmetic import OUT, need

B = "111111111111010010101001001110111000"
U = "11110111000"
EI = "1100011111010101111111111011010101000101001110110001001010011110011000"
I = "1011010110110110110110110110110110110110110110110110111111001111100110110110100"
W0 = B + U * 65 + EI + U * 12 + I


def data(w):
    C = 0
    for t, e in enumerate(w):
        if e == "1":
            C = 3 * C + 2**t
    return len(w), w.count("1"), C


def v2(x):
    need(x != 0, "finite binary valuation")
    x = abs(x)
    return (x & -x).bit_length() - 1


def T(x):
    e = x.numerator & 1 if isinstance(x, F) else x & 1
    return (
        (3 * x + 1) / 2
        if e and isinstance(x, F)
        else (x / 2 if isinstance(x, F) else ((3 * x + 1) // 2 if e else x // 2))
    )


def trace(n):
    xs, O = [n], [0]
    while xs[-1] != 1:
        need(len(xs) < 100000, "trajectory cap")
        O.append(O[-1] + (xs[-1] & 1))
        xs.append(T(xs[-1]))
    ds = [v2(x + 1) for x in xs]
    Ds, d = [0] * len(xs), 3
    for i in range(len(xs) - 1, -1, -1):
        d = max(3 * ds[i], d - 2)
        Ds[i] = d
    return xs, O, ds, Ds


def pole_data(c, wanted=None):
    word = []
    z = c
    above = 0 if c > -1 else None
    while z.denominator != 1:
        need(len(word) < 100000, "rational clearing cap")
        word.append(str(z.numerator & 1))
        z = T(z)
        if above is None and z > -1:
            above = len(word)
    landing = int(z)
    seen = {}
    integer_word = []
    while z not in seen and len(seen) < 20000 and abs(z.numerator).bit_length() < 20000:
        seen[z] = len(integer_word)
        integer_word.append(str(z.numerator & 1))
        z = T(z)
    cycle = "".join(integer_word[seen[z] :]) if z in seen else None
    res = dict(
        clear=len(word),
        landing=str(landing),
        cycle=cycle,
        above=above,
        word="".join(word),
        integer_pre="".join(integer_word[: seen[z]]) if z in seen else None,
    )
    if wanted is not None:
        z = c
        bits = []
        for _ in range(wanted):
            bits.append(str(z.numerator & 1))
            z = T(z)
        res["shadow"] = "".join(bits)
    return res


def main():
    need(data(W0)[:2] == (1032, 654), "fixed original prefix")
    Q = data(W0)[2] + 10 * 2**1032
    need(Q % 3 == 0 and Q % 9 != 0, "full original ternary unit")
    rows = []
    for q in (32, 64, 128, 256):
        w = W0 + "011" * q + "11111"
        L, O, C = data(w)
        modulus = 2**L
        base = -C * pow(3**O, -1, modulus) % modulus
        lift = ((6 - base) * pow(modulus, -1, 103)) % 103 or 103
        n = base + lift * modulus
        xs, xo, dx, Dx = trace(n)
        m = F(-17) + F(9, 206) * (xs[36] + 17)
        need(m.denominator == 1 and 0 < m < n, "one fixed positive smaller companion")
        m = int(m)
        ys, yo, dy, Dy = trace(m)
        need(Dx[953] == 3, "complete input envelope")
        e0 = next(t for t in range(917, len(ys)) if Dy[t] <= 12)
        h = q - 1
        e = 3
        v = (xs[1032] + 10) // (206 * 3 * 2 ** (3 * h + e - 1))
        need(
            3**653 * n + Q // 3 == 206 * 2 ** (1031 + 3 * h + e) * v,
            "fixed entire original residual equality",
        )
        bursts = []
        for s in range(917, min(len(ys), len(xs) - 36) - 1):
            if dy[s] < 8 or (s > 917 and ys[s - 1] & 1):
                continue
            t = s + 36
            J = 25 + yo[s] - xo[t]
            a = F(3) ** J / 206
            c = F(xs[t]) - F(ys[s] + 1) / a
            need(c.denominator % 2 == 1, "odd pole denominator")
            lam = v2((F(xs[t]) - c).numerator)
            need(lam == dy[s] + 1, "exact shadow length")
            z = c
            xx = xs[t]
            for k in range(lam + 1):
                same = (z.numerator & 1) == (xx & 1)
                need(
                    same == (k < lam), "literal parity agreement and first disagreement"
                )
                z = T(z)
                xx = T(xx)
            pd = pole_data(c, min(lam + 1, 32))
            bursts.append(
                dict(
                    s=s,
                    t=t,
                    J=J,
                    R=dy[s],
                    pole=str(c),
                    before_first_exit=s < e0,
                    Dx=Dx[t],
                    Dy=Dy[s],
                    **pd,
                )
            )
        cycles = {}
        for b in bursts:
            cycles[b["cycle"]] = cycles.get(b["cycle"], 0) + 1
        rows.append(
            dict(
                q=q,
                source=str(n),
                companion=str(m),
                original_word=w,
                first_exit=e0,
                bursts=bursts,
                cycles=cycles,
            )
        )
        print(
            json.dumps(
                dict(
                    q=q,
                    first_exit=e0,
                    bursts=len(bursts),
                    cycles=cycles,
                    before_exit=[
                        {k: b[k] for k in ("s", "J", "R", "clear", "landing", "cycle")}
                        for b in bursts
                        if b["before_first_exit"]
                    ],
                ),
                sort_keys=True,
            ),
            flush=True,
        )
    bank = []
    for J in range(12, 301):
        for b in (-5, -7, -10):
            c = F(b) - F(103, 3**J)
            r = pole_data(c)
            bank.append(dict(J=J, b=b, **r))
    need(
        [(r["q"], len(r["bursts"]), r["first_exit"]) for r in rows]
        == [(32, 21, 1087), (64, 10, 1183), (128, 21, 1375), (256, 22, 1759)],
        "four unchanged-source finite results",
    )
    canonical = {}
    for r in bank:
        cyc = r["cycle"]
        need(cyc is not None, "every tested pole cycle resolved")
        key = min(cyc[i:] + cyc[:i] for i in range(len(cyc)))
        canonical[key] = canonical.get(key, 0) + 1
    need(
        canonical == {"01": 862, "0": 2, "011": 1, "00011110111": 1, "1": 1},
        "complete 867-pole census up to rotation",
    )
    need(
        [(r["J"], r["b"]) for r in bank if r["cycle"] == "0"] == [(12, -10), (49, -10)],
        "zero-landing witnesses",
    )
    counts = {}
    for r in bank:
        counts[r["cycle"]] = counts.get(r["cycle"], 0) + 1
    print(
        json.dumps(
            dict(
                bank=len(bank),
                cycles=counts,
                exceptional=[r for r in bank if r["landing"].startswith("-")],
            ),
            sort_keys=True,
        ),
        flush=True,
    )
    (OUT / "shadow_test.json").write_text(
        json.dumps(dict(fixtures=rows, bank=bank), indent=2) + "\n"
    )


if __name__ == "__main__":
    main()

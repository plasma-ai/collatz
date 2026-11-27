"""Rebuild one paid P_0 -> P_81 return and its sharp local shadow test.

This is a finite original-source witness, not an occurrence theorem.
"""

from util.resonant_returns import F, data, v2
from util.shadow_test import trace
from util.zero_resets import trial
import json
from util.arithmetic import OUT, need


def main():
    row = trial(0, 40)
    need(row["status"] == "return" and row["J"] == 81, "specified resonance return")
    W, Z = row["W"], row["Z"]
    L, A, C = data(W)
    _, B, E = data(Z)
    need((L, A, B) == (258, 137, 218), "whole return lengths and weights")
    a0 = F(17, 32)
    af = a0 * 3**81
    need(
        (3**B * (a0 - 1) + E) / 2**L == af * (F(C, 2**L) + 1) - 1,
        "constant coefficient of returned pole identity",
    )
    p = F(1)
    pmin = p
    for e in W:
        p *= F(3 if e == "1" else 1, 2)
        pmin = min(pmin, p)
    pad = 0
    while F(3, 2) ** pad * pmin < 1:
        pad += 1
    need(pad == 70, "specified least entrance padding")
    need(pad == 0 or F(3, 2) ** (pad - 1) * pmin < 1, "least common-one padding")
    c = -1 - F(48, 17 * 3**81)
    z = c
    prefix = ""
    for _ in range(16):
        prefix += str(z.numerator & 1)
        z = (3 * z + 1) / 2 if z.numerator & 1 else z / 2
    need(prefix.startswith("11110" + "1" * 10 + "0"), "exact deep post-deviation pole")
    need(v2(17 * 3**81 - 243) - 1 == 10, "exact resonance depth")
    # Force a seven-one output burst after the first even step, while
    # input takes 11110 then seven ones and diverges from the pole.
    tail = "111110" + "1" * 7 + "0"
    word = "1" * pad + W + tail
    lw, ow, cw = data(word)
    mod = 2**lw
    base = -cw * pow(3**ow, -1, mod) % mod
    fixture = None
    for lift in (1,):
        n = base + lift * mod
        m = (17 * n - 15) // 32
        need((17 * n - 15) % 32 == 0 and 0 < m < n, "fixed original positive companion")
        xs, xo, dx, Dx = trace(n)
        ys, yo, dy, Dy = trace(m)
        cut = pad + L + 1
        need(dx[cut] == 4 and dy[cut] == 7, "literal post-deviation runs")
        if Dx[cut] != 12:
            continue
        for t, e in enumerate(word):
            need(xs[t] & 1 == int(e), "full literal input word")
        for t, e in enumerate("1" * pad + Z):
            need(ys[t] & 1 == int(e), "full literal output return")
        t0 = pad + L
        need(F(ys[t0] + 1) == af * (xs[t0] + 1), "same original resonant endpoint")
        need(
            F((ys[t0] + 1) * 2**t0, 3 ** yo[t0])
            == a0 * F((xs[t0] + 1) * 2**t0, 3 ** xo[t0]),
            "complete original source price",
        )
        ip = F(1)
        minip = ip
        for t in range(t0):
            ip *= F(3 if xs[t] & 1 else 1, 2)
            minip = min(minip, ip)
        need(minip == 1, "all original input prefix multipliers paid")
        fixture = dict(
            source=str(n),
            companion=str(m),
            lift=lift,
            cut=cut,
            input_D=Dx[cut],
            output_d=dy[cut],
            output_D=Dy[cut],
            input_steps=len(xs) - 1,
            output_steps=len(ys) - 1,
            original_price_ratio="17/32",
        )
        break
    need(fixture is not None, "specified finite shallow-input fixture")
    need(
        (
            fixture["cut"],
            fixture["input_D"],
            fixture["output_d"],
            fixture["output_D"],
            fixture["input_steps"],
            fixture["output_steps"],
        )
        == (329, 12, 7, 21, 1966, 2653),
        "complete finite resonance fixture",
    )

    def carry(w, q, sign):
        r = 0
        for t, e in enumerate(w):
            if e == "1":
                r = q * r + sign * 2**t
        return r

    controls = []
    for q, sg in ((3, 1), (3, -1), (5, 1)):
        lin = (a0 * q**B - af * q**A) / 2**L
        const = (q**B * (a0 - 1) + carry(Z, q, sg) - af * carry(W, q, sg)) / 2**L - (
            af - 1
        )
        need(
            (lin == 0 and const == 0) == (q == 3 and sg == 1),
            "unchanged cousin identity check",
        )
        controls.append(dict(q=q, sign=sg, linear=str(lin), constant=str(const)))
    result = dict(
        W=W,
        Z=Z,
        common_one_padding=pad,
        input_min_P=str(pmin),
        lengths=[L, A, B],
        resonance=81,
        post_pole=str(c),
        post_pole_word=prefix,
        original_input_word=word,
        fixture=fixture,
        controls=controls,
    )
    (OUT / "resonant_certificate.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in result.items()
                if k not in ("W", "Z", "original_input_word", "controls")
            },
            sort_keys=True,
        )
    )
    print(
        "controls:",
        [
            (r["q"], r["sign"], r["linear"] == "0", r["constant"] == "0")
            for r in controls
        ],
    )


if __name__ == "__main__":
    main()

"""A fixed resonance does not bound full depth, with original prefix payment.

The all-q family is specified by its word and a power-of-two completion
congruence. Finite small lifts are separate, ordinary convergent witnesses.
"""

import json
from util.arithmetic import OUT, need
from util.resonant_returns import F, data, evolve, tq, v2
from util.zero_resets import trial
from util.shadow_test import trace


def min_multiplier(w):
    p = F(1)
    lo = p
    for e in w:
        p *= F(3 if e == "1" else 1, 2)
        lo = min(lo, p)
    return lo, p


def word_depth(w):
    # The final endpoint is 2^M, M>=2, hence its complete D is zero.
    d = 0
    D = 0
    for e in reversed(w):
        d = d + 1 if e == "1" else 0
        D = max(3 * d, D - 2)
    return D


def build():
    entry = trial(0, 40)
    need(entry["J"] == 81, "P81 acquisition")
    J = 81
    c = F(-1)
    w = ""
    z = "0" * 176
    for _ in range(176):
        J, c, e = evolve(J, c, 0)
        w += e
    post = dict(J=J, pole=str(c), word=w)
    for r in range(1000):
        if c == -61:
            break
        J, c, e = evolve(J, c, 1)
        w += e
        z += "1"
    else:
        raise RuntimeError("specified negative-cycle landing")
    need((r, J, len(w), w.count("1")) == (52, 16, 228, 117), "first -61 landing")
    cyc = ""
    cc = c
    for _ in range(11):
        cyc += str(cc.numerator & 1)
        cc = tq(cc)
    need(cc == c and cyc.count("1") == 7, "negative eleven-cycle")
    guard = "1100001"
    need(cyc.startswith("110001"), "first five matched bits and sixth mismatch")
    base = entry["W"] + w + guard
    lo, _ = min_multiplier(base)
    pad = 0
    _, phead = min_multiplier(entry["W"] + w)
    need(
        phead * min_multiplier(cyc)[0] >= lo,
        "all cycle-prefix minima controlled by q=0",
    )
    need(
        min_multiplier(cyc)[1] > 1,
        "later cycle copies only increase the available multiplier",
    )
    while F(3, 2) ** pad * lo < 1:
        pad += 1
    need(F(3, 2) ** (pad - 1) * lo < 1, "minimal fixed padding")
    for q in (0, 1, 2, 8, 16, 32, 64):
        ww = "1" * pad + entry["W"] + w + cyc * q + guard
        need(min_multiplier(ww)[0] == 1, "every retained input prefix P>=1")
        cut = pad + 258 + 1
        need(word_depth(ww[cut:]) == 12, "whole input envelope with terminal power two")
        need(ww[-1] == "1", "ternary unit for power-two completion")
        j = 16 + 4 * q
        a = F(17, 32) * F(3) ** j
        need(v2((F(35) + 61).numerator) == 5, "terminal output-zero guard")
        need(
            F(35 + 61) * a - 1 == int(F(35 + 61) * a - 1), "actual terminal integrality"
        )
    return entry, w, z, cyc, guard, pad, post


def main():
    entry, w, z, cyc, guard, pad, post = build()
    fixtures = []
    for q in (0, 1, 2, 8, 16, 32, 64):
        ww = "1" * pad + entry["W"] + w + cyc * q + guard
        zz = "1" * pad + entry["Z"] + z + "1" * (11 * q) + "0"
        L, O, C = data(ww)
        mod = 2**L
        base = -C * pow(3**O, -1, mod) % mod
        chosen = None
        for lift in (1,):
            n = base + lift * mod
            need((17 * n - 15) % 32 == 0, "original integer companion")
            m = (17 * n - 15) // 32
            need(0 < m < n, "original positivity and contraction")
            xs, xo, dx, Dx = trace(n)
            ys, yo, dy, Dy = trace(m)
            cut = pad + 258 + 1
            burst = pad + 258 + 176
            if Dx[cut] != 12:
                continue
            for i, e in enumerate(ww):
                need(xs[i] & 1 == int(e), "full literal input word")
            for i, f in enumerate(zz):
                need(ys[i] & 1 == int(f), "full literal output word")
            need(dy[burst] == 52 + 11 * q, "exact long output burst")
            need(Dy[cut] >= 33 * q - 194, "full envelope lower bound")
            at = pad + 258
            need(
                F(ys[at] + 1) == F(17, 32) * 3**81 * (xs[at] + 1),
                "original resonant entrance",
            )
            need(
                F((ys[at] + 1) * 2**at, 3 ** yo[at])
                == F(17, 32) * F((xs[at] + 1) * 2**at, 3 ** xo[at]),
                "complete original price",
            )
            chosen = dict(
                q=q,
                source=str(n),
                companion=str(m),
                lift=lift,
                cut=cut,
                input_D=Dx[cut],
                output_d=dy[cut],
                output_D=Dy[cut],
                burst=burst,
                burst_depth=dy[burst],
                input_steps=len(xs) - 1,
                output_steps=len(ys) - 1,
                first_D12_exit=next(i for i in range(cut, len(ys)) if Dy[i] <= 12),
            )
            break
        need(chosen is not None, "specified finite convergent witness")
        fixtures.append(chosen)
    need(
        [(r["q"], r["output_D"], r["first_D12_exit"]) for r in fixtures if r["q"] >= 8]
        == [(8, 70, 718), (16, 334, 806), (32, 862, 982), (64, 1918, 1334)],
        "complete finite negative-shadow envelope and exit table",
    )
    controls = []
    for mult, sign in ((3, 1), (3, -1), (5, 1)):
        x = F(-61)
        for e in cyc:
            x = (mult * x + sign) / 2 if e == "1" else x / 2
        controls.append(dict(multiplier=mult, sign=sign, cycle_residual=str(x + 61)))
    need(
        [r["cycle_residual"] == "0" for r in controls] == [True, False, False],
        "unchanged cycle controls",
    )
    res = dict(
        entry_W=entry["W"],
        entry_Z=entry["Z"],
        bridge_W=w,
        bridge_Z=z,
        zero_block_post=post,
        cycle=cyc,
        guard=guard,
        padding=pad,
        exact_landing=dict(length=228, input_ones=117, output_ones=52, J=16, pole=-61),
        output_burst="52+11q",
        output_D_lower="33q-194",
        input_D=12,
        power_two_completion="n=(2^(L+M)-C(W))/3^O(W), M>=6, 2^(L+M)=C(W) mod 3^O(W)",
        fixtures=fixtures,
        controls=controls,
    )
    (OUT / "resonance_failure.json").write_text(json.dumps(res, indent=2) + "\n")
    print(
        json.dumps(
            dict(padding=pad, cycle=cyc, guard=guard, post=post, controls=controls),
            sort_keys=True,
        )
    )
    for r in fixtures:
        print(
            json.dumps(
                {k: v for k, v in r.items() if k not in ("source", "companion")},
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()

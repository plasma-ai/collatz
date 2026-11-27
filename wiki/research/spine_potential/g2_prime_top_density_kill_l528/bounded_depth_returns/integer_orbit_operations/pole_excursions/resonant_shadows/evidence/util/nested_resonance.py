"""Test the first post-burst repair, and its exact same-source growth cost."""

import json
from util.arithmetic import OUT, need
from util.resonant_returns import F, data, evolve, tq
from util.shadow_test import trace
from util.resonance_failure import build, min_multiplier, word_depth


def main():
    entry, w, z, cyc, _, basepad, _ = build()
    q = 8
    first_w = entry["W"] + w + cyc * q
    first_z = entry["Z"] + z + "1" * (11 * q)
    J = 16 + 4 * q
    c = F(-61)
    J, c, e = evolve(J, c, 0)
    even_input = e
    need((J, c) == (47, F(-91) - F(16, 17 * 3**47)), "post-burst pole")
    pre = ""
    post = c
    for i in range(1000):
        if c == F(10, 17):
            break
        J, c, e = evolve(J, c, 1)
        pre += e
    else:
        raise RuntimeError("specified positive-cycle landing")
    need(len(pre) == 124, "positive-cycle transient length")
    Jpos = J
    positive = ""
    cc = c
    for _ in range(7):
        positive += str(cc.numerator & 1)
        cc = tq(cc)
    need(cc == c and positive == "0100001", "positive seven-cycle")
    need(min_multiplier(positive)[1] == F(9, 128), "exact positive contraction")
    # First five input bits agree with 10/17; the sixth differs, so the
    # second long output coast ends exactly here. End in one for completion.
    guard = "010001"
    need(
        guard[:5] == positive[:5] and guard[5] != positive[5],
        "terminal first-disagreement guard",
    )
    fullpre = first_w + even_input + pre
    _, available = min_multiplier("1" * basepad + fullpre)
    mpre, phead = min_multiplier(fullpre)
    mg, pg = min_multiplier(guard)
    mv, pv = min_multiplier(positive)
    need(
        phead * mg <= mpre and pv * mg <= mv,
        "all-k minimum occurs in the last terminal guard",
    )
    fixtures = []
    pads = []
    for k in (0, 1, 2, 4, 8, 16, 32):
        ww0 = fullpre + positive * k + guard
        lo, _ = min_multiplier(ww0)
        pad = 0
        need(lo == phead * pv**k * mg, "exact all-k padding formula")
        while F(3, 2) ** pad * lo < 1:
            pad += 1
        ww = "1" * pad + ww0
        zz = "1" * pad + first_z + "0" + "1" * (124 + 7 * k) + "0"
        cut = pad + 258 + 1
        candidate = pad + 258 + 176 + (52 + 11 * q) - 4
        need(word_depth(ww[cut:]) == 12, "full input envelope for power-two completion")
        need(min_multiplier(ww)[0] == 1, "fixed original prefix budget")
        L, O, C = data(ww)
        mod = 2**L
        base = -C * pow(3**O, -1, mod) % mod
        found = None
        for lift in (1,):
            n = base + lift * mod
            m = (17 * n - 15) // 32
            need((17 * n - 15) % 32 == 0 and 0 < m < n, "original companion")
            xs, xo, dx, Dx = trace(n)
            ys, yo, dy, Dy = trace(m)
            if Dx[cut] != 12:
                continue
            for t, e in enumerate(ww):
                need(xs[t] & 1 == int(e), "literal input word")
            for t, e in enumerate(zz):
                need(ys[t] & 1 == int(e), "literal output word")
            at = pad + 258
            need(
                F((ys[at] + 1) * 2**at, 3 ** yo[at])
                == F(17, 32) * F((xs[at] + 1) * 2**at, 3 ** xo[at]),
                "original entry payment",
            )
            second = candidate + 5
            need(dy[second] == 124 + 7 * k, "exact second burst")
            need(Dy[candidate] >= 362 + 21 * k, "first-candidate full-D obstruction")
            found = dict(
                k=k,
                padding=pad,
                source=str(n),
                companion=str(m),
                input_cut=cut,
                input_D=Dx[cut],
                first_candidate=candidate,
                candidate_d=dy[candidate],
                candidate_D=Dy[candidate],
                second_burst=second,
                second_depth=dy[second],
                first_D12_exit=next(t for t in range(cut, len(ys)) if Dy[t] <= 12),
                input_steps=len(xs) - 1,
                output_steps=len(ys) - 1,
                lift=lift,
            )
            break
        need(found is not None, "finite nested witness")
        fixtures.append(found)
        pads.append([k, pad])
    need(
        pads
        == [[0, 201], [1, 208], [2, 215], [4, 228], [8, 254], [16, 306], [32, 411]],
        "complete finite nested-padding table",
    )
    need(
        all(
            r["candidate_d"] == 4 and r["candidate_D"] == 362 + 21 * r["k"]
            for r in fixtures
        ),
        "complete finite nested candidate-envelope table",
    )
    # Positive cycles cannot be repeated arbitrarily with fixed padding:
    # P_at_entry*(9/128)^k >= 1 is already necessary, before inner minima.
    need(
        available < 1, "base padding already exhausted by this specified long transient"
    )
    result = dict(
        q=q,
        post_even_pole=str(post),
        post_even_J=47,
        even_input=even_input,
        positive_transient=pre,
        positive_entry_J=Jpos,
        cycle=positive,
        cycle_multiplier="9/128",
        guard=guard,
        available_under_148_padding=str(available),
        pads=pads,
        candidate_D_lower="362+21k",
        fixtures=fixtures,
    )
    (OUT / "nested_resonance.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in result.items()
                if k not in ("fixtures", "positive_transient")
            },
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

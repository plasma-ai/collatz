"""Follow the one paid resonance witness; no change of its original integers."""

import json
from util.arithmetic import OUT, need
from util.resonant_returns import F, data, tq, step, v2
from util.zero_resets import trial
from util.shadow_test import trace


def depth(c):
    if c == -1:
        return None
    need(c.denominator % 2 == 1, "odd pole denominator")
    return v2((c + 1).numerator)


def fixture():
    row = trial(0, 40)
    need(row["status"] == "return" and row["J"] == 81, "specified return")
    word = "1" * 70 + row["W"] + "111110" + "1" * 7 + "0"
    L, O, C = data(word)
    mod = 2**L
    n = (-C * pow(3**O, -1, mod)) % mod + mod
    need((17 * n - 15) % 32 == 0, "original divisibility")
    return n, (17 * n - 15) // 32


def main():
    n, m = fixture()
    xs, xo, dx, Dx = trace(n)
    ys, yo, dy, Dy = trace(m)
    while len(xs) < len(ys):
        xo.append(xo[-1] + (xs[-1] & 1))
        xs.append(step(xs[-1]))
        dx.append(v2(xs[-1] + 1))
        Dx.append(3 if xs[-1] == 1 else 1)
    cut = 329
    W = Dx[cut]
    bound = W + 10
    need((W, dy[cut], Dy[cut]) == (12, 7, 21), "earlier full-depth certificate")
    bursts = []
    returns = []
    maxima = []
    coverage_failures = []
    envelope = -1
    for t in range(cut, len(ys)):
        s = t - cut
        J = yo[t] - xo[t]
        a = F(17, 32) * F(3) ** J
        c = F(xs[t]) - F(ys[t] + 1) / a
        if c == -1:
            returns.append(dict(t=t, J=J, d=dy[t], D=Dy[t]))
        if t > cut and ys[t - 1] & 1:
            continue
        if dy[t] == 0:
            continue
        v = c
        bits = ""
        cert = None
        max_depth = 0
        for u in range(6):
            dc = depth(v)
            max_depth = max(max_depth, dc or 0)
            if dc is None or 3 * dc > W + 2 * s + 2 * u:
                cert = u
                break
            bits += str(v.numerator & 1)
            v = tq(v)
        lam = v2((F(xs[t]) - c).numerator)
        need(lam == dy[t] + 5, "exact shadow length of same pair")
        val = 3 * dy[t] - 2 * s
        row = dict(
            t=t,
            s=s,
            J=J,
            depth=dy[t],
            envelope_value=val,
            pole=str(c),
            shadow_length=lam,
            short_certificate=cert,
            max_short_pole_depth=max_depth,
            first_bits=bits,
        )
        bursts.append(row)
        if cert is None:
            coverage_failures.append(row)
        if val > envelope:
            maxima.append(row)
            envelope = val
    need(envelope == Dy[cut], "complete maximizing burst accounting")
    need(
        not returns
        and coverage_failures[0]["t"] == 337
        and len(coverage_failures) == 554,
        "complete unchanged-pair return and short-certificate results",
    )
    res = dict(
        source=str(n),
        companion=str(m),
        cut=cut,
        input_D=W,
        output_D=Dy[cut],
        target_bound=bound,
        returns=returns,
        bursts=bursts,
        maxima=maxima,
        first_uncovered=coverage_failures[0],
        uncovered_count=len(coverage_failures),
    )
    (OUT / "same_pair.json").write_text(json.dumps(res, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: v
                for k, v in res.items()
                if k not in ("bursts", "source", "companion")
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

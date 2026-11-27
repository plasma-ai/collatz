# evidence: full
"""Replay the exact ordinary counterexamples and return identities of L4645-L4647.

Inputs: assets/fixtures.json (seven original pairs), and the declared sibling
complete_excursions/evidence/assets/words.json (retained entrance and R/Q words).
All guards, multipliers, depth certificates and signs use integers or Fractions.
Every full envelope uses a proved finite height cutoff, without convergence.
The full run takes about a minute and uses less than 4 GiB. There is no quick
mode, discovery search, infinite source or actual-source occurrence assertion.
Run with uv run --no-sync python at this repository-relative path.
"""

import json
import sys
from fractions import Fraction

from util.arithmetic import (
    CHECKER,
    HERE,
    Q,
    R,
    burst,
    certified_prefix,
    coefficients,
    data,
    envelopes,
    link,
    need,
    shadow,
    whole,
)

from tools import evidence_parser

sys.set_int_max_str_digits(0)


def recipe(f):
    iw, ow = whole(f["p"], (117,) * f.get("repeats", 0))
    if f["kind"] == "deep_q":
        return iw + shadow(-208, f["h"]), ow + "1" * f["h"] + "0"
    qi, qo = link(Q, 72)
    bi, bo, c = burst(-208, 589)
    iw, ow = iw + qi + bi, ow + qo + bo
    need(c == 707, "first positive-pole endpoint")
    if f["kind"] == "reentry":
        bi, bo, c = burst(c, 10)
        need(c == -200, "23-step bridge endpoint")
        ri, ro = link(R, f["q"])
        ti, to, c = burst(-208, f["h"])
        return iw + bi + ri + ti + shadow(c, f["h3"]), ow + bo + ro + to + "1" * f[
            "h3"
        ] + "0"
    bi, bo, c = burst(c, 258)
    iw, ow = iw + bi, ow + bo
    need(c == -197, "second burst endpoint")
    if f["kind"] == "two_bursts":
        return iw + shadow(c, f["h"]), ow + "1" * f["h"] + "0"
    ti, to, c = burst(c, f["h"])
    return iw + ti + shadow(c, f["h4"]), ow + to + "1" * f["h4"] + "0"


def interval(f, xs, on, dx, ys, om, dy):
    r = f["interval"]
    a, b = r["a"], r["b"]
    j0, j1 = 25 + om[a] - on[a + 36], 25 + om[b] - on[b + 36]
    actual = dict(
        L=b - a,
        O=on[b + 36] - on[a + 36],
        J0=j0,
        J1=j1,
        DeltaJ=j1 - j0,
        DeltaD=dy[b] - dy[a],
        D0=dy[a],
        D1=dy[b],
        min_Dy=min(dy[a : b + 1]),
        max_Dx=max(dx[a + 36 : b + 37]),
        Dx0=dx[a + 36],
        Dx1=dx[b + 36],
    )
    need(
        all(actual[k] == v for k, v in r.items() if k in actual),
        "exact retained witness interval",
    )
    need(
        actual["min_Dy"] >= 60 and actual["max_Dx"] <= 24,
        "whole interval depth hypotheses",
    )
    need(actual["Dx0"] <= 12 and actual["Dx1"] <= 12, "shallow input endpoints")
    for s in (a, b):
        need(dy[s] <= dy[s - 1] and dy[s] < dy[s + 1], "actual full-depth minimum")
    need(
        all(not (dy[s] <= dy[s - 1] and dy[s] < dy[s + 1]) for s in range(a + 1, b)),
        "successive minima",
    )
    rs = [dy[s] + 2 - dy[s + 1] for s in range(a, b)]
    need(all(0 <= z <= 5 for z in rs), "exact depth-charge range")
    need(
        all(z == 0 for s, z in zip(range(a, b), rs) if ys[s] % 2 == 0),
        "positive-depth even steps carry no charge",
    )
    need(sum(rs) == 2 * (b - a) - actual["DeltaD"], "aggregate depth charge")


def replay(f):
    iw, ow = recipe(f)
    n, m = int(f["n"]), int(f["m"])
    ll, oo, carry = data(iw)
    modulus = 2**ll
    residue = -carry * pow(3**oo, -1, modulus) % modulus
    lift = (6 - residue) * pow(modulus, -1, 103) % 103
    need(
        n == residue + (lift or 103) * modulus,
        "reconstructed original binary and prime guards",
    )
    xs, on, dx, ic = certified_prefix(n, len(iw))
    ys, om, dy, oc = certified_prefix(m, len(iw) - 36)
    need(
        on[36] == 23 and n % 103 == 6 and (xs[36] + 17) % 206 == 0, "original entrance"
    )
    need(
        m == -17 + 9 * ((xs[36] + 17) // 206) and 0 < m < n,
        "fixed ordinary smaller companion",
    )
    need("".join(str(x % 2) for x in xs[: len(iw)]) == iw, "literal full input word")
    need("".join(str(y % 2) for y in ys[: len(ow)]) == ow, "literal full output word")
    power = 1
    for t in range(1, len(iw) + 1):
        power *= 3 if iw[t - 1] == "1" else 1
        need(power >= 2**t, "every original input prefix is paid")
    for r in f["boundaries"]:
        t, s = r["t"], r["s"]
        need(t == s + 36, "unchanged original clock stagger")
        j = 25 + om[s] - on[t]
        need(
            j == 0 and xs[t] - 206 * (ys[s] + 1) == r.get("c", -208),
            "literal cleared boundary",
        )
        need(
            dx[t] == r.get("Dx", r.get("D_x")) and dy[s] == r.get("Dy", r.get("D_y")),
            "full retained boundary depths",
        )
        need(
            10 * (ys[s] + 1) * 2**s < (n + 1) * 3 ** om[s],
            "strict original completion cap",
        )
    if f["kind"] == "deep_q":
        bs = f["boundaries"]
        a, b = bs[0]["s"], bs[-1]["s"]
        floor = 3 * f["h"] - 2 * 1344 * f["repeats"]
        need(
            floor > 12 and min(dy[a : b + 1]) >= floor,
            "high full depth on all Q intervals",
        )
        need(max(dx[a + 36 : b + 37]) <= 18, "full input depth through Q intervals")
        for r in bs:
            need(
                dy[r["s"]] == dy[b] - 2 * (b - r["s"]),
                "exact future-dominated boundary increment",
            )
    elif f["kind"] == "two_bursts":
        s0 = f["boundaries"][0]["s"]
        for w in f["windows"]:
            a = s0 + (849 if w["name"] == "two bursts" else 0)
            b = s0 + 2285
            need(
                on[b + 36] - on[a + 36] == w["O"] and b - a == w["L"],
                "two-burst input counts",
            )
            need(
                (dy[a], dy[b], min(dy[a : b + 1]), max(dx[a + 36 : b + 37]))
                == (w["D0"], w["D1"], w["min_Dy"], w["max_Dx"]),
                "two-burst full depths",
            )
            need(
                2 * w["L"] + dy[a] - dy[b] == w["total_R"],
                "two-burst total depth charge",
            )
            positive = 3 ** (3 * w["O"]) > 2 ** (3 * w["L"] + dy[b] - dy[a])
            need(positive == w["positive_Psi"], "exact aggregate Psi sign")
        need(3**847 > 2**1342, "positive two-burst Psi gain exceeding 295")
    else:
        interval(f, xs, on, dx, ys, om, dy)
    print(
        json.dumps(
            dict(
                kind=f["kind"],
                source_bits=n.bit_length(),
                input_certificate=ic,
                output_certificate=oc,
            )
        )
    )


def words():
    qi, qo = link(Q, 117)
    need(
        len(qi) == 1344 and qi.count("1") == qo.count("1") == 848,
        "Q117 exact length and counts",
    )
    need(
        3**848 > 2**1344 and max(envelopes(qo)) <= 12, "Q expansion and local envelope"
    )
    need(coefficients(qi, qo, -208, -208) == (0, 0), "Q coefficient identity")
    bi, bo, c = burst(-208, 589)
    ci, co, cc = burst(c, 10)
    need(
        c == 707 and cc == -200 and ci == "11000111010001001000101", "exact new bridge"
    )
    need(
        co == "1" * 10 + "0" * 13 and coefficients(ci, co, 707, -200) == (0, 0),
        "bridge coefficient identity",
    )
    need(
        coefficients(ci, co, 707, -200, 3, -1) == (0, Fraction(-3580089, 864026624)),
        "exact signed bridge residual",
    )
    need(
        coefficients(ci, co, 707, -200, 5, 1) == (0, Fraction(-4107117667, 864026624)),
        "exact quinary bridge residual",
    )
    for x, y, c0, c1 in ((qi, qo, -208, -208), (ci, co, 707, -200)):
        for q, sign in ((3, -1), (5, 1)):
            need(
                coefficients(x, y, c0, c1, q, sign) != (0, 0),
                "unchanged cousin identity fails",
            )
    need(3**84721 > 2**134279, "incompatible constant J coefficients")
    need(3**1962 > 2**3109, "raw valley gain exceeds 34")
    for q in (0, 37, 38, 156, 157, 257):
        ri, ro = link(R, q)
        iw, ow = bi + ci + ri, bo + co + ro
        need(
            len(iw) == 1007 + 11 * q and iw.count("1") == ow.count("1") == 626 + 7 * q,
            "closed return counts",
        )
        need(
            coefficients(iw, ow, -208, -208) == (0, 0),
            "closed return endpoint equation",
        )
        need(
            (3 ** (626 + 7 * q) > 2 ** (1007 + 11 * q)) == (q >= 157),
            "adjacent growth thresholds",
        )
        need(
            (min(envelopes(ow * 2)[: len(ow)]) >= 60) == (q <= 37),
            "formal periodic overlap threshold",
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    records = json.loads((HERE / "assets/fixtures.json").read_text())
    need(len(records) == 7, "all seven retained ordinary pairs")
    words()
    for f in records:
        replay(f)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
